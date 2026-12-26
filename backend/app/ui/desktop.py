"""Actual Qazaq Voice desktop prototype (not an HTML simulation).

Qt stays responsive while the existing CommandService handles audio, ASR,
validation and execution on one background thread.
"""
from datetime import datetime
import sys

from PySide6.QtCore import QObject, QThread, Qt, Signal, Slot
from PySide6.QtGui import QCloseEvent, QFont
from PySide6.QtWidgets import (
    QApplication, QFrame, QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QMainWindow, QPlainTextEdit, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget,
)

from ..command_service import CommandResult, CommandService
from ..commands.registry import execute_command


COLORS = {
    "success": "#76e4b6",
    "rejected": "#f5c783",
    "error": "#ff919f",
    "ready": "#a9b7d0",
    "busy": "#a7a0ff",
}

STAGE_LABELS = {
    "loading_model": "Whisper моделі жүктелуде…",
    "recording": "Қазір сөйлеңіз — 5 секунд",
    "recognizing": "Сөйлеу танылуда…",
    "validating": "Команда тексерілуде…",
    "executing": "Команда орындалуда…",
}

STATUS_LABELS = {
    "success": "Орындалды",
    "rejected": "Қабылданбады",
    "error": "Қате",
}

EXAMPLES = (
    "Калькуляторды аш", "Блокнотты аш",
    "Браузерді аш", "Уақытты көрсет",
    "Дыбысты көтер", "Дыбысты азайт",
    "Google-дан Астана ізде",
)

STYLESHEET = """
QWidget { background: #101420; color: #e8edf7; font-size: 13px; }
QMainWindow { background: #101420; }
QFrame#panel { background: #181e2d; border: 1px solid #2a354a; border-radius: 16px; }
QFrame#panel QLabel { background: transparent; }
QLabel#brand { font-size: 29px; font-weight: 700; color: #f1f4fc; }
QLabel#subtitle { color: #98a5bd; font-size: 12px; }
QLabel#heading { font-size: 17px; font-weight: 650; color: #f1f4fc; }
QLabel#label { color: #a1aec6; font-size: 12px; }
QLabel#value { color: #f0f4fc; font-size: 14px; }
QLabel#status { font-size: 14px; font-weight: 650; }
QLabel#hero { font-size: 22px; font-weight: 700; color: #f1f4fc; }
QLabel#mark { color: #c2b9ff; background: #322b58; border-radius: 12px;
              font-size: 20px; font-weight: 700; padding: 8px; }
QPushButton { background: #242e42; border: 1px solid #37435a; border-radius: 9px;
              padding: 9px 13px; color: #dce3f1; text-align: center; }
QPushButton:hover { background: #2f3b55; border-color: #8175d9; }
QPushButton:focus { border: 2px solid #b4aaff; }
QPushButton:disabled { background: #1d2434; color: #68758d; border-color: #30384b; }
QPushButton#primary { background: #a99cff; color: #15132a; font-weight: 700;
                      border: 1px solid #a99cff; padding: 12px 20px; }
QPushButton#primary:hover { background: #c0b5ff; }
QPushButton#primary:disabled { background: #494468; color: #a6a1c1; border-color: #494468; }
QPushButton#ghost { border: 0px; background: transparent; color: #acb8cf; padding: 5px; }
QPushButton#ghost:hover { color: #fff; background: #263149; }
QLineEdit { background: #111726; border: 1px solid #37435a; border-radius: 9px;
            padding: 11px 12px; color: #eef2ff; selection-background-color: #7268bd; }
QLineEdit:focus { border: 2px solid #a99cff; }
QLineEdit:disabled { color: #7d8aa2; }
QPlainTextEdit#output { background: #131927; border: 1px solid #29344a;
                        border-radius: 7px; color: #eef2ff; padding: 3px 5px; }
QListWidget { background: #111726; border: 1px solid #2a354a; border-radius: 9px;
              padding: 5px; color: #dae2f0; outline: none; }
QListWidget::item { padding: 9px 7px; border-bottom: 1px solid #29344a; }
QListWidget::item:selected { background: #2a3450; }
QToolTip { color: #e8edf7; background: #263149; border: 1px solid #53617b; }
"""


