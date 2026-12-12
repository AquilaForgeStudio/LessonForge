
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QPushButton,
    QWidget,
)


class PageNavigation(QWidget):
    previous_requested = Signal()
    next_requested = Signal()
    write_requested = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setup_ui()

    def setup_ui(self):
        self.setFixedHeight(60)

        self.setStyleSheet("""
            PageNavigation {
                background-color: white;
                border-top: 1px solid #E5E7EB;
            }
        """)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 0, 20, 0)
        layout.setSpacing(10)

        # 이전 페이지
        self.previous_button = QPushButton("‹")
        self.previous_button.setFixedSize(36, 36)
        self.previous_button.clicked.connect(
            self.previous_requested.emit
        )

        # 페이지 표시
        self.page_indicator = QLabel("0 / 0")
        self.page_indicator.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )
        self.page_indicator.setStyleSheet("""
            QLabel {
                border: none;
                color: #374151;
                font-size: 14px;
                font-weight: bold;
            }
        """)

        # 다음 페이지
        self.next_button = QPushButton("›")
        self.next_button.setFixedSize(36, 36)
        self.next_button.clicked.connect(
            self.next_requested.emit
        )

        # 판서 버튼
        self.write_button = QPushButton("판서")
        self.write_button.setFixedSize(80, 36)
        self.write_button.clicked.connect(
            self.write_requested.emit
        )

        layout.addStretch()
        layout.addWidget(self.previous_button)
        layout.addWidget(self.page_indicator)
        layout.addWidget(self.next_button)
        layout.addSpacing(25)
        layout.addWidget(self.write_button)

        self.set_page_info(0, 0)

    def set_page_info(self, current_page, total_pages):
        self.page_indicator.setText(
            f"{current_page} / {total_pages}"
        )

        self.previous_button.setEnabled(
            current_page > 1
        )

        self.next_button.setEnabled(
            current_page < total_pages
        )
