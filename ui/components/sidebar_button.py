
from pathlib import Path

from PySide6.QtCore import QByteArray, QSize, Qt
from PySide6.QtGui import QIcon, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QPushButton

from util import colors
from util.icons import convert_svg_color, create_icon, load_svg


class SidebarButton(QPushButton):
    def __init__(self, text: str, icon_path: str | Path, parent=None):
        """
        Sidebar Button | Sidebar에 사용되는 버튼을 생성합니다
        :param text: 버튼에 표시될 텍스트
        :param icon_path: 버튼에 표시될 아이콘의 경로
        """
        super().__init__(parent)

        self.setText(text)
        self.icon_path = Path(icon_path)

        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(44)
        self.setIconSize(QSize(20, 20))

        self.svg_data = load_svg(self.icon_path)

        self.normal_icon = create_icon(
            convert_svg_color(self.svg_data, colors.TEXT_SECONDARY)
        )

        self.active_icon = create_icon(
            convert_svg_color(self.svg_data, colors.PRIMARY)
        )

        self.set_active(False)

    def set_active(self, is_active: bool):
        if is_active:
            self.setIcon(self.active_icon)
            self.setStyleSheet(f"""
                QPushButton {{
                    background-color: {colors.SIDEBAR_ACTIVE};
                    color: {colors.TEXT_ACTIVE};
                    border: none;
                    border-bottom: 1px solid {colors.BORDER};
                    text-align: left;
                    padding-left: 12px;
                }}
                QPushButton:hover {{
                    background-color: {colors.SIDEBAR_ACTIVE_HOVER};
                }}
            """)
        else:
            self.setIcon(self.normal_icon)
            self.setStyleSheet(f"""
                QPushButton {{
                    background-color: {colors.BACKGROUND};
                    color: {colors.TEXT_PRIMARY};
                    border: none;
                    border-bottom: 1px solid {colors.BORDER};
                    text-align: left;
                    padding-left: 12px;
                }}
                QPushButton:hover {{
                    background-color: {colors.BUTTON_NORMAL_HOVER};
                }}
            """)