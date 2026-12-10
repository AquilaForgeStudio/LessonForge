from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QLabel, QWidget

from util import colors


class SidebarSection(QWidget) :
    def __init__(self, title: str, parent=None):
        """
        Sidebar Section | Sidebar에서 영역을 나눌때 사용됩니다
        :param title: 영역의 제목
        """
        super().__init__(parent)

        layout=QHBoxLayout(self)
        layout.setContentsMargins(12,12,12,4)

        label = QLabel(title)
        label.setStyleSheet(f"""
            color: {colors.TEXT_SECONDARY};
            font-size: 11px;
            font-weight: 600;
        """)

        layout.addWidget(label)
        layout.addStretch()