"""PA2 component tests for the existing WhisperEngine and voice_demo dry-run.
No model download, microphone recording, or Windows action is performed.
"""
import io
import unittest
from contextlib import redirect_stdout
from types import SimpleNamespace
from unittest.mock import Mock, patch

import numpy as np

from backend.app.asr.whisper_engine import WhisperEngine
from backend.app.audio.preprocessing import resample_audio
from backend.app import voice_demo


class TestPA2NeuralASR(unittest.TestCase):
    def setUp(self):
        self.engine = WhisperEngine.__new__(WhisperEngine)
        self.engine.model = Mock()
        self.engine.model.transcribe.return_value = (
            [SimpleNamespace(text=" Калькуляторды аш. ")], None
        )
        self.audio = np.full(8000, 0.1, dtype=np.float32)

    def test_resample_to_16khz(self):
        self.assertEqual(resample_audio(self.audio, 8000, 16000).size, 16000)

    def test_asr_receives_resampled_audio(self):
        self.assertEqual(self.engine.transcribe(self.audio, 8000), "Калькуляторды аш.")
        args, kwargs = self.engine.model.transcribe.call_args
        self.assertEqual(args[0].size, 16000)
        self.assertEqual(kwargs["language"], "kk")
        self.assertEqual(kwargs["task"], "transcribe")

    def test_silence_does_not_call_model(self):
        self.assertEqual(self.engine.transcribe(np.zeros(8000), 8000), "")
        self.engine.model.transcribe.assert_not_called()

    def test_invalid_sample_rate(self):
        with self.assertRaises(ValueError):
            self.engine.transcribe(self.audio, 0)
        self.engine.model.transcribe.assert_not_called()

    def test_invalid_audio(self):
        with self.assertRaises(ValueError):
            self.engine.transcribe(np.array([np.nan]), 16000)
        self.engine.model.transcribe.assert_not_called()


class TestPA2VoiceDemo(unittest.TestCase):
    def run_mocked_demo(self, transcript):
        fake_engine = Mock()
        fake_engine.transcribe.return_value = transcript
        out = io.StringIO()
        with patch.object(voice_demo, "WhisperEngine", return_value=fake_engine), \
             patch.object(voice_demo, "record_audio",
                          return_value=(np.full(16000, .1), 16000)), \
             patch("builtins.input", side_effect=["", "exit"]), \
             patch("backend.app.commands.registry.execute_command") as execute, \
             redirect_stdout(out):
            voice_demo.main()
            execute.assert_not_called()
        return out.getvalue()

    def test_calculator_approved_dry_run(self):
        output = self.run_mocked_demo("Калькуляторды аш.")
        self.assertIn("Intent: open_calculator", output)
        self.assertIn("Status: APPROVED (dry run)", output)

    def test_unknown_rejected(self):
        output = self.run_mocked_demo("Browser.dh")
        self.assertIn("Intent: UNKNOWN", output)
        self.assertIn("Status: REJECTED", output)

    def test_negated_calculator_rejected(self):
        output = self.run_mocked_demo("Калькуляторды ашпа")
        self.assertIn("Intent: UNKNOWN", output)
        self.assertIn("Status: REJECTED", output)


if __name__ == "__main__":
    unittest.main()
