
from PySide6.QtWidgets import QWidget, QHBoxLayout, QFrame, QStackedWidget

from ui.components.sidebar import Sidebar

from ui.pages.materials_page import MaterialsPage
from ui.pages.viewer_page import ViewerPage
from ui.pages.writing_page import WritingPage
from ui.pages.settings_page import SettingsPage

from util import colors


class MainUI(QWidget):
    def __init__(self):
        super().__init__()

        # Main Layout
        self.main_layout = QHBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # Sidebar
        self.sidebar = Sidebar()
        self.main_layout.addWidget(self.sidebar)

        # Divider
        self.divider = QFrame()
        self.divider.setFixedWidth(2)
        self.divider.setStyleSheet(f"""
            background-color: {colors.BORDER};
            border: none;
        """)
        self.main_layout.addWidget(self.divider)

        # Content Area
        self.content = QStackedWidget()

        self.materials_page = MaterialsPage()
        self.viewer_page = ViewerPage()
        self.writing_page = WritingPage()
        self.settings_page = SettingsPage()

        self.content.addWidget(self.materials_page)
        self.content.addWidget(self.viewer_page)
        self.content.addWidget(self.writing_page)
        self.content.addWidget(self.settings_page)

        self.sidebar.page_changed.connect(self.content.setCurrentIndex)

        self.content.setStyleSheet(f"""
            background-color: {colors.SURFACE};
        """)
        self.main_layout.addWidget(self.content, 1)
