
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QGridLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
)

from ui.viewer.engine.elements.base_element import BaseElement


class MultipleChoiceElement(BaseElement):

    def __init__(self, data: dict, parent=None, base_path=None):
        super().__init__(data, parent, base_path)

        self.question = data.get("question", "")
        self.choices = data.get("choices", [])

        self.selection_mode = data.get(
            "selection_mode",
            "single"
        )

        if self.selection_mode not in ("single", "multiple"):
            raise ValueError(
                f"Unsupported selection mode: {self.selection_mode}"
            )

        answer = data.get("answer", [])

        if isinstance(answer, int):
            answer = [answer]

        self.answer = set(answer)

        self.selected_indices = set()
        self.is_revealed = False

        self.choice_buttons = []

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(12)

        self.question_label = QLabel(self.question, self)
        self.question_label.setWordWrap(True)

        self.main_layout.addWidget(self.question_label)

        self.choice_layout = QGridLayout()
        self.choice_layout.setContentsMargins(0, 0, 0, 0)
        self.choice_layout.setHorizontalSpacing(10)
        self.choice_layout.setVerticalSpacing(10)

        self.main_layout.addLayout(self.choice_layout, 1)

        for index, choice in enumerate(self.choices):
            button = QPushButton(
                f"{index + 1}.  {choice}",
                self
            )

            button.setCursor(
                Qt.CursorShape.PointingHandCursor
            )
            button.setMinimumHeight(46)

            button.clicked.connect(
                lambda checked=False, i=index:
                self.select_choice(i)
            )

            self.choice_buttons.append(button)

        self.reveal_button = QPushButton("정답 확인", self)
        self.reveal_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )
        self.reveal_button.clicked.connect(
            self.toggle_reveal
        )

        self.main_layout.addWidget(self.reveal_button)

        self.update_choice_layout()
        self.render()

    def select_choice(self, index: int):
        if self.is_revealed:
            return

        if self.selection_mode == "single":
            self.selected_indices = {index}

        else:
            if index in self.selected_indices:
                self.selected_indices.remove(index)
            else:
                self.selected_indices.add(index)

        self.update_styles()

    def toggle_reveal(self):
        self.is_revealed = not self.is_revealed

        if self.is_revealed:
            self.reveal_button.setText("다시 풀기")
        else:
            self.reveal_button.setText("정답 확인")

        self.update_styles()

    def update_choice_layout(self):
        for button in self.choice_buttons:
            self.choice_layout.removeWidget(button)

        columns = (
            2
            if self.geometry().width() >= self.scaled(520) else 1
        )

        for index, button in enumerate(self.choice_buttons):
            row = index // columns
            column = index % columns

            self.choice_layout.addWidget(
                button,
                row,
                column
            )

        for column in range(2):
            self.choice_layout.setColumnStretch(column, 1)

    def update_styles(self):
        self.question_label.setStyleSheet(
            f"""
            QLabel {{
                color: #1F2937;
                font-size: {self.scaled(21)}px;
                font-weight: 600;
                background: transparent;
            }}
            """
        )

        for index, button in enumerate(self.choice_buttons):
            background = "#FFFFFF"
            border = "#E5E7EB"
            text = "#374151"

            selected = index in self.selected_indices

            if self.is_revealed:
                if index in self.answer:
                    background = "#DCFCE7"
                    border = "#16A34A"
                    text = "#166534"

                elif selected:
                    background = "#FEE2E2"
                    border = "#DC2626"
                    text = "#991B1B"

            elif selected:
                background = "#FFF7ED"
                border = "#F97316"
                text = "#9A3412"

            button.setStyleSheet(
                f"""
                QPushButton {{
                    background-color: {background};
                    color: {text};
                    border: {self.scaled(2)}px solid {border};
                    border-radius: {self.scaled(10)}px;
                    padding: {self.scaled(10)}px;
                    font-size: {self.scaled(16)}px;
                    font-weight: 500;
                    text-align: left;
                }}
                """
            )

        self.reveal_button.setStyleSheet(
            f"""
            QPushButton {{
                background-color: #F97316;
                color: white;
                border: none;
                border-radius: {self.scaled(10)}px;
                padding: {self.scaled(10)}px;
                min-height: {self.scaled(36)}px;
                font-size: {self.scaled(15)}px;
                font-weight: 600;
            }}
            """
        )

    def resizeEvent(self, event):
        super().resizeEvent(event)

        self.update_choice_layout()
        self.update_styles()

    def render(self):
        self.update_geometry()
        self.update_choice_layout()
        self.update_styles()
