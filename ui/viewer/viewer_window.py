
import json

from PySide6.QtCore import QEasingCurve, QPropertyAnimation
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QHBoxLayout,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from core.errors.handler import ErrorHandler
from ui.viewer.canvas_widget import CanvasWidget
from ui.viewer.components.page_navigation import PageNavigation
from ui.viewer.components.toc_panel import TOCPanel
from ui.viewer.components.viewer_header import ViewerHeader
from ui.viewer.engine.element_renderer import ElementRenderer
from util.path import internal_path


class ViewerWindow(QMainWindow):
    def __init__(self, file_path):
        super().__init__()

        self.initialized = False
        self.file_path = file_path

        # 파일 정보 로드
        try:
            self.load_file_info()

        except Exception as error:
            ErrorHandler.handle(
                error,
                source="Viewer / File Loading"
            )
            return

        # 파일 아이콘 정보
        self.icon_name, self.icon_color = self.get_file_icon()

        # 현재 페이지 인덱스
        self.current_page_index = -1

        # 윈도우 설정
        self.setWindowTitle("LessonForge Viewer")
        self.setWindowIcon(
            QIcon(str(internal_path("resources/icons/app-icon.png")))
        )
        self.setMinimumSize(1000, 650)

        try:
            # UI 구성
            self.setup_ui()

            # 목차 애니메이션
            self.toc_animation = QPropertyAnimation(
                self.toc_panel,
                b"maximumWidth"
            )
            self.toc_animation.setDuration(250)
            self.toc_animation.setEasingCurve(
                QEasingCurve.Type.InOutCubic
            )

            # 첫 페이지 자동 로드
            if self.file_type == "lesson":
                if not self.load_page(0):
                    return

        except Exception as error:
            ErrorHandler.handle(
                error,
                source="Viewer / Initialization"
            )
            return

        # 초기화 성공
        self.initialized = True

    # ==================================================
    # UI Setup
    # ==================================================

    def setup_ui(self):
        self.create_toc_panel()
        self.create_toc_control()
        self.create_content_area()
        self.create_splitter()

    def create_splitter(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.main_layout = QHBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        self.main_layout.addWidget(self.toc_control)
        self.main_layout.addWidget(self.toc_panel)
        self.main_layout.addWidget(self.content_area, 1)

        self.toc_control.setFixedWidth(40)

        self.toc_panel.setMinimumWidth(0)
        self.toc_panel.setMaximumWidth(260)

    def create_toc_panel(self):
        pages = self.content_info.get("pages", [])

        self.toc_panel = TOCPanel(
            pages=pages,
            is_lesson=self.file_type == "lesson",
        )

        self.toc_panel.page_selected.connect(
            self.on_toc_page_selected
        )

    def create_toc_control(self):
        self.toc_control = QWidget()

        self.toc_control_layout = QVBoxLayout(self.toc_control)
        self.toc_control_layout.setContentsMargins(0, 0, 0, 0)

        self.toc_toggle_button = QPushButton("◀")
        self.toc_toggle_button.clicked.connect(self.toggle_toc)

        self.toc_control_layout.addWidget(self.toc_toggle_button)
        self.toc_control_layout.addStretch()

    def create_content_area(self):
        self.content_area = QWidget()

        self.content_layout = QVBoxLayout(self.content_area)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.content_layout.setSpacing(0)

        # 헤더
        self.header = ViewerHeader(
            display_name=self.display_name,
            location=self.get_location_text(),
            file_type=self.file_type,
            icon_name=self.icon_name,
            icon_color=self.icon_color,
        )

        # 콘텐츠 영역
        self.content_view = QWidget()

        self.content_view_layout = QVBoxLayout(self.content_view)
        self.content_view_layout.setContentsMargins(0, 0, 0, 0)

        self.canvas_widget = CanvasWidget()
        self.content_view_layout.addWidget(self.canvas_widget)

        self.element_renderer = ElementRenderer(
            self.canvas_widget.canvas,
            base_path=self.file_path.parent
        )

        # 페이지 내비게이션
        self.page_navigation = PageNavigation()

        self.page_navigation.previous_requested.connect(
            self.previous_page
        )

        self.page_navigation.next_requested.connect(
            self.next_page
        )

        # 레이아웃 구성
        self.content_layout.addWidget(self.header)
        self.content_layout.addWidget(self.content_view, 1)
        self.content_layout.addWidget(self.page_navigation)

    # ==================================================
    # TOC
    # ==================================================

    def toggle_toc(self):
        if self.toc_animation.state() == QPropertyAnimation.State.Running:
            return

        current_width = self.toc_panel.maximumWidth()

        if current_width > 0:
            start_width = current_width
            end_width = 0
            button_text = "▶"
        else:
            start_width = 0
            end_width = 260
            button_text = "◀"

        self.toc_animation.setStartValue(start_width)
        self.toc_animation.setEndValue(end_width)

        self.toc_toggle_button.setText(button_text)

        self.toc_animation.start()

    # ==================================================
    # File Information
    # ==================================================

    def load_file_info(self):
        if self.file_path.name.lower() == "content.json":
            self.content_info = self.load_content_info()

            self.display_name = self.content_info.get(
                "display_name",
                self.file_path.name
            )

            if (
                not isinstance(self.display_name, str)
                or not self.display_name.strip()
            ):
                self.display_name = self.file_path.name

            self.file_type = "lesson"

        else:
            self.content_info = {}
            self.display_name = self.file_path.name
            self.file_type = self.file_path.suffix.lower()

    def load_content_info(self):
        with open(self.file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def get_location_text(self):
        if self.file_type == "lesson":
            return " - ".join(self.file_path.parent.parts[-4:])

        return str(self.file_path.parent)

    # ==================================================
    # File Icon
    # ==================================================

    def get_file_icon(self):
        if self.file_type == "lesson":
            return "book-open.svg", "#7C3AED"

        extension = self.file_type

        if extension in (".png", ".jpg", ".jpeg"):
            return "image.svg", "#16A34A"

        elif extension == ".pdf":
            return "file-text.svg", "#DC2626"

        elif extension in (".ppt", ".pptx"):
            return "presentation.svg", "#EA580C"

        elif extension in (".mp4", ".avi", ".mov"):
            return "file-video-camera.svg", "#2563EB"

        elif extension == ".json":
            return "file-json.svg", "#64748B"

        return "file.svg", "#666666"

    # ==================================================
    # Page Navigation
    # ==================================================

    def load_page(self, page_index: int):
        pages = self.content_info.get("pages", [])

        if not isinstance(pages, list) or not pages:
            return False

        if not 0 <= page_index < len(pages):
            return False

        page = pages[page_index]

        if not isinstance(page, dict):
            return False

        metadata = page.get("metadata", {})

        if not isinstance(metadata, dict):
            metadata = {}

        page_id = metadata.get("id")

        elements = page.get("elements", [])

        if not isinstance(elements, list):
            elements = []

        try:
            self.element_renderer.render(elements)

        except Exception as error:
            ErrorHandler.handle(
                error,
                source=f"Viewer / Page {page_index + 1}"
            )
            return False

        self.current_page_index = page_index

        self.page_navigation.set_page_info(
            page_index + 1,
            len(pages)
        )

        self.toc_panel.set_active_page(page_id)

        return True

    def previous_page(self):
        self.load_page(self.current_page_index - 1)

    def next_page(self):
        self.load_page(self.current_page_index + 1)

    # ==================================================
    # TOC Navigation
    # ==================================================

    def on_toc_page_selected(self, page_id):
        pages = self.content_info.get("pages", [])

        if not isinstance(pages, list):
            return

        for index, page in enumerate(pages):
            if not isinstance(page, dict):
                continue

            metadata = page.get("metadata", {})

            if not isinstance(metadata, dict):
                continue

            if metadata.get("id") == page_id:
                self.load_page(index)
                return
