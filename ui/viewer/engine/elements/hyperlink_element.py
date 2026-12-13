
from PySide6.QtCore import QSize, Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QPushButton

from ui.viewer.engine.elements.base_element import BaseElement
from util.icons import get_icon


class HyperlinkElement(BaseElement):

    def __init__(self, data: dict, parent=None, base_path=None):
        super().__init__(data, parent, base_path)

        self.url = data.get("url", "")

        # 버튼 생성
        self.button = QPushButton(self)

        # 마우스 커서
        self.button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        # 툴팁
        self.button.setToolTip(self.url)
        self.button.setToolTipDuration(5000)

        self.setAttribute(
            Qt.WidgetAttribute.WA_AlwaysShowToolTips,
            True
        )
        # 버튼 클릭 이벤트
        self.button.clicked.connect(self.open_url)

        self.render()

    def open_url(self):
        if self.url:
            QDesktopServices.openUrl(
                QUrl(self.url)
            )

    def render(self):
        self.update_geometry()

        # width 기준 정사각형 크기
        size = max(1, self.scaled(self.width))

        self.setGeometry(
            self.scaled(self.x),
            self.scaled(self.y),
            size,
            size
        )

        # 버튼 크기
        self.button.setGeometry(
            0,
            0,
            size,
            size
        )

        # 아이콘 크기
        icon_size = max(1, self.scaled(24))

        self.button.setIcon(
            get_icon(
                "external-link.svg",
                color="#ffffff",
                size=icon_size
            )
        )

        self.button.setIconSize(
            QSize(icon_size, icon_size)
        )

        # 버튼 스타일
        self.button.setStyleSheet(f"""
            QPushButton {{
                background-color: #F97316;
                border: none;
                border-radius: {size // 2}px;
            }}

            QPushButton:hover {{
                background-color: #EA580C;
            }}

            QPushButton:pressed {{
                background-color: #C2410C;
            }}
        """)

        self.show()
