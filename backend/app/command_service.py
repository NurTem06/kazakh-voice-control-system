"""Shared command pipeline for text and microphone clients.

The PA2 dry-run is preserved. This service intentionally dispatches only
intents accepted by the existing validator and command registry.
"""
from dataclasses import dataclass, field
from time import perf_counter
from typing import Callable

from .commands.registry import execute_command
from .commands.validator import validate_command
from .nlu.intent_recognizer import recognize_intent


@dataclass(frozen=True)
class CommandResult:
    status: str  # success, rejected, error
    transcript: str = ""
    intent: str = "UNKNOWN"
    params: dict = field(default_factory=dict)
    message: str = ""
    latency_seconds: float | None = None


def _make_engine(model_size):
    # Text commands work even if the microphone or ASR is unavailable.
    from .asr.whisper_engine import WhisperEngine
    return WhisperEngine(model_size=model_size, device="cpu", compute_type="int8")


def _record(duration):
    from .audio.recorder import record_audio
    return record_audio(duration=duration)


def _ignore_stage(stage):
    pass


class CommandService:
    """Run one request at a time. Reuse a lazily loaded local ASR model."""

    def __init__(
        self,
        model_size: str = "small",
        recorder: Callable = _record,
        engine_factory: Callable = _make_engine,
        executor: Callable = execute_command,
    ):
        self.model_size = model_size
        self._recorder = recorder
        self._engine_factory = engine_factory
        self._executor = executor
        self._engine = None

    def run_text(self, text: str, on_stage: Callable = _ignore_stage) -> CommandResult:
        return self._interpret_and_execute(text, perf_counter(), on_stage)

    def run_voice(
        self, duration: float = 5, on_stage: Callable = _ignore_stage
    ) -> CommandResult:
        # Warm/load the model before activating the microphone. Capture is
        # explicit and bounded; no raw audio files are written by this path.
        try:
            if not 0 < duration <= 30:
                raise ValueError("Recording duration must be between 0 and 30 seconds.")
            if self._engine is None:
                on_stage("loading_model")
                self._engine = self._engine_factory(self.model_size)
            on_stage("recording")
            audio, sample_rate = self._recorder(duration)
        except Exception as exc:
            return CommandResult(status="error", message=f"Микрофон немесе ASR қатесі: {exc}")

        started = perf_counter()
        try:
            on_stage("recognizing")
            text = self._engine.transcribe(audio, sample_rate)
        except Exception as exc:
            return CommandResult(
                status="error",
                message=f"Сөйлеуді тану қатесі: {exc}",
                latency_seconds=perf_counter() - started,
            )

        # No audio in the result, history or command registry.
        return self._interpret_and_execute(text, started, on_stage)

    def _interpret_and_execute(
        self, text: str, started: float, on_stage: Callable
    ) -> CommandResult:
        transcript = text if isinstance(text, str) else ""
        intent, params = "UNKNOWN", {}
        try:
            if not isinstance(text, str):
                raise TypeError("Expected a text transcript.")
            on_stage("validating")
            intent, params = recognize_intent(transcript)
            if not validate_command(intent, params):
                message = (
                    "Сөйлеу анықталмады немесе мәтін бос."
                    if not transcript.strip()
                    else "Белгісіз немесе рұқсат етілмеген команда."
                )
                return CommandResult(
                    "rejected", transcript, intent, params, message,
                    perf_counter() - started,
                )

            on_stage("executing")
            # execute_command validates again at the actual dispatch boundary.
            message = self._executor(intent, **params)
            return CommandResult(
                "success", transcript, intent, params, message,
                perf_counter() - started,
            )
        except Exception as exc:
            return CommandResult(
                "error", transcript, intent, params, f"Команда қатесі: {exc}",
                perf_counter() - started,
            )
