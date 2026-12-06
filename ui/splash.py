from PySide6.QtWidgets import QSplashScreen
from PySide6.QtGui import QPixmap, QColor, QPainter, QFont
from PySide6.QtCore import Qt


class SplashScreen(QSplashScreen):
    def __init__(self):
        pixmap = QPixmap(600, 400)
        pixmap.fill(QColor("#FFFFFF"))

        painter = QPainter(pixmap)

        painter.setPen(QColor("#012561"))
        painter.setFont(QFont("Russo One", 30, QFont.Weight.Bold))
        painter.drawText(
            pixmap.rect(),
            Qt.AlignmentFlag.AlignCenter,
            "LessonForge"
        )

        painter.setPen(QColor("#777777"))
        painter.setFont(QFont("Arial", 10))
        painter.drawText(
            pixmap.rect().adjusted(0, 100, 0, 0),
            Qt.AlignmentFlag.AlignCenter,
            "Initializing application..."
        )

        painter.end()

        super().__init__(pixmap)

        self.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)