
from PySide6.QtWidgets import QWidget


class BaseElement(QWidget):
    def __init__(self, data: dict, parent=None):
        super().__init__(parent)

        self.data = data

        # 요소의 종류
        self.element_type = data.get("type", "unknown")

        # 요소의 위치
        self.x = data.get("x", 0)
        self.y = data.get("y", 0)

        # 요소의 크기
        self.width = data.get("width", 100)
        self.height = data.get("height", 100)

    def update_geometry(self):
        """JSON에 정의된 좌표와 크기를 위젯에 적용한다."""
        self.setGeometry(
            self.x,
            self.y,
            self.width,
            self.height
        )

    def render(self):
        """하위 요소 클래스에서 구현할 렌더링 메서드."""
        raise NotImplementedError(
            "Subclasses must implement render()."
        )
