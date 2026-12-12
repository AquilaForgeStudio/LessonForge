from PySide6.QtWidgets import QWidget


class CanvasWidget(QWidget):
    REFERENCE_WIDTH = 1280
    REFERENCE_HEIGHT = 720

    def __init__(self, parent=None):
        super().__init__(parent)

        # 캔버스 바깥 영역
        self.setStyleSheet("""
            CanvasWidget {
                background-color: #F3F4F6;
            }
        """)

        # 실제 16:9 콘텐츠 캔버스
        self.canvas = QWidget(self)
        self.canvas.setStyleSheet("""
            QWidget {
                background-color: white;
                border: 1px solid #E5E7EB;
            }
        """)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.update_canvas_size()

    def update_canvas_size(self):
        available_width = self.width()
        available_height = self.height()

        if available_width <= 0 or available_height <= 0:
            return

        reference_ratio = (
            self.REFERENCE_WIDTH / self.REFERENCE_HEIGHT
        )

        available_ratio = available_width / available_height

        if available_ratio > reference_ratio:
            canvas_height = available_height
            canvas_width = int(canvas_height * reference_ratio)
        else:
            canvas_width = available_width
            canvas_height = int(canvas_width / reference_ratio)

        # 중앙 정렬
        x = (available_width - canvas_width) // 2
        y = (available_height - canvas_height) // 2

        self.canvas.setGeometry(
            x,
            y,
            canvas_width,
            canvas_height
        )
