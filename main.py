
import os
import sys

# Qt Multimedia 로그 설정
os.environ["QT_LOGGING_RULES"] = "qt.multimedia.ffmpeg*=false"

from PySide6.QtWidgets import QApplication

from core.bootloader import BootLoader
from ui.main_window import MainWindow
from ui.splash import SplashScreen


def main():
    app = QApplication(sys.argv)

    splash = SplashScreen()
    splash.show()
    app.processEvents()

    window = MainWindow()

    bootloader = BootLoader(window)
    bootloader.start()

    window.showMaximized()
    splash.finish(window)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