def label(text="", name=None, wrap=False):
    item = QLabel()
    item.setTextFormat(Qt.TextFormat.PlainText)
    item.setText(text)
    if name:
        item.setObjectName(name)
    item.setWordWrap(wrap)
    return item


class PlainOutput(QPlainTextEdit):
    """Compact, scrollable output; treat ASR/user text only as plain text."""

    def setText(self, value):
        self.setPlainText(value)

    def text(self):
        return self.toPlainText()


def panel():
    frame = QFrame()
    frame.setObjectName("panel")
    layout = QVBoxLayout(frame)
    layout.setContentsMargins(20, 20, 20, 20)
    layout.setSpacing(12)
    return frame, layout


def _desktop_executor(intent, **params):
    """Initialize COM in the worker only for volume endpoint operations."""
    if sys.platform != "win32" or intent not in ("volume_up", "volume_down"):
        return execute_command(intent, **params)

    import comtypes
    comtypes.CoInitialize()
    try:
        return execute_command(intent, **params)
    finally:
        comtypes.CoUninitialize()


class CommandWorker(QObject):
    stage_changed = Signal(str)
    completed = Signal(object)

    def __init__(self, service=None):
        super().__init__()
        self.service = (
            service if service is not None
            else CommandService(executor=_desktop_executor)
        )

    @Slot(str, str)
    def process(self, source, text):
        try:
            if source == "voice":
                result = self.service.run_voice(on_stage=self.stage_changed.emit)
            elif source == "text":
                result = self.service.run_text(text, on_stage=self.stage_changed.emit)
            else:
                result = CommandResult(status="error", message="Белгісіз енгізу түрі.")
        except Exception as exc:
            result = CommandResult(status="error", message=f"Қате: {exc}")
        self.completed.emit(result)


