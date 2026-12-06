
import sys

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow
from core.bootloader import BootLoader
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
