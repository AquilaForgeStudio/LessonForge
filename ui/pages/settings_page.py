from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt


class SettingsPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        label = QLabel("설정\n\n현재 개발 중입니다.")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(label)