class MainWindow(QMainWindow):
    requested = Signal(str, str)

    def __init__(self, service=None):
        super().__init__()
        self.setWindowTitle("Qazaq Voice — MTR")
        self.resize(1060, 780)
        self.setMinimumSize(920, 760)
        self.setStyleSheet(STYLESHEET)
        self._busy = False
        self._source = ""
        self._example_buttons = []

        self._build_ui()
        self._worker_thread = QThread(self)
        self._worker = CommandWorker(service)
        self._worker.moveToThread(self._worker_thread)
        self.requested.connect(self._worker.process)
        self._worker.stage_changed.connect(self._on_stage)
        self._worker.completed.connect(self._on_completed)
        self._worker_thread.finished.connect(self._worker.deleteLater)
        self._worker_thread.start()

    def _build_ui(self):
        root = QWidget()
        self.setCentralWidget(root)
        outer = QVBoxLayout(root)
        outer.setContentsMargins(26, 22, 26, 22)
        outer.setSpacing(18)

        header = QHBoxLayout()
        mark = label("QV", "mark")
        mark.setAlignment(Qt.AlignmentFlag.AlignCenter)
        mark.setFixedSize(52, 52)
        header.addWidget(mark)
        brand = QVBoxLayout()
        brand.setSpacing(2)
        brand.addWidget(label("Qazaq Voice", "brand"))
        brand.addWidget(label("Қазақ тіліндегі Windows көмекшісі", "subtitle"))
        header.addLayout(brand)
        header.addStretch()
        model = label("Whisper small · Local ASR", "subtitle")
        header.addWidget(model, alignment=Qt.AlignmentFlag.AlignRight)
        outer.addLayout(header)

        columns = QHBoxLayout()
        columns.setSpacing(18)
        left = QVBoxLayout()
        right = QVBoxLayout()
        left.setSpacing(16)
        right.setSpacing(16)
        columns.addLayout(left, 11)
        columns.addLayout(right, 9)
        outer.addLayout(columns, 1)

        voice_frame, voice = panel()
        voice_frame.setMinimumHeight(200)
        voice.addWidget(label("Дауыспен басқару", "heading"))
        voice.addSpacing(6)
        self.voice_state = label("Командаға дайын", "hero", True)
        self.voice_state.setAlignment(Qt.AlignmentFlag.AlignCenter)
        voice.addWidget(self.voice_state, 1)
        voice_hint = label("Батырманы басып, қазақша команда айтыңыз.", "subtitle", True)
        voice_hint.setAlignment(Qt.AlignmentFlag.AlignCenter)
        voice.addWidget(voice_hint)
        voice.addSpacing(5)
        self.listen_button = QPushButton("Тыңдау  ·  5 сек")
        self.listen_button.setObjectName("primary")
        self.listen_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.listen_button.setMinimumHeight(48)
        self.listen_button.setToolTip("Микрофон тек осы батырманы басқанда іске қосылады.")
        self.listen_button.clicked.connect(self.start_voice)
        voice.addWidget(self.listen_button)
        left.addWidget(voice_frame, 5)

        text_frame, text_layout = panel()
        text_frame.setMinimumHeight(330)
        text_layout.addWidget(label("Мәтінмен басқару", "heading"))
        input_row = QHBoxLayout()
        input_row.setSpacing(8)
        self.command_input = QLineEdit()
        self.command_input.setPlaceholderText("Мысалы: Калькуляторды аш")
        self.command_input.setAccessibleName("Мәтіндік команда")
        self.command_input.setMaxLength(500)
        self.command_input.returnPressed.connect(self.start_text)
        self.command_input.textChanged.connect(self._update_text_button)
        input_row.addWidget(self.command_input, 1)
        self.execute_button = QPushButton("Орындау")
        self.execute_button.clicked.connect(self.start_text)
        self.execute_button.setEnabled(False)
        input_row.addWidget(self.execute_button)
        text_layout.addLayout(input_row)
        text_layout.addWidget(label("Мысалдар", "label"))
        examples_grid = QGridLayout()
        examples_grid.setHorizontalSpacing(7)
        examples_grid.setVerticalSpacing(7)
        for i, example in enumerate(EXAMPLES):
            button = QPushButton(example)
            button.setToolTip("Мәтін өрісіне енгізу")
            button.setMinimumHeight(35)
            button.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            button.clicked.connect(lambda _checked=False, value=example: self._fill_example(value))
            if i == len(EXAMPLES) - 1:
                examples_grid.addWidget(button, i // 2, 0, 1, 2)
            else:
                examples_grid.addWidget(button, i // 2, i % 2)
            self._example_buttons.append(button)
        text_layout.addLayout(examples_grid)
        left.addWidget(text_frame, 6)

        result_frame, results = panel()
        result_frame.setMinimumHeight(300)
        results.setSpacing(9)
        result_header = QHBoxLayout()
        result_header.addWidget(label("Команда нәтижесі", "heading"))
        result_header.addStretch()
        self.status_label = label("Дайын", "status")
        self.status_label.setStyleSheet(f"color: {COLORS['ready']};")
        result_header.addWidget(self.status_label)
        results.addLayout(result_header)

        self.transcript = self._multiline_field(results, "Танылған / енгізілген мәтін")
        metrics = QHBoxLayout()
        metrics.setSpacing(12)
        intent_column = QVBoxLayout()
        intent_column.setSpacing(4)
        time_column = QVBoxLayout()
        time_column.setSpacing(4)
        self.intent = self._field(intent_column, "Intent")
        self.latency = self._field(time_column, "Өңдеу уақыты")
        metrics.addLayout(intent_column, 3)
        metrics.addLayout(time_column, 2)
        results.addLayout(metrics)
        self.feedback = self._multiline_field(results, "Жауап", "Әлі команда жоқ.")
        results.addStretch()
        right.addWidget(result_frame, 6)

        history_frame, history_layout = panel()
        history_frame.setMinimumHeight(175)
        history_header = QHBoxLayout()
        history_header.addWidget(label("Соңғы командалар", "heading"))
        history_header.addStretch()
        self.clear_button = QPushButton("Тазалау")
        self.clear_button.setObjectName("ghost")
        self.clear_button.clicked.connect(self.clear_history)
        self.clear_button.setEnabled(False)
        history_header.addWidget(self.clear_button)
        history_layout.addLayout(history_header)
        self.history = QListWidget()
        self.history.setAccessibleName("Осы сеанстың командалар тарихы")
        self.history.setWordWrap(True)
        history_layout.addWidget(self.history, 1)
        history_layout.addWidget(label("Тарих тек осы сеанста сақталады.", "subtitle", True))
        right.addWidget(history_frame, 5)

        footer = QHBoxLayout()
        footer.addWidget(label("Микрофон тек тыңдау кезінде қосылады. Аудио файл сақталмайды.", "subtitle", True), 1)
        footer.addWidget(label("MTR  ·  Windows 11", "subtitle"))
        outer.addLayout(footer)

    @staticmethod
    def _field(layout, heading, initial="—"):
        layout.addWidget(label(heading, "label"))
        value = label(initial, "value", True)
        value.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        value.setMaximumHeight(78)
        layout.addWidget(value)
        return value

    @staticmethod
    def _multiline_field(layout, heading, initial="—"):
        layout.addWidget(label(heading, "label"))
        output = PlainOutput()
        output.setObjectName("output")
        output.setReadOnly(True)
        output.setAccessibleName(heading)
        output.setFixedHeight(60)
        output.setText(initial)
        layout.addWidget(output)
        return output

    @Slot()
    def _update_text_button(self):
        self.execute_button.setEnabled(not self._busy and bool(self.command_input.text().strip()))

    def _fill_example(self, value):
        if not self._busy:
            self.command_input.setText(value)
            self.command_input.setFocus()

    @Slot()
    def start_text(self):
        text = self.command_input.text().strip()
        if text and not self._busy:
            self._begin("text", text)

    @Slot()
    def start_voice(self):
        if not self._busy:
            self._begin("voice", "")

    def _begin(self, source, text):
        self._source = source
        self._set_busy(True)
        self.transcript.setText(text or "—")
        self.intent.setText("—")
        self.latency.setText("—")
        self.feedback.setText("Команда өңделуде…")
        self._set_status("Өңделуде", "busy")
        self.voice_state.setText("Жүктелуде…" if source == "voice" else "Мәтіндік команда")
        self.requested.emit(source, text)

    def _set_busy(self, value):
        self._busy = value
        self.command_input.setEnabled(not value)
        self.listen_button.setEnabled(not value)
        for button in self._example_buttons:
            button.setEnabled(not value)
        self._update_text_button()

    def _set_status(self, text, key):
        self.status_label.setText(text)
        self.status_label.setStyleSheet(f"color: {COLORS[key]};")

    @Slot(str)
    def _on_stage(self, stage):
        message = STAGE_LABELS.get(stage, "Өңделуде…")
        self.voice_state.setText(message)
        self.feedback.setText(message)

    @Slot(object)
    def _on_completed(self, result):
        status = result.status if result.status in STATUS_LABELS else "error"
        self._set_status(STATUS_LABELS[status], status)
        self.transcript.setText(result.transcript or "—")
        self.intent.setText(result.intent or "—")
        self.latency.setText(
            f"{result.latency_seconds:.3f} сек" if result.latency_seconds is not None else "—"
        )
        self.feedback.setText(result.message)
        self.voice_state.setText("Командаға дайын")
        self.listen_button.setText("Тыңдау  ·  5 сек")

        # The user can inspect the current result and recent requests.
        # No recordings, transcripts, or history are saved to disk.
        timestamp = datetime.now().strftime("%H:%M")
        summary = result.transcript or "(Бос / қатесі бар енгізу)"
        entry = QListWidgetItem(f"{STATUS_LABELS[status]}  ·  {timestamp}\n{summary}\n{result.intent}")
        entry.setToolTip(result.message)
        self.history.insertItem(0, entry)
        while self.history.count() > 8:
            self.history.takeItem(self.history.count() - 1)
        self.clear_button.setEnabled(True)
        if self._source == "text":
            self.command_input.clear()
        self._set_busy(False)
        if self._source == "text":
            self.command_input.setFocus()

    @Slot()
    def clear_history(self):
        self.history.clear()
        self.clear_button.setEnabled(False)

    def closeEvent(self, event: QCloseEvent):
        # Do not destroy a running Qt/Whisper worker or issue another command
        # while it is processing. Capture is bounded to five seconds.
        if self._busy:
            self.voice_state.setText("Аяқталуын күтіңіз…")
            event.ignore()
            return
        self._worker_thread.quit()
        self._worker_thread.wait()
        event.accept()


def main():
    if sys.platform == "win32":
        # Import on the GUI thread first; comtypes initializes its importing
        # apartment. Volume dispatch explicitly initializes the worker's own.
        import comtypes  # noqa: F401
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))
    app.setStyle("Fusion")
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
