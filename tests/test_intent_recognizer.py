
import unittest

from backend.app.nlu.normalizer import normalize_text
from backend.app.nlu.intent_recognizer import recognize_intent


class TestTextNormalization(unittest.TestCase):

    def test_uppercase(self):
        self.assertEqual(
            normalize_text("КАЛЬКУЛЯТОРДЫ АШ"),
            "калькуляторды аш"
        )

    def test_whitespace(self):
        self.assertEqual(
            normalize_text("  калькуляторды   аш  "),
            "калькуляторды аш"
        )

    def test_punctuation(self):
        self.assertEqual(
            normalize_text("Калькуляторды аш!"),
            "калькуляторды аш"
        )


class TestIntentRecognition(unittest.TestCase):

    def test_calculator(self):
        self.assertEqual(
            recognize_intent("Калькуляторды ашып бер"),
            ("open_calculator", {})
        )

    def test_browser(self):
        self.assertEqual(
            recognize_intent("Браузерді іске қос"),
            ("open_browser", {})
        )

    def test_notepad(self):
        self.assertEqual(
            recognize_intent("Маған блокнот керек"),
            ("open_notepad", {})
        )

    def test_volume_up(self):
        self.assertEqual(
            recognize_intent("Дыбысты жоғарылат"),
            ("volume_up", {})
        )

    def test_volume_down(self):
        self.assertEqual(
            recognize_intent("Дыбысты төмендет"),
            ("volume_down", {})
        )

    def test_time(self):
        self.assertEqual(
            recognize_intent("Қазір сағат неше?"),
            ("show_time", {})
        )

    def test_search(self):
        self.assertEqual(
            recognize_intent("Google-дан Астана ізде"),
            ("web_search", {"query": "Астана"})
        )

    def test_unknown(self):
        self.assertEqual(
            recognize_intent("Компьютерді өшір"),
            ("UNKNOWN", {})
        )

    def test_empty(self):
        self.assertEqual(
            recognize_intent(""),
            ("UNKNOWN", {})
        )

    def test_negative_command(self):
        self.assertEqual(
            recognize_intent("Калькуляторды ашпа"),
            ("UNKNOWN", {})
        )

    def test_ambiguous_command(self):
        self.assertEqual(
            recognize_intent(
                "Калькуляторды аш және браузерді аш"
            ),
            ("UNKNOWN", {})
        )


if __name__ == "__main__":
    unittest.main()
