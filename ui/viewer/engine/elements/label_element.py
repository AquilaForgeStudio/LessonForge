
from typing import ClassVar

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel

from ui.viewer.engine.elements.base_element import BaseElement


class LabelElement(BaseElement):
    STYLES: ClassVar[dict] = {
        "body": {
            "font_size": 24,
            "font_weight": 400,
        },
        "h1": {
            "font_size": 48,
            "font_weight": 700,
        },
        "h2": {
            "font_size": 36,
            "font_weight": 700,
        },
        "h3": {
            "font_size": 28,
            "font_weight": 700,
        },
    }

    def __init__(self, data: dict, parent=None,base_path=None,  **kwargs):
        super().__init__(data, parent, base_path)

        self.label = QLabel(self)
        self.label.setText(data.get("content", ""))

        self.style = data.get("style", "body")
        self.apply_style()

        self.render()


    def apply_style(self):
        style = self.STYLES.get(
            self.style,
            self.STYLES["body"]
        )

        font_size = self.scaled(style["font_size"])

        self.label.setStyleSheet(f"""
            QLabel {{
                color: #1F2937;
                font-size: {font_size}px;
                font-weight: {style["font_weight"]};
                background: transparent;
                border: none;
            }}
        """)

        self.label.setAlignment(
            Qt.AlignmentFlag.AlignLeft
            | Qt.AlignmentFlag.AlignVCenter
        )


    def render(self):
        self.update_geometry()

        self.label.setGeometry(
            0,
            0,
            self.scaled(self.width),
            self.scaled(self.height)
        )

        self.apply_style()
        self.show()
