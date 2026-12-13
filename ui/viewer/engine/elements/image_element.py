
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QLabel

from ui.viewer.engine.elements.base_element import BaseElement


class ImageElement(BaseElement):

    def __init__(
        self,
        data: dict,
        parent=None,
        base_path=None,
        **kwargs
    ):
        super().__init__(data, parent, base_path)

        self.source = data.get("source", "")
        self.fit = data.get("fit", "contain")

        self.base_path = (
            Path(base_path) if base_path else None
        )

        self.image_label = QLabel(self)

        self.load_image()
        self.render()

    def load_image(self):
        if not self.source:
            raise ValueError(
                "Image source is required."
            )

        image_path = Path(self.source)

        if not image_path.is_absolute():
            if self.base_path is None:
                raise ValueError(
                    "base_path is required for relative image paths."
                )

            image_path = self.base_path / image_path

        self.pixmap = QPixmap(str(image_path))

        if self.pixmap.isNull():
            raise ValueError(
                f"Failed to load image: {image_path}"
            )

    def render(self):
        self.update_geometry()

        # 배율이 적용된 이미지 영역 크기
        scaled_width = max(
            1,
            self.scaled(self.width)
        )

        scaled_height = max(
            1,
            self.scaled(self.height)
        )

        # 이미지 크기 조정
        scaled_pixmap = self.pixmap.scaled(
            scaled_width,
            scaled_height,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )

        # 이미지 표시 영역
        self.image_label.setGeometry(
            0,
            0,
            scaled_width,
            scaled_height
        )

        self.image_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.image_label.setPixmap(
            scaled_pixmap
        )

        self.show()
