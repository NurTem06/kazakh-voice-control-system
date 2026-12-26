"""MTR integration tests: real NLU + validator, mocked hardware/execution."""
import unittest
from unittest.mock import Mock

from backend.app.command_service import CommandService


class TestMTRCommandService(unittest.TestCase):
    def setUp(self):
        self.executor = Mock(return_value="OK")
        self.audio = object()
        self.recorder = Mock(return_value=(self.audio, 16000))
        self.engine = Mock()
        self.engine_factory = Mock(return_value=self.engine)
        self.service = CommandService(
            recorder=self.recorder,
            engine_factory=self.engine_factory,
            executor=self.executor,
        )

    def test_typed_calculator_executes_registered_intent(self):
        result = self.service.run_text("Калькуляторды аш!")
        self.assertEqual((result.status, result.intent), ("success", "open_calculator"))
        self.executor.assert_called_once_with("open_calculator")
        self.engine_factory.assert_not_called()
        self.recorder.assert_not_called()
        self.assertGreaterEqual(result.latency_seconds, 0)

    def test_unknown_negated_ambiguous_and_empty_never_execute(self):
        for text in ("Компьютерді өшір", "Калькуляторды ашпа",
                     "Калькуляторды аш және браузерді аш", ""):
            with self.subTest(text=text):
                self.assertEqual(self.service.run_text(text).status, "rejected")
        self.executor.assert_not_called()

    def test_search_passes_query_as_data(self):
        result = self.service.run_text("Google-дан Астана ізде")
        self.assertEqual(result.status, "success")
        self.executor.assert_called_once_with("web_search", query="Астана")

    def test_oversized_search_rejected_by_validator(self):
        result = self.service.run_text("Google-дан " + "а" * 201 + " ізде")
        self.assertEqual(result.status, "rejected")
        self.assertEqual(result.intent, "web_search")
        self.executor.assert_not_called()

    def test_voice_pipeline_reaches_executor(self):
        self.engine.transcribe.return_value = "Калькуляторды аш."
        stages = []
        result = self.service.run_voice(on_stage=stages.append)
        self.assertEqual(result.status, "success")
        self.assertEqual(result.transcript, "Калькуляторды аш.")
        self.recorder.assert_called_once_with(5)
        self.engine.transcribe.assert_called_once_with(self.audio, 16000)
        self.executor.assert_called_once_with("open_calculator")
        self.assertEqual(stages, [
            "loading_model", "recording", "recognizing", "validating", "executing"
        ])

    def test_silence_rejected_never_executes(self):
        self.engine.transcribe.return_value = ""
        result = self.service.run_voice()
        self.assertEqual(result.status, "rejected")
        self.executor.assert_not_called()

    def test_asr_unknown_rejected_never_executes(self):
        self.engine.transcribe.return_value = "Browser.dh"
        self.assertEqual(self.service.run_voice().status, "rejected")
        self.executor.assert_not_called()

    def test_voice_negated_command_never_executes(self):
        self.engine.transcribe.return_value = "Калькуляторды ашпа"
        self.assertEqual(self.service.run_voice().status, "rejected")
        self.executor.assert_not_called()

    def test_model_cached_between_requests(self):
        self.engine.transcribe.return_value = "Уақытты көрсет"
        self.service.run_voice()
        self.service.run_voice()
        self.engine_factory.assert_called_once_with("small")
        self.assertEqual(self.recorder.call_count, 2)

    def test_model_failure_preserves_text_fallback(self):
        self.engine_factory.side_effect = RuntimeError("model unavailable")
        self.assertEqual(self.service.run_voice().status, "error")
        self.recorder.assert_not_called()
        self.executor.assert_not_called()
        self.assertEqual(self.service.run_text("Уақытты көрсет").status, "success")

    def test_microphone_failure_preserves_text_fallback(self):
        self.recorder.side_effect = RuntimeError("microphone denied")
        self.assertEqual(self.service.run_voice().status, "error")
        self.engine.transcribe.assert_not_called()
        self.executor.assert_not_called()
        self.assertEqual(self.service.run_text("Уақытты көрсет").status, "success")

    def test_asr_failure_preserves_text_fallback(self):
        self.engine.transcribe.side_effect = RuntimeError("ASR unavailable")
        self.assertEqual(self.service.run_voice().status, "error")
        self.executor.assert_not_called()
        self.assertEqual(self.service.run_text("Уақытты көрсет").status, "success")

    def test_executor_failure_then_recovery(self):
        self.executor.side_effect = [OSError("app unavailable"), "OK"]
        self.assertEqual(self.service.run_text("Калькуляторды аш").status, "error")
        self.assertEqual(self.service.run_text("Уақытты көрсет").status, "success")

    def test_invalid_recording_duration_never_activates_microphone(self):
        self.assertEqual(self.service.run_voice(0).status, "error")
        self.engine_factory.assert_not_called()
        self.recorder.assert_not_called()


if __name__ == "__main__":
    unittest.main()
