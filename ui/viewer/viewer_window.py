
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
    def __init__(self):
        super().__init__()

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

        self.content_label = QLabel("콘텐츠가 여기에 표시됩니다.")
        self.content_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.content_layout.addWidget(self.content_label)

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