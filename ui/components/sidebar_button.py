
from pathlib import Path

from PySide6.QtCore import QByteArray, QSize, Qt
from PySide6.QtGui import QIcon, QPixmap, QPainter
from PySide6.QtWidgets import QPushButton
from PySide6.QtSvg import QSvgRenderer

from util import colors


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

        self.svg_data = self.load_svg()

        self.normal_icon = self.create_icon(
            self.convert_svg_color(self.svg_data, colors.TEXT_SECONDARY)
        )

        self.active_icon = self.create_icon(
            self.convert_svg_color(self.svg_data, colors.PRIMARY)
        )

        self.set_active(False)

    def load_svg(self):
        return self.icon_path.read_text(encoding="utf-8")

    def convert_svg_color(self, svg_data: str, color: str):
        """
        SVG의 색상을 변경합니다
        """
        return svg_data.replace("currentColor", color)

    def create_icon(self, svg_data: str):
        """
        SVG 데이터를 QIcon으로 변환합니다
        """
        svg_bytes = QByteArray(svg_data.encode("utf-8"))
        renderer = QSvgRenderer(svg_bytes)

        if not renderer.isValid():
            raise ValueError(f"유효하지 않은 SVG: {self.icon_path}")

        pixmap = QPixmap(20, 20)
        pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pixmap)
        renderer.render(painter)
        painter.end()

        return QIcon(pixmap)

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