"""Qt offscreen integration tests using real command logic and mocked I/O."""
import os
import threading
import time
import unittest
from unittest.mock import Mock, patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
if os.name == "nt":
    # Qt's offscreen plugin may not discover Windows' installed fonts itself.
    fonts = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts")
    if os.path.isdir(fonts):
        os.environ.setdefault("QT_QPA_FONTDIR", fonts)
try:
    from PySide6.QtCore import Qt
    from PySide6.QtTest import QTest
    from PySide6.QtWidgets import QApplication
except ImportError as exc:
    raise unittest.SkipTest("Install backend/requirements-desktop.txt for Qt tests.") from exc

from backend.app.command_service import CommandService
from backend.app.ui import desktop
from backend.app.ui.desktop import MainWindow


class TestDesktopExecutor(unittest.TestCase):
    def test_windows_com_only_for_volume_and_cleanup_on_failure(self):
        # Exercise the Windows branch without activating real COM or changing volume.
        com = Mock()
        with patch.object(desktop.sys, "platform", "win32"), \
             patch.dict(desktop.sys.modules, {"comtypes": com}), \
             patch.object(desktop, "execute_command", return_value="OK") as dispatch:
            self.assertEqual(desktop._desktop_executor("open_calculator"), "OK")
            com.CoInitialize.assert_not_called()
            com.CoUninitialize.assert_not_called()
            dispatch.assert_called_once_with("open_calculator")

            self.assertEqual(desktop._desktop_executor("volume_up"), "OK")
            com.CoInitialize.assert_called_once_with()
            com.CoUninitialize.assert_called_once_with()
            dispatch.assert_called_with("volume_up")

            dispatch.side_effect = RuntimeError("volume unavailable")
            with self.assertRaises(RuntimeError):
                desktop._desktop_executor("volume_down")
            self.assertEqual(com.CoInitialize.call_count, 2)
            self.assertEqual(com.CoUninitialize.call_count, 2)


class TestMTRDesktop(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])
        cls.app.setQuitOnLastWindowClosed(False)

    def setUp(self):
        self.executor = Mock(return_value="OK")
        self.recorder = Mock(return_value=(object(), 16000))
        self.engine = Mock()
        self.engine_factory = Mock(return_value=self.engine)
        self.service = CommandService(
            recorder=self.recorder, engine_factory=self.engine_factory,
            executor=self.executor,
        )
        self.release = threading.Event()
        self.window = MainWindow(service=self.service)
        self.window.show()
        self.app.processEvents()

    def tearDown(self):
        self.release.set()
        self.wait_until(lambda: not self.window._busy)
        self.window.close()
        self.app.processEvents()

    def wait_until(self, predicate):
        deadline = time.monotonic() + 10
        while not predicate() and time.monotonic() < deadline:
            self.app.processEvents()
            # Explicitly release the Python GIL so the QThread worker can
            # schedule reliably even during the first offscreen Windows test.
            time.sleep(0.01)
        self.app.processEvents()
        self.assertTrue(
            predicate(),
            f"UI did not reach the expected state: busy={self.window._busy}; "
            f"status={self.window.status_label.text()}; "
            f"feedback={self.window.feedback.text()}",
        )

    def type_command(self, command):
        self.window.command_input.setText(command)
        QTest.mouseClick(self.window.execute_button, Qt.MouseButton.LeftButton)
        self.wait_until(lambda: not self.window._busy)

    def test_typed_command_updates_real_result(self):
        self.type_command("Калькуляторды аш")
        self.assertEqual(self.window.intent.text(), "open_calculator")
        self.assertEqual(self.window.status_label.text(), "Орындалды")
        self.assertEqual(self.window.transcript.text(), "Калькуляторды аш")
        self.executor.assert_called_once_with("open_calculator")
        self.recorder.assert_not_called()
        self.assertEqual(self.window.history.count(), 1)

    def test_example_only_fills_field_and_does_not_execute(self):
        QTest.mouseClick(self.window._example_buttons[0], Qt.MouseButton.LeftButton)
        self.assertEqual(self.window.command_input.text(), "Калькуляторды аш")
        self.executor.assert_not_called()
        self.assertTrue(self.window.execute_button.isEnabled())

    def test_enter_executes_typed_command(self):
        self.window.command_input.setText("Уақытты көрсет")
        QTest.keyClick(self.window.command_input, Qt.Key.Key_Return)
        self.wait_until(lambda: not self.window._busy)
        self.executor.assert_called_once_with("show_time")

    def test_unknown_is_displayed_and_never_executed(self):
        self.type_command("Компьютерді өшір")
        self.assertEqual(self.window.status_label.text(), "Қабылданбады")
        self.assertEqual(self.window.intent.text(), "UNKNOWN")
        self.executor.assert_not_called()
        self.assertTrue(self.window.listen_button.isEnabled())

    def test_voice_button_uses_shared_service_without_real_microphone(self):
        self.engine.transcribe.return_value = "Блокнотты аш"
        QTest.mouseClick(self.window.listen_button, Qt.MouseButton.LeftButton)
        self.wait_until(lambda: not self.window._busy)
        self.recorder.assert_called_once_with(5)
        self.executor.assert_called_once_with("open_notepad")
        self.assertEqual(self.window.transcript.text(), "Блокнотты аш")
        self.assertEqual(self.window.status_label.text(), "Орындалды")

    def test_busy_disables_other_commands_until_worker_finishes(self):
        started = threading.Event()

        def wait_for_release(*args, **kwargs):
            started.set()
            if not self.release.wait(timeout=15):
                raise TimeoutError("Busy-state test release timed out")
            return "OK"

        self.executor.side_effect = wait_for_release
        self.window.command_input.setText("Калькуляторды аш")
        # Exercise the same slot as the execute button, independent of
        # first-window focus/activation in the offscreen Windows backend.
        # Other tests already click the actual button and use Return.
        self.window.start_text()
        self.assertTrue(self.window._busy)
        self.wait_until(started.is_set)
        self.assertTrue(self.window._busy)
        self.assertFalse(self.window.listen_button.isEnabled())
        self.assertFalse(self.window.execute_button.isEnabled())
        self.assertFalse(self.window.command_input.isEnabled())
        self.assertFalse(self.window._example_buttons[0].isEnabled())
        self.assertFalse(self.window.close())  # running worker is not destroyed
        self.release.set()
        self.wait_until(lambda: not self.window._busy)
        self.assertTrue(self.window.command_input.isEnabled())
        self.assertTrue(self.window.listen_button.isEnabled())
        self.executor.assert_called_once_with("open_calculator")

    def test_error_recovery_and_clear_history(self):
        self.executor.side_effect = [RuntimeError("app unavailable"), "OK"]
        self.type_command("Калькуляторды аш")
        self.assertEqual(self.window.status_label.text(), "Қате")
        self.type_command("Уақытты көрсет")
        self.assertEqual(self.window.status_label.text(), "Орындалды")
        self.assertEqual(self.window.history.count(), 2)
        QTest.mouseClick(self.window.clear_button, Qt.MouseButton.LeftButton)
        self.assertEqual(self.window.history.count(), 0)
        self.assertFalse(self.window.clear_button.isEnabled())


if __name__ == "__main__":
    unittest.main()
