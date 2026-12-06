from PySide6.QtWidgets import QMainWindow

from ui.main_ui import MainUI


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("LessonForge")

        self.main_ui = MainUI()
        self.setCentralWidget(self.main_ui)

        self.setup_menu()

    def setup_menu(self):
        menu_bar = self.menuBar()

        file_menu = menu_bar.addMenu("File")
        edit_menu = menu_bar.addMenu("Edit")
        help_menu = menu_bar.addMenu("Help")