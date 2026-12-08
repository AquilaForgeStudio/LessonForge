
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

from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve

from util import colors
from util.icons import get_icon
from content.material_loader import *


class MaterialsPage(QWidget):
    def __init__(self):
        super().__init__()

        self.unit_containers = {}
        self.lesson_containers = {}

        self.setup_ui()

    # =================================
    # UI 구성
    # =================================

    def setup_ui(self):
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
        self.subject_combo.addItem("과목 선택")
        self.subject_combo.addItems(get_subjects())

        self.grade_combo = QComboBox()
        self.grade_combo.addItem("학년·학기 선택")
        self.grade_combo.setEnabled(False)

        self.subject_combo.currentIndexChanged.connect(
            self.on_subject_changed
        )

        self.grade_combo.currentIndexChanged.connect(
            self.on_grade_changed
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
        self.scroll_area.setFrameShape(
            QScrollArea.Shape.NoFrame
        )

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

    # =================================
    # 과목 및 학기 선택
    # =================================

    def on_subject_changed(self, index):
        self.clear_units()

        self.grade_combo.blockSignals(True)

        self.grade_combo.clear()
        self.grade_combo.addItem("학년·학기 선택")

        if index == 0:
            self.grade_combo.setEnabled(False)
            self.grade_combo.blockSignals(False)
            return

        subject = self.subject_combo.currentText()
        grades = get_grades(subject)

        self.grade_combo.addItems(grades)
        self.grade_combo.setEnabled(bool(grades))

        self.grade_combo.blockSignals(False)

    def on_grade_changed(self, index):
        if index <= 0:
            self.clear_units()
            return

        subject = self.subject_combo.currentText()
        grade = self.grade_combo.currentText()

        units = get_units(subject, grade)

        self.load_units(units)

    # =================================
    # 단원 목록 초기화
    # =================================

    def clear_units(self):
        while self.unit_layout.count() > 1:
            item = self.unit_layout.takeAt(1)

            widget = item.widget()

            if widget:
                widget.deleteLater()

        self.unit_containers.clear()
        self.lesson_containers.clear()

    # =================================
    # 단원 버튼 생성
    # =================================

    def load_units(self, units):
        self.clear_units()

        for unit in units:
            # 단원 버튼
            button = QToolButton()
            button.setText(unit)
            button.setCheckable(True)
            button.setToolButtonStyle(
                Qt.ToolButtonStyle.ToolButtonTextBesideIcon
            )
            button.setArrowType(Qt.ArrowType.RightArrow)

            button.setSizePolicy(
                QSizePolicy.Policy.Expanding,
                QSizePolicy.Policy.Fixed
            )

            # 차시 컨테이너
            lesson_container = QWidget()
            lesson_layout = QVBoxLayout(lesson_container)

            lesson_layout.setContentsMargins(20, 4, 0, 8)
            lesson_layout.setSpacing(4)

            lesson_container.hide()

            # 단원별 컨테이너 저장
            self.unit_containers[unit] = lesson_container

            # 차시 버튼 생성
            self.load_lessons(unit, lesson_layout)

            # 클릭 이벤트
            button.clicked.connect(
                lambda checked=False, u=unit:
                self.toggle_unit(u)
            )

            self.unit_layout.addWidget(button)
            self.unit_layout.addWidget(lesson_container)

    # =================================
    # 단원 펼치기 / 접기
    # =================================

    def toggle_unit(self, unit):
        container = self.unit_containers.get(unit)

        if container is None:
            return

        is_visible = container.isVisible()

        self.animation_container(container, not is_visible)

        for button in self.scroll_content.findChildren(QToolButton):
            if button.text() == unit:
                button.setArrowType(
                    Qt.ArrowType.DownArrow
                    if not is_visible
                    else Qt.ArrowType.RightArrow
                )
                break

    # =================================
    # 차시 버튼 생성
    # =================================

    def load_lessons(self, unit, lesson_layout):
        subject = self.subject_combo.currentText()
        grade = self.grade_combo.currentText()

        lessons = get_lessons(subject, grade, unit)

        for lesson in lessons:
            button = QToolButton()
            button.setText(lesson)
            button.setCheckable(True)

            button.setToolButtonStyle(
                Qt.ToolButtonStyle.ToolButtonTextBesideIcon
            )
            button.setArrowType(Qt.ArrowType.RightArrow)

            button.setSizePolicy(
                QSizePolicy.Policy.Expanding,
                QSizePolicy.Policy.Fixed
            )

            # 자료 컨테이너
            material_container = QWidget()
            material_layout = QVBoxLayout(material_container)

            material_layout.setContentsMargins(20, 4, 0, 8)
            material_layout.setSpacing(4)

            material_container.hide()

            # 차시별 자료 컨테이너 저장
            self.lesson_containers[lesson] = material_container

            # 자료 파일 생성
            self.load_materials(
                unit,
                lesson,
                material_layout
            )

            # 클릭 이벤트
            button.clicked.connect(
                lambda checked=False, l=lesson:
                self.toggle_lesson(l)
            )

            lesson_layout.addWidget(button)
            lesson_layout.addWidget(material_container)

    # =================================
    # 차시 펼치기 / 접기
    # =================================

    def toggle_lesson(self, lesson):
        container = self.lesson_containers.get(lesson)

        if container is None:
            return

        is_visible = container.isVisible()

        self.animation_container(container, not is_visible)

        # 차시 버튼 화살표 변경
        for button in container.parentWidget().findChildren(
            QToolButton,
            options=Qt.FindChildOption.FindDirectChildrenOnly
        ):
            if button.text() == lesson:
                button.setArrowType(
                    Qt.ArrowType.DownArrow
                    if not is_visible
                    else Qt.ArrowType.RightArrow
                )
                break

    # =================================
    # 자료 파일 목록 생성
    # =================================

    def load_materials(self, unit, lesson, material_layout):
        subject = self.subject_combo.currentText()
        grade = self.grade_combo.currentText()

        materials = get_materials(
            subject,
            grade,
            unit,
            lesson
        )

        for filename in materials:
            extension = filename.rsplit(".", 1)[-1].lower()

            if filename == "content.json" :
                icon_name = "book-open.svg"
                icon_color = "#7C3AED"

            elif extension in ("png", "jpg", "jpeg"):
                icon_name = "image.svg"
                icon_color = "#16A34A"

            elif extension == "pdf":
                icon_name = "file-text.svg"
                icon_color = "#DC2626"

            elif extension in ("ppt", "pptx"):
                icon_name = "presentation.svg"
                icon_color = "#EA580C"

            elif extension in ("mp4", "avi", "mov"):
                icon_name = "file-video-camera.svg"
                icon_color = "#2563EB"

            elif extension == "json":
                icon_name = "file-json"
                icon_color = "#64748B"

            else:
                icon_name = "file.svg"
                icon_color = "#666666"

            self.add_material(
                material_layout,
                icon_name,
                filename,
                icon_color
            )

    # =================================
    # 자료 항목 생성
    # =================================

    def add_material(
        self,
        material_layout,
        icon_name,
        filename,
        icon_color
    ):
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
        open_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        # 배치
        row.addWidget(icon_label)
        row.addWidget(file_label)
        row.addStretch()
        row.addWidget(open_button)

        container = QWidget()
        container.setLayout(row)

        material_layout.addWidget(container)

    def animation_container(self, container, expand):
        animation = QPropertyAnimation(
            container,
            b"maximumHeight"
        )

        animation.setDuration(250)
        animation.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        if expand:
            container.setVisible(True)
            container.setMaximumHeight(0)

            animation.setStartValue(0)
            animation.setEndValue(
                container.sizeHint().height()
            )

            def finish_expand():
                container.setMaximumHeight(16777215)
                container.updateGeometry()

            animation.finished.connect(finish_expand)

        else:
            animation.setStartValue(container.height())
            animation.setEndValue(0)

            def finish_collapse():
                container.hide()
                container.setMaximumHeight(16777215)
                container.updateGeometry()

            animation.finished.connect(finish_collapse)

        container.animation = animation
        animation.start()