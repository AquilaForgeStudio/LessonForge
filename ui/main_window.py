from PySide6.QtWidgets import (
    QMainWindow,
    QStackedWidget,
)

from ui.splash import SplashWidget
from ui.main_ui import MainUI


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("LessonForge")

        self.stack = QStackedWidget()

        self.splash = SplashWidget()
        self.main_ui = MainUI()

        self.stack.addWidget(self.splash)
        self.stack.addWidget(self.main_ui)

        self.setCentralWidget(self.stack)

        self.stack.setCurrentWidget(self.splash)

        self.setup_menu()

    def setup_menu(self):
        menu_bar = self.menuBar()

        file_menu = menu_bar.addMenu("File")
        edit_menu = menu_bar.addMenu("Edit")
        help_menu = menu_bar.addMenu("Help")

    def show_main_ui(self):
        self.stack.setCurrentWidget(self.main_ui)