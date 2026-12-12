
import json

from PySide6.QtCore import QEasingCurve, QPropertyAnimation, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QTreeWidget,
    QVBoxLayout,
    QWidget,
)

from util.path import internal_path


class ViewerWindow(QMainWindow):
    def __init__(self, file_path):
        super().__init__()

        self.file_path = file_path

        print(f"[VIEWER] 파일 경로: {self.file_path}")
        print(f"[VIEWER] 파일 이름: {self.file_path.name}")
        print(f"[VIEWER] 확장자: {self.file_path.suffix.lower()}")
        
        self.load_file_info()

        self.setWindowTitle("LessonForge Viewer")
        self.setWindowIcon(
            QIcon(str(internal_path("resources/icons/app-icon.png")))
        )
        self.setMinimumSize(1000, 650)

        self.setup_ui()

        self.toc_animation = QPropertyAnimation(
            self.toc_panel,
            b"maximumWidth"
        )

        self.toc_animation.setDuration(250)
        self.toc_animation.setEasingCurve(QEasingCurve.Type.InOutCubic)
        self.showMaximized()

    def setup_ui(self):
        self.create_toc_panel()
        self.create_toc_control()
        self.create_content_area()
        self.create_splitter()

    def create_toc_panel(self):
        self.toc_panel = QWidget()
        self.toc_layout = QVBoxLayout(self.toc_panel)

        self.toc_header = QHBoxLayout()

        self.toc_title = QLabel("목차")

        self.toc_header.addWidget(self.toc_title)

        self.toc = QTreeWidget()
        self.toc.setHeaderHidden(True)

        self.toc_layout.addLayout(self.toc_header)
        self.toc_layout.addWidget(self.toc)

    def create_content_area(self):
        self.content_area = QWidget()
        self.content_layout = QVBoxLayout(self.content_area)

        self.create_header()

        self.content_view = QWidget()
        self.content_view_layout = QVBoxLayout(self.content_view)

        self.content_label = QLabel("콘텐츠가 여기에 표시됩니다.")
        self.content_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.content_view_layout.addWidget(self.content_label)

        self.content_layout.addWidget(self.header)
        self.content_layout.addWidget(self.content_view, 1)

    def create_splitter(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.main_layout = QHBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        self.main_layout.addWidget(self.toc_control)
        self.main_layout.addWidget(self.toc_panel)
        self.main_layout.addWidget(self.content_area,1 )
        self.toc_control.setFixedWidth(40)
        self.toc_panel.setMinimumWidth(0)
        self.toc_panel.setMaximumWidth(260)


    def create_toc_control(self) :
        self.toc_control = QWidget()

        self.toc_control_layout = QVBoxLayout(self.toc_control)

        self.toc_toggle_button = QPushButton("◀")
        self.toc_toggle_button.clicked.connect(self.toggle_toc)

        self.toc_control_layout.addWidget(self.toc_toggle_button)
        self.toc_control_layout.addStretch()

    def toggle_toc(self):
        if self.toc_animation.state() == QPropertyAnimation.State.Running :
            return
        
        current_width = self.toc_panel.maximumWidth()

        if current_width > 0:
            self.toc_animation.setStartValue(current_width)
            self.toc_animation.setEndValue(0)

            self.toc_toggle_button.setText("▶")

        else:
            self.toc_animation.setStartValue(0)
            self.toc_animation.setEndValue(260)

            self.toc_toggle_button.setText("◀")

        self.toc_animation.start()

    def load_content_info(self):
        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data

    def load_file_info(self):
        if self.file_path.name == "content.json":
            self.content_info = self.load_content_info()

            self.display_name = self.content_info.get(
                "display_name",
                self.file_path.name
            )

            self.file_type = "lesson"

        else:
            self.display_name = self.file_path.name
            self.file_type = self.file_path.suffix.lower()

    def create_header(self):
        self.header = QWidget()
        self.header_layout = QHBoxLayout(self.header)

        self.header_title = QLabel(self.display_name)
        self.header_type = QLabel(self.file_type.upper())

        self.header_layout.addWidget(self.header_title)
        self.header_layout.addStretch()
        self.header_layout.addWidget(self.header_type)