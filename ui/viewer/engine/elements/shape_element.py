# ruff: noqa: N999
from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QBrush, QColor, QPainter, QPen

from ui.viewer.engine.elements.base_element import BaseElement


class ShapeElement(BaseElement):

    def __init__(
        self,
        data: dict,
        parent=None,
        base_path=None,
        **kwargs
    ):
        super().__init__(data, parent, base_path)

        # 도형 설정
        self.shape = data.get("shape", "rectangle")

        self.fill = data.get("fill", "#F97316")
        self.border_color = data.get(
            "border_color",
            "#333333"
        )
        self.border_width = data.get("border_width", 0)
        self.radius = data.get("radius", 12)

        # 지원하는 도형인지 확인
        supported_shapes = {
            "rectangle",
            "rounded_rectangle",
            "ellipse",
            "line"
        }

        if self.shape not in supported_shapes:
            raise ValueError(
                f"Unsupported shape: {self.shape}"
            )

        # 배경 투명 처리
        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground,
            True
        )

        self.render()

    def render(self):
        self.update_geometry()
        self.update()
        self.show()

    def paintEvent(self, event) :
        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        border_width = self.scaled(self.border_width)

        if border_width > 0 :
            pen = QPen(
                QColor(self.border_color),
                border_width
            )

        else:
            pen = QPen(Qt.PenStyle.NoPen)

        painter.setPen(pen)

        if self.shape == "line" or self.shape is None :
            painter.setBrush(Qt.BrushStyle.NoBrush)
        else:
            painter.setBrush(QBrush(QColor(self.fill)))

        inset = border_width / 2

        rect = QRectF(self.rect()).adjusted(
            inset,
            inset,
            -inset,
            -inset
        )

        if self.shape == "rectangle" :
            painter.drawRect(rect)

        elif self.shape == "rounded_rectangle" :
            radius = self.scaled(self.radius)

            painter.drawRoundedRect(
                rect,
                radius,
                radius
            )

        elif self.shape == "ellipse":
            painter.drawEllipse(rect)

        elif self.shape == "line":
            painter.setPen(
                QPen(
                    QColor(self.border_color),
                    max(1, border_width),
                    Qt.PenStyle.SolidLine,
                    Qt.PenCapStyle.RoundCap
                )
            )

            painter.drawLine(
                rect.topLeft(),
                rect.bottomRight()
            )

        painter.end()