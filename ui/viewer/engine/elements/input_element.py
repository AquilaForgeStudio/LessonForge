
import re

from PySide6.QtCore import (
    QPoint,
    QRect,
    QSize,
    Qt,
    Signal,
)
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QLayout,
    QVBoxLayout,
    QWidget,
)

from ui.viewer.engine.elements.base_element import BaseElement


class AnswerBox(QFrame):
    """공통 클릭형 정답 상자."""

    clicked = Signal()

    def __init__(
        self,
        parent=None,
        font_size=22,
        padding=8,
        word_wrap=True,
    ):
        super().__init__(parent)

        self.setObjectName("answerBox")
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setLineWidth(0)
        self.setMidLineWidth(0)

        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMouseTracking(True)
        self.setAttribute(
            Qt.WidgetAttribute.WA_StyledBackground,
            True,
        )

        self.label = QLabel(self)
        self.label.setWordWrap(word_wrap)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setAutoFillBackground(False)
        self.label.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground,
            True,
        )
        self.label.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents,
            True,
        )

        font = QFont()
        font.setPixelSize(font_size)
        font.setWeight(QFont.Weight.DemiBold)
        self.label.setFont(font)

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(
            padding,
            padding,
            padding,
            padding,
        )
        self.layout.setSpacing(0)
        self.layout.addWidget(self.label)

        self.label.setStyleSheet("""
            QLabel {
                color: #9A3412;
                background: transparent;
                border: none;
                padding: 0px;
            }
        """)

        self.setStyleSheet("""
            QFrame#answerBox {
                color: #9A3412;
                background-color: #FFF7ED;
                border: 2px solid #F97316;
                border-radius: 10px;
                padding: 0px;
            }

            QFrame#answerBox:hover {
                background-color: #FFEDD5;
            }
        """)

        self.set_text("?")

    def set_text(self, text):
        self.label.setText(str(text))

    def set_alignment(self, alignment):
        self.label.setAlignment(alignment)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit()

        super().mousePressEvent(event)


class FlowLayout(QLayout):
    """자동 줄바꿈 레이아웃."""

    def __init__(self, parent=None, spacing=8):
        super().__init__(parent)

        self._items = []

        self.setContentsMargins(0, 0, 0, 0)
        self.setSpacing(spacing)

    def addItem(self, item):
        self._items.append(item)

    def count(self):
        return len(self._items)

    def itemAt(self, index):
        if 0 <= index < len(self._items):
            return self._items[index]

        return None

    def takeAt(self, index):
        if 0 <= index < len(self._items):
            return self._items.pop(index)

        return None

    def expandingDirections(self):
        return Qt.Orientation(0)

    def hasHeightForWidth(self):
        return True

    def heightForWidth(self, width):
        return self._do_layout(
            QRect(0, 0, width, 0),
            True,
        )

    def setGeometry(self, rect):
        super().setGeometry(rect)
        self._do_layout(rect, False)

    def sizeHint(self):
        return self.minimumSize()

    def minimumSize(self):
        size = QSize()

        for item in self._items:
            size = size.expandedTo(item.minimumSize())

        margins = self.contentsMargins()

        size += QSize(
            margins.left() + margins.right(),
            margins.top() + margins.bottom(),
        )

        return size

    def _do_layout(self, rect, test_only):
        margins = self.contentsMargins()

        area = rect.adjusted(
            margins.left(),
            margins.top(),
            -margins.right(),
            -margins.bottom(),
        )

        x = area.x()
        y = area.y()
        line_height = 0

        for item in self._items:
            size = item.sizeHint()

            next_x = x + size.width() + self.spacing()

            if (
                next_x - self.spacing() > area.right() + 1
                and line_height > 0
            ):
                x = area.x()
                y += line_height + self.spacing()

                next_x = x + size.width() + self.spacing()
                line_height = 0

            if not test_only:
                item.setGeometry(
                    QRect(QPoint(x, y), size)
                )

            x = next_x
            line_height = max(
                line_height,
                size.height(),
            )

        return (
            y + line_height - rect.y()
            + margins.bottom()
        )


