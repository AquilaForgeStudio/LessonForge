
from PySide6.QtCore import QEvent
from PySide6.QtWidgets import QWidget


class BaseElement(QWidget):
    BASE_WIDTH = 1280
    BASE_HEIGHT = 720

    def __init__(self, data: dict, parent=None, base_path=None):
        super().__init__(parent)

        self.data = data
        self.base_path = base_path

        self.element_type = data.get("type", "unknown")

        self.x = data.get("x", 0)
        self.y = data.get("y", 0)

        self.width = data.get("width", 100)
        self.height = data.get("height", 100)

        self.scale_factor = 1.0

        if parent is not None:
            parent.installEventFilter(self)

    def eventFilter(self, watched, event):
        if (
            watched is self.parent()
            and event.type() == QEvent.Type.Resize
        ):
            self.render()

        return super().eventFilter(watched, event)

    def scaled(self, value: int) -> int:
        return round(value * self.scale_factor)

    def update_geometry(self):
        if self.parent() is None:
            return

        self.scale_factor = (
            self.parent().width() / self.BASE_WIDTH
        )

        self.setGeometry(
            self.scaled(self.x),
            self.scaled(self.y),
            self.scaled(self.width),
            self.scaled(self.height)
        )

    def render(self):
        raise NotImplementedError(
            "Subclasses must implement render()."
        )
