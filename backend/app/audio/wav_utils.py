
import wave
from pathlib import Path

import numpy as np

from .preprocessing import preprocess_audio


def save_wav(
    audio: np.ndarray,
    sample_rate: int,
    file_path: str
) -> Path:

    audio = preprocess_audio(audio)

    pcm_audio = (audio * 32767).astype("<i2")

    path = Path(file_path)

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with wave.open(str(path), "wb") as wav_file:

        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(pcm_audio.tobytes())

    return path
