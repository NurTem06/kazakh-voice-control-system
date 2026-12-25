
import numpy as np

from faster_whisper import WhisperModel
from time import perf_counter

from ..audio.preprocessing import (
    preprocess_audio,
    resample_audio,
    is_silent
)

class WhisperEngine:

    def __init__(
        self,
        model_size: str = "small",
        device: str = "cpu",
        compute_type: str = "int8"
    ):

        self.model_size = model_size
        self.device = device
        self.compute_type = compute_type

        print(f"Loading Whisper model: {model_size}")
        print(f"Device: {device}")
        print(f"Compute type: {compute_type}")

        start = perf_counter()

        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type
        )

        loading_time = perf_counter() - start

        print(f"Model loaded in {loading_time:.2f}s")

    def transcribe(
        self,
        audio: np.ndarray,
        sample_rate: int
    ) -> str:

        audio = preprocess_audio(audio)

        audio = resample_audio(
            audio,
            original_rate=sample_rate,
            target_rate=16000
        )

        if is_silent(audio):
            return ""

        segments, info = self.model.transcribe(
            audio,
            language="kk",
            task="transcribe",
            beam_size=5,
            vad_filter=True,
            condition_on_previous_text=False
        )

        text = " ".join(
            segment.text.strip()
            for segment in segments
        )

        return text.strip()