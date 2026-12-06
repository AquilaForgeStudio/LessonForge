
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QComboBox,
    QToolButton,
    QSizePolicy,
    QScrollArea,
    QPushButton
)

from PySide6.QtCore import Qt

from util import colors
from util.icons import get_icon


class MaterialsPage(QWidget):
    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):
        # 메인 레이아웃
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.main_layout.setContentsMargins(24, 24, 24, 24)

        # 페이지 제목
        self.title = QLabel("학습 자료")
        self.title.setStyleSheet(
            "font-size: 24pt; font-weight: bold;"
        )
        self.main_layout.addWidget(self.title)

        # 과목 및 학기 선택
        self.selector_layout = QHBoxLayout()

        self.subject_combo = QComboBox()
        self.subject_combo.addItems(
            ["과목 선택", "국어", "수학", "영어", "과학"]
        )

        self.grade_combo = QComboBox()
        self.grade_combo.addItems(
            ["학년·학기 선택", "3학년 통합", "3학년 1학기", "3학년 2학기"]
        )
        self.grade_combo.setEnabled(False)

        self.subject_combo.currentIndexChanged.connect(
            lambda index: self.grade_combo.setEnabled(index != 0)
        )

        self.selector_layout.addWidget(self.subject_combo)
        self.selector_layout.addWidget(self.grade_combo)

        self.main_layout.addLayout(self.selector_layout)

        # 전체 스타일
        self.setStyleSheet("""
            QComboBox {
                font-size: 14px;
                padding: 8px;
                border: 1px solid #E5E7EB;
                border-radius: 6px;
                background-color: white;
            }

            QComboBox::drop-down {
                border: none;
                width: 32px;
            }

            QComboBox::down-arrow {
                image: none;
            }

            QToolButton {
                background-color: #FFFFFF;
                color: #333333;
                border: 1px solid #E5E7EB;
                border-radius: 6px;
                padding: 12px 14px;
                font-size: 15px;
                font-weight: bold;
                text-align: left;
            }

            QToolButton:hover {
                background-color: #F2F5F8;
            }

            QToolButton:checked {
                background-color: #FFF1E8;
                color: #C45B13;
                border-color: #F97316;
            }
        """)

        # 스크롤 영역
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QScrollArea.Shape.NoFrame)

        # 스크롤 영역 내부 위젯
        self.scroll_content = QWidget()
        self.unit_layout = QVBoxLayout(self.scroll_content)
        self.unit_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.unit_layout.setSpacing(6)

        self.scroll_area.setWidget(self.scroll_content)
        self.main_layout.addWidget(self.scroll_area)

        # 단원 제목
        self.unit_title = QLabel("단원 및 차시")
        self.unit_title.setStyleSheet(
            "font-size: 18px; font-weight: bold;"
        )
        self.unit_layout.addWidget(self.unit_title)

        # 단원 버튼
        self.unit_button = QToolButton()
        self.unit_button.setText("1단원. 덧셈과 뺄셈")
        self.unit_button.setCheckable(True)
        self.unit_button.setToolButtonStyle(
            Qt.ToolButtonStyle.ToolButtonTextBesideIcon
        )
        self.unit_button.setArrowType(Qt.ArrowType.RightArrow)
        self.unit_button.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        self.unit_layout.addWidget(self.unit_button)

        # 차시 목록
        self.lesson_container = QWidget()
        self.lesson_layout = QVBoxLayout(self.lesson_container)
        self.lesson_layout.setContentsMargins(24, 4, 4, 4)
        self.lesson_layout.setSpacing(4)

        # 차시 버튼
        self.lesson_button = QToolButton()
        self.lesson_button.setText("1차시. 세 자리 수의 덧셈")
        self.lesson_button.setCheckable(True)
        self.lesson_button.setToolButtonStyle(
            Qt.ToolButtonStyle.ToolButtonTextBesideIcon
        )
        self.lesson_button.setArrowType(Qt.ArrowType.RightArrow)
        self.lesson_button.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        self.lesson_layout.addWidget(self.lesson_button)

        # 자료 목록 컨테이너
        self.material_container = QWidget()
        self.material_layout = QVBoxLayout(self.material_container)
        self.material_layout.setContentsMargins(24, 4, 4, 4)
        self.material_layout.setSpacing(4)

        # 임시 자료
        self.add_material(
            "book-open.svg", "LessonForge 교재", colors.PRIMARY
        )
        self.add_material(
            "file.svg", "수업자료.pptx", colors.TEXT_SECONDARY
        )
        self.add_material(
            "file-video-camera.svg", "설명영상.mp4", "#2563EB"
        )
        self.add_material(
            "file.svg", "활동지.pdf", "#DC2626"
        )

        self.material_container.setVisible(False)
        self.lesson_layout.addWidget(self.material_container)

        self.lesson_container.setVisible(False)
        self.unit_layout.addWidget(self.lesson_container)

        # 버튼 연결
        self.unit_button.toggled.connect(self.toggle_unit)
        self.lesson_button.toggled.connect(self.toggle_lesson)

    # 자료 항목 생성
    def add_material(self, icon_name, filename, icon_color):
        row = QHBoxLayout()
        row.setContentsMargins(8, 4, 8, 4)
        row.setSpacing(10)

        # 아이콘
        icon_label = QLabel()
        icon_label.setPixmap(
            get_icon(icon_name, icon_color).pixmap(20, 20)
        )

        # 파일 이름
        file_label = QLabel(filename)

        # 열기 버튼
        open_button = QPushButton("열기")
        open_button.setCursor(Qt.CursorShape.PointingHandCursor)

        # 배치
        row.addWidget(icon_label)
        row.addWidget(file_label)
        row.addStretch()
        row.addWidget(open_button)

        # 자료 컨테이너
        container = QWidget()
        container.setLayout(row)

        self.material_layout.addWidget(container)

    # 단원 펼치기 / 접기
    def toggle_unit(self, expanded):
        self.lesson_container.setVisible(expanded)

        self.unit_button.setArrowType(
            Qt.ArrowType.DownArrow if expanded
            else Qt.ArrowType.RightArrow
        )

    # 차시 펼치기 / 접기
    def toggle_lesson(self, expanded):
        self.material_container.setVisible(expanded)

        self.lesson_button.setArrowType(
            Qt.ArrowType.DownArrow if expanded
            else Qt.ArrowType.RightArrow
        )
