
import unittest
import tempfile
import wave
from pathlib import Path

import numpy as np

from backend.app.audio.preprocessing import (
    preprocess_audio,
    calculate_rms,
    calculate_peak,
    is_silent
)

from backend.app.audio.wav_utils import save_wav


class TestAudioProcessing(unittest.TestCase):

    def test_mono_conversion(self):
        audio = np.zeros((16000, 1))
        result = preprocess_audio(audio)

        self.assertEqual(result.shape, (16000,))

    def test_clipping(self):
        audio = np.array([-2.0, 0.0, 2.0])
        result = preprocess_audio(audio)

        np.testing.assert_allclose(
            result,
            [-1.0, 0.0, 1.0]
        )

    def test_empty_audio(self):
        with self.assertRaises(ValueError):
            preprocess_audio(np.array([]))

    def test_invalid_audio(self):
        with self.assertRaises(ValueError):
            preprocess_audio(np.array([np.nan]))

    def test_silence(self):
        audio = np.zeros(16000)

        self.assertTrue(is_silent(audio))

    def test_non_silent_audio(self):
        audio = np.full(16000, 0.2)

        self.assertFalse(is_silent(audio))

    def test_rms(self):
        audio = np.array([0.5, -0.5])

        self.assertAlmostEqual(
            calculate_rms(audio), 0.5
        )

    def test_peak(self):
        audio = np.array([0.2, -0.8, 0.5])

        self.assertAlmostEqual(
            calculate_peak(audio), 0.8
        )

    def test_save_wav(self):

        audio = np.zeros(16000)

        with tempfile.TemporaryDirectory() as folder:

            path = Path(folder) / "test.wav"

            save_wav(audio, 16000, str(path))

            with wave.open(str(path), "rb") as file:

                self.assertEqual(file.getnchannels(), 1)
                self.assertEqual(file.getframerate(), 16000)
                self.assertEqual(file.getsampwidth(), 2)
                self.assertEqual(file.getnframes(), 16000)


if __name__ == "__main__":
    unittest.main()
