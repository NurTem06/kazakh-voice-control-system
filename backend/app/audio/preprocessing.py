
import numpy as np
from math import gcd
from scipy.signal import resample_poly


def preprocess_audio(audio: np.ndarray) -> np.ndarray:

    audio = np.asarray(audio, dtype=np.float32)

    if audio.ndim == 2 and audio.shape[1] == 1:
        audio = audio[:, 0]

    if audio.ndim != 1:
        raise ValueError("Expected mono audio.")

    if audio.size == 0:
        raise ValueError("Audio is empty.")

    if not np.all(np.isfinite(audio)):
        raise ValueError("Audio contains invalid values.")

    audio = np.clip(audio, -1.0, 1.0)

    return audio


def calculate_rms(audio: np.ndarray) -> float:
    return float(np.sqrt(np.mean(np.square(audio))))


def calculate_peak(audio: np.ndarray) -> float:
    return float(np.max(np.abs(audio)))


def is_silent(
    audio: np.ndarray,
    threshold: float = 0.005
) -> bool:

    return calculate_rms(audio) < threshold

def resample_audio(
    audio: np.ndarray,
    original_rate: int,
    target_rate: int = 16000
) -> np.ndarray:

    if original_rate <= 0 or target_rate <= 0:
        raise ValueError("Invalid sample rate.")

    audio = preprocess_audio(audio)

    if original_rate == target_rate:
        return audio

    divisor = gcd(original_rate, target_rate)

    up = target_rate // divisor
    down = original_rate // divisor

    result = resample_poly(audio, up, down)

    return preprocess_audio(result)
