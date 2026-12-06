from PySide6.QtWidgets import QSplashScreen
from PySide6.QtGui import QPixmap, QColor
from PySide6.QtCore import Qt


class SplashScreen(QSplashScreen):
    def __init__(self):
        pixmap = QPixmap(600, 400)
        pixmap.fill(QColor("#FFFFFF"))

        super().__init__(pixmap)

        self.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)