class InputElement(BaseElement):

    def __init__(
        self,
        data: dict,
        parent=None,
        base_path=None,
        **kwargs,
    ):
        super().__init__(data, parent, base_path)

        self.input_type = data.get(
            "input_type",
            "blank",
        )

        if self.input_type not in (
            "blank",
            "short_answer",
            "essay",
        ):
            raise ValueError(
                f"Unsupported input type: {self.input_type}"
            )

        self.revealed_answers = set()
        self.answer_revealed = False

        self.blank_container = None
        self.blank_layout = None
        self.blank_boxes = []

        self.question_label = None
        self.answer_box = None

        if self.input_type == "blank":
            self.create_blank()
        else:
            self.create_question_answer()

        self.render()

    # -------------------------
    # Common
    # -------------------------

    def create_answer_box(
        self,
        font_size=22,
        padding=8,
        word_wrap=True,
    ):
        return AnswerBox(
            self,
            font_size=self.scaled(font_size),
            padding=self.scaled(padding),
            word_wrap=word_wrap,
        )

    # -------------------------
    # Blank
    # -------------------------

    def create_blank(self):
        # 전체 영역은 QWidget만 사용하여 프레임 테두리를 제거한다.
        self.blank_container = QWidget(self)
        self.blank_container.setAutoFillBackground(False)
        self.blank_container.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground,
            True,
        )
        self.blank_container.setStyleSheet(
            "background: transparent; border: none;"
        )

        self.blank_layout = FlowLayout(
            self.blank_container,
            spacing=self.scaled(8),
        )

        text = str(self.data.get("text", ""))
        answers = self.data.get("answers", [])

        parts = re.split(r"(\{\d+\})", text)

        for part in parts:
            if not part:
                continue

            match = re.fullmatch(r"\{(\d+)\}", part)

            if match:
                index = int(match.group(1))

                if index >= len(answers):
                    raise ValueError(
                        f"Blank answer {index} is missing."
                    )

                box = self.create_answer_box(
                    font_size=22,
                    padding=4,
                    word_wrap=False,
                )

                box.clicked.connect(
                    lambda i=index: self.toggle_blank(i)
                )

                self.blank_boxes.append(
                    (index, box)
                )

                self.blank_layout.addWidget(box)

            else:
                label = QLabel(
                    part,
                    self.blank_container,
                )

                label.setAutoFillBackground(False)
                label.setAttribute(
                    Qt.WidgetAttribute.WA_TranslucentBackground,
                    True,
                )

                font = QFont()
                font.setPixelSize(self.scaled(24))
                label.setFont(font)

                label.setStyleSheet("""
                    QLabel {
                        color: #1F2937;
                        background: transparent;
                        border: none;
                        padding: 0px;
                    }
                """)

                self.blank_layout.addWidget(label)

        self.update_blank()

    def toggle_blank(self, index):
        if index in self.revealed_answers:
            self.revealed_answers.remove(index)
        else:
            self.revealed_answers.add(index)

        self.update_blank()

    def update_blank(self):
        answers = self.data.get("answers", [])

        for index, box in self.blank_boxes:
            if index in self.revealed_answers:
                text = str(answers[index])
            else:
                text = "?"

            box.set_text(text)
            box.set_alignment(
                Qt.AlignmentFlag.AlignCenter
            )

            box.adjustSize()

    # -------------------------
    # Short Answer / Essay
    # -------------------------

    def create_question_answer(self):
        self.question_label = QLabel(self)
        self.question_label.setWordWrap(True)
        self.question_label.setAutoFillBackground(False)

        self.question_label.setStyleSheet("""
            QLabel {
                color: #1F2937;
                background: transparent;
                border: none;
                padding: 0px;
            }
        """)

        self.answer_box = self.create_answer_box(
            font_size=22,
            padding=8,
            word_wrap=True,
        )

        self.answer_box.clicked.connect(
            self.toggle_answer
        )

    def toggle_answer(self):
        self.answer_revealed = not self.answer_revealed
        self.update_answer_box()

    def update_answer_box(self):
        question = str(
            self.data.get("question", "")
        )

        answer = str(
            self.data.get("answer", "")
        )

        question_height = self.data.get(
            "question_height",
            40,
        )

        spacing = self.data.get(
            "spacing",
            8,
        )

        if self.input_type == "short_answer":
            answer_height = self.data.get(
                "answer_height",
                44,
            )
        else:
            answer_height = self.data.get(
                "answer_height",
                max(
                    80,
                    self.height - question_height - spacing,
                ),
            )

        self.question_label.setText(question)

        self.question_label.setStyleSheet(f"""
            QLabel {{
                color: #1F2937;
                font-size: {self.scaled(24)}px;
                background: transparent;
                border: none;
                padding: 0px;
            }}
        """)

        self.question_label.setGeometry(
            0,
            0,
            self.scaled(self.width),
            self.scaled(question_height),
        )

        if self.answer_revealed:
            self.answer_box.set_text(answer)
        else:
            self.answer_box.set_text("?")

        if self.input_type == "essay" and self.answer_revealed:
            alignment = (
                Qt.AlignmentFlag.AlignLeft
                | Qt.AlignmentFlag.AlignTop
            )
        else:
            alignment = Qt.AlignmentFlag.AlignCenter

        self.answer_box.set_alignment(alignment)

        self.answer_box.setGeometry(
            0,
            self.scaled(question_height + spacing),
            self.scaled(self.width),
            self.scaled(answer_height),
        )

        self.question_label.show()
        self.answer_box.show()

    # -------------------------
    # Display
    # -------------------------

    def update_display(self):
        if self.input_type == "blank":
            self.update_blank()
        else:
            self.update_answer_box()

    def render(self):
        self.update_geometry()

        if self.input_type == "blank":
            self.blank_container.setGeometry(
                0,
                0,
                self.scaled(self.width),
                self.scaled(self.height),
            )

            self.blank_layout.setSpacing(
                self.scaled(8)
            )

            self.update_blank()

        else:
            self.update_answer_box()

        self.show()
