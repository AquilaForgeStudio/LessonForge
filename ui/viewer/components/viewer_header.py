
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)

from util.icons import get_icon


class ViewerHeader(QWidget):
    def __init__(
        self,
        display_name: str,
        location: str,
        file_type: str,
        icon_name: str,
        icon_color: str,
        parent=None,
    ):
        super().__init__(parent)

        self.display_name = display_name
        self.location = location
        self.file_type = file_type
        self.icon_name = icon_name
        self.icon_color = icon_color

        self.setup_ui()

    def setup_ui(self):
        self.setObjectName("viewerHeader")

        self.header_layout = QHBoxLayout(self)
        self.header_layout.setContentsMargins(24, 16, 24, 16)
        self.header_layout.setSpacing(14)

        # 파일 아이콘
        self.header_icon = QLabel()
        self.header_icon.setFixedSize(36, 36)
        self.header_icon.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        icon = get_icon(
            self.icon_name,
            color=self.icon_color,
            size=28,
        )

        self.header_icon.setPixmap(icon.pixmap(28, 28))

        # 제목 및 경로
        self.header_info = QVBoxLayout()
        self.header_info.setSpacing(5)

        self.header_title = QLabel(self.display_name)
        self.header_title.setObjectName("headerTitle")

        self.header_path = QLabel(self.location)
        self.header_path.setObjectName("headerPath")

        self.header_info.addWidget(self.header_title)
        self.header_info.addWidget(self.header_path)

        # 파일 유형
        self.header_type = QLabel(
            "LESSON" if self.file_type == "lesson"
            else self.file_type.upper().replace(".", "")
        )
        self.header_type.setObjectName("headerType")

        self.header_layout.addWidget(self.header_icon)
        self.header_layout.addLayout(self.header_info, 1)
        self.header_layout.addWidget(self.header_type)

        self.setStyleSheet("""
            QWidget#viewerHeader {
                background-color: white;
                border-bottom: 1px solid #E5E7EB;
            }

            QLabel#headerTitle {
                color: #1F2937;
                font-size: 17px;
                font-weight: 700;
            }

            QLabel#headerPath {
                color: #9CA3AF;
                font-size: 11px;
            }

            QLabel#headerType {
                color: #F97316;
                background-color: #FFF0E5;
                border-radius: 6px;
                padding: 6px 10px;
                font-size: 10px;
                font-weight: 700;
            }
        """)
