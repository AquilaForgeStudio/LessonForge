
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QScrollArea,
    QLabel,
    QPushButton,
    QFrame
)
from PySide6.QtCore import Qt, Signal

from PySide6.QtSvgWidgets import QSvgWidget

from ui.components.sidebar_button import SidebarButton
from ui.components.sidebar_section import SidebarSection
from util.path import internal_path
from util import colors


class Sidebar(QWidget):
    page_changed = Signal(int)
    
    def __init__(self, parent=None):
        super().__init__(parent)

        # Sidebar 기본 설정
        self.setFixedWidth(220)
        self.setObjectName("sidebar")

        # 생성된 버튼들을 저장하는 목록
        self.buttons = []

        self.setStyleSheet(f"""
            QWidget#sidebar {{
                background-color: {colors.BACKGROUND};
                border-right: 2px solid {colors.BORDER};
            }}
        """)

        # Main Layout
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # Header
        self.create_header()

        # Menu Area
        self.create_menu_area()

        # Footer
        self.create_footer()

    # -------------------------
    # Header
    # -------------------------

    def create_header(self):
        self.header = QSvgWidget(
            str(internal_path("branding/logo-master.svg"))
        )

        self.header.setFixedSize(64, 64)

        self.main_layout.addWidget(
            self.header,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

    # -------------------------
    # Menu Area
    # -------------------------

    def create_menu_area(self):
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QScrollArea.Shape.NoFrame)

        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        # 메뉴를 담을 컨테이너
        self.menu_container = QWidget()

        self.menu_layout = QVBoxLayout(self.menu_container)
        self.menu_layout.setContentsMargins(0, 4, 0, 4)
        self.menu_layout.setSpacing(0)

        self.scroll_area.setWidget(self.menu_container)
        self.main_layout.addWidget(self.scroll_area, 1)

        # 메뉴 구성
        self.create_menu()

    def create_menu(self):
        # 학습 기능
        self.add_section("학습 기능")

        materials = self.add_button("학습 자료", "folder-open")
        viewer = self.add_button("통합 뷰어", "book-open")
        writing = self.add_button("글쓰기", "pen-line")

        # 관리
        self.add_section("관리")

        settings = self.add_button("설정", "settings")

        # 페이지 전환 연결
        materials.clicked.connect(lambda: self.page_changed.emit(0))
        viewer.clicked.connect(lambda: self.page_changed.emit(1))
        writing.clicked.connect(lambda: self.page_changed.emit(2))
        settings.clicked.connect(lambda: self.page_changed.emit(3))

        # 기본 선택 버튼
        self.select_button(materials)

        # 남은 공간 확보
        self.menu_layout.addStretch()

    # -------------------------
    # Menu Components
    # -------------------------

    def add_section(self, title: str):
        section = SidebarSection(title)
        self.menu_layout.addWidget(section)

    def add_button(self, text: str, icon: str):
        icon_path = internal_path(
            f"resources/icons/{icon}.svg"
        )

        button = SidebarButton(text, icon_path)

        self.buttons.append(button)
        self.menu_layout.addWidget(button)

        button.clicked.connect(
            lambda checked=False, b=button: self.select_button(b)
        )

        return button

    # -------------------------
    # Button Selection
    # -------------------------

    def select_button(self, selected_button):
        for button in self.buttons:
            button.set_active(button == selected_button)

        self.selected_button = selected_button

    # -------------------------
    # Footer
    # -------------------------

    def create_footer(self):
        self.footer = QPushButton("⚙  계정 설정")
        self.footer.setFixedHeight(56)

        self.footer.setStyleSheet(f"""
            QPushButton {{
                background-color: {colors.BACKGROUND};
                color: {colors.TEXT_PRIMARY};
                border-top: 1px solid {colors.BORDER};
                text-align: left;
                padding-left: 16px;
            }}

            QPushButton:hover {{
                background-color: {colors.BUTTON_NORMAL_HOVER};
            }}
        """)

        self.main_layout.addWidget(self.footer)
