
from PySide6.QtWidgets import QWidget, QHBoxLayout, QFrame

from ui.components.sidebar import Sidebar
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
        self.content = QWidget()
        self.content.setStyleSheet(f"""
            background-color: {colors.SURFACE};
        """)
        self.main_layout.addWidget(self.content, 1)
