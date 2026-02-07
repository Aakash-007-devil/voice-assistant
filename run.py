import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QObject

from backend.app import VoiceAssistant, handle_command, speak
from ui.main_window import MainWindow


class Controller(QObject):
    def __init__(self, ui):
        super().__init__()
        self.ui = ui
        self.assistant = None

        self.ui.start_signal.connect(self.start)
        self.ui.stop_signal.connect(self.stop)

    def start(self):
        self.assistant = VoiceAssistant(self.on_text)
        self.assistant.start()

    def stop(self):
        if self.assistant:
            self.assistant.stop()

    def on_text(self, text):
        self.ui.add_log(f"> {text}")
        reply = handle_command(text)
        self.ui.add_log(reply)
        speak(reply)


app = QApplication(sys.argv)
window = MainWindow()
controller = Controller(window)

window.show()
sys.exit(app.exec())
