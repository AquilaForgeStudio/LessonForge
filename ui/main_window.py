from PySide6.QtWidgets import QMainWindow
from PySide6.QtGui import QIcon

from ui.main_ui import MainUI

from util.path import internal_path


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("LessonForge")
        self.setWindowIcon(QIcon(str(internal_path("resources/icons/app-icon.png"))))
        self.setMinimumSize(1000,650)

        self.main_ui = MainUI()
        self.setCentralWidget(self.main_ui)

        self.setup_menu()

    def setup_menu(self):
        menu_bar = self.menuBar()

        file_menu = menu_bar.addMenu("File")
        edit_menu = menu_bar.addMenu("Edit")
        help_menu = menu_bar.addMenu("Help")