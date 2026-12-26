"""Handler and dispatch tests. No desktop app or audio endpoint is changed."""
import os
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
from urllib.parse import parse_qs, urlsplit

from backend.app.commands import executor
from backend.app.commands.registry import COMMAND_REGISTRY, execute_command


class TestMTRWindowsHandlers(unittest.TestCase):
    def test_calculator_uses_fixed_path(self):
        with patch.dict(os.environ, {"SystemRoot": "C:/Windows"}), \
             patch.object(executor.subprocess, "Popen") as popen:
            execute_command("open_calculator")
        popen.assert_called_once_with([str(Path("C:/Windows") / "System32" / "calc.exe")])

    def test_notepad_uses_fixed_path(self):
        with patch.dict(os.environ, {"SystemRoot": "C:/Windows"}), \
             patch.object(executor.subprocess, "Popen") as popen:
            execute_command("open_notepad")
        popen.assert_called_once_with([str(Path("C:/Windows") / "System32" / "notepad.exe")])

    def test_browser_uses_fixed_https_url(self):
        with patch.object(executor.webbrowser, "open", return_value=True) as browser:
            execute_command("open_browser")
        browser.assert_called_once_with("https://www.google.com/")

    def test_search_query_is_encoded_not_executed(self):
        query = "Астана & x=1"
        with patch.object(executor.webbrowser, "open", return_value=True) as browser:
            execute_command("web_search", query=query)
        url = urlsplit(browser.call_args.args[0])
        self.assertEqual((url.scheme, url.netloc, url.path), ("https", "www.google.com", "/search"))
        self.assertEqual(parse_qs(url.query), {"q": [query]})

    def test_web_browser_failure_propagates(self):
        with patch.object(executor.webbrowser, "open", return_value=False):
            with self.assertRaises(RuntimeError):
                execute_command("open_browser")

    def test_volume_bounds(self):
        for intent, current, expected in (
            ("volume_up", .95, 1.0),
            ("volume_down", .05, 0.0),
            ("volume_up", .50, .60),
            ("volume_down", .50, .40),
        ):
            with self.subTest(intent=intent, current=current):
                endpoint = Mock()
                endpoint.GetMasterVolumeLevelScalar.side_effect = [current, expected]
                with patch.object(executor, "_get_endpoint_volume", return_value=endpoint):
                    result = execute_command(intent)
                actual, context = endpoint.SetMasterVolumeLevelScalar.call_args.args
                self.assertAlmostEqual(actual, expected)
                self.assertIsNone(context)
                self.assertIn(f"{round(expected * 100)}%", result)

    def test_registry_rejects_invalid_params_before_handler(self):
        fake = Mock()
        with patch.dict(COMMAND_REGISTRY, {"open_calculator": fake}):
            for intent, params in (
                ("open_calculator", {"path": "anything"}),
                ("UNKNOWN", {}),
                ("web_search", {"query": ""}),
                ("web_search", {"query": "x" * 201}),
                ("web_search", {"query": "x", "url": "anything"}),
            ):
                with self.subTest(intent=intent, params=params):
                    with self.assertRaises(ValueError):
                        execute_command(intent, **params)
        fake.assert_not_called()


if __name__ == "__main__":
    unittest.main()
