
import json

from PySide6.QtCore import QEasingCurve, QPropertyAnimation, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)

from util.icons import get_icon
from util.path import internal_path


class ViewerWindow(QMainWindow):
    def __init__(self, file_path):
        super().__init__()

        # 파일 정보
        self.file_path = file_path
        self.load_file_info()

        # 파일 아이콘 정보
        self.icon_name, self.icon_color = self.get_file_icon()

        # 윈도우 설정
        self.setWindowTitle("LessonForge Viewer")
        self.setWindowIcon(
            QIcon(str(internal_path("resources/icons/app-icon.png")))
        )
        self.setMinimumSize(1000, 650)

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

        self.showMaximized()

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
        self.toc_panel = QWidget()

        self.toc_layout = QVBoxLayout(self.toc_panel)
        self.toc_layout.setContentsMargins(12, 12, 12, 12)
        self.toc_layout.setSpacing(12)

        # 목차 헤더
        self.toc_header = QHBoxLayout()

        self.toc_title = QLabel("목차")
        self.toc_title.setStyleSheet("""
            QLabel {
                color: #1F2937;
                font-size: 19px;
                font-weight: 700;
            }
        """)

        self.toc_header.addWidget(self.toc_title)

        # 목차 트리
        self.toc = QTreeWidget()

        self.toc.setIndentation(0)
        self.toc.setRootIsDecorated(False)
        self.toc.setItemsExpandable(False)
        self.toc.setHeaderHidden(True)

        self.toc.itemClicked.connect(self.on_toc_item_clicked)

        self.toc.setStyleSheet("""
            QTreeWidget {
                border: none;
                padding: 0px;
                background-color: white;
                color: #374151;
                font-size: 14px;
                outline: none;
            }

            QTreeWidget::item {
                height: 38px;
                margin: 0px;
                padding: 0px;
            }

            QTreeWidget::item:hover {
                background-color: #FFF0E5;
                border-radius: 5px;
            }

            QTreeWidget::item:selected {
                background-color: #FFE4D1;
                color: #EA580C;
                border-radius: 5px;
            }
        """)

        self.toc_layout.addLayout(self.toc_header)
        self.toc_layout.addWidget(self.toc)

        self.load_toc()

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

        self.create_header()

        # 콘텐츠 표시 영역
        self.content_view = QWidget()

        self.content_view_layout = QVBoxLayout(self.content_view)

        self.content_label = QLabel("콘텐츠가 여기에 표시됩니다.")
        self.content_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.content_view_layout.addWidget(self.content_label)

        self.content_layout.addWidget(self.header)
        self.content_layout.addWidget(self.content_view, 1)

    # ==================================================
    # TOC
    # ==================================================

    def load_toc(self):
        self.toc.clear()

        # 일반 파일
        if self.file_type != "lesson":
            self.toc.addTopLevelItem(
                QTreeWidgetItem(["목차를 표시할 수 없습니다."])
            )
            return

        pages = self.content_info.get("pages", [])

        if not isinstance(pages, list):
            return

        # 북마크가 지정된 페이지 추출
        for page in pages:
            if not isinstance(page, dict):
                continue

            metadata = page.get("metadata")

            if not isinstance(metadata, dict):
                continue

            if metadata.get("bookmark") is not True:
                continue

            title = metadata.get("title", "제목 없음")
            page_id = metadata.get("id")

            item = QTreeWidgetItem([title])

            item.setData(
                0,
                Qt.ItemDataRole.UserRole,
                page_id
            )

            self.toc.addTopLevelItem(item)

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
    # Header
    # ==================================================

    def create_header(self):
        self.header = QWidget()
        self.header.setObjectName("viewerHeader")

        self.header_layout = QHBoxLayout(self.header)
        self.header_layout.setContentsMargins(24, 16, 24, 16)
        self.header_layout.setSpacing(14)

        # 파일 아이콘
        self.header_icon = QLabel()
        self.header_icon.setFixedSize(36, 36)
        self.header_icon.setAlignment(Qt.AlignmentFlag.AlignCenter)

        icon = get_icon(
            self.icon_name,
            color=self.icon_color,
            size=28
        )

        self.header_icon.setPixmap(icon.pixmap(28, 28))

        # 제목 및 경로
        self.header_info = QVBoxLayout()
        self.header_info.setSpacing(5)

        self.header_title = QLabel(self.display_name)
        self.header_title.setObjectName("headerTitle")

        self.header_path = QLabel(self.get_location_text())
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

        self.header.setStyleSheet("""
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

    def on_toc_item_clicked(self,item,column) :
        page_id = item.data(0, Qt.ItemDataRole.UserRole)

        if not page_id :
            return

        page = self.get_page_by_id(page_id)

        if page is None:
            print(f"[VIEWER] Page not found: {page_id}")
            return

        print(f"[VIEWER] Loaded page: {page_id}")
        print(page)

    def get_page_by_id(self, page_id):
        for page in self.content_info.get("pages", []):
            metadata = page.get("metadata", {})

            if metadata.get("id") == page_id:
                return page

        return None