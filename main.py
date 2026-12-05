import sys

from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow
from core.bootloader import BootLoader


def main():
    app = QApplication(sys.argv)

    window = MainWindow()
    window.showMaximized()

    bootloader = BootLoader(window)
    bootloader.start()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()