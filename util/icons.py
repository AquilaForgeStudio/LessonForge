
from pathlib import Path

from PySide6.QtCore import QByteArray, Qt
from PySide6.QtGui import QIcon, QPixmap, QPainter
from PySide6.QtSvg import QSvgRenderer

from util.path import internal_path


def load_svg(icon_path: str | Path) -> str:
    """SVG 파일을 읽습니다."""
    path = Path(icon_path)
    return path.read_text(encoding="utf-8")


def convert_svg_color(svg_data: str, color: str) -> str:
    """SVG의 currentColor를 지정한 색상으로 변경합니다."""
    return svg_data.replace("currentColor", color)


def create_icon(svg_data: str, size: int = 20) -> QIcon:
    """SVG 데이터를 QIcon으로 변환합니다."""
    svg_bytes = QByteArray(svg_data.encode("utf-8"))
    renderer = QSvgRenderer(svg_bytes)

    if not renderer.isValid():
        raise ValueError("유효하지 않은 SVG 파일입니다.")

    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)

    painter = QPainter(pixmap)
    renderer.render(painter)
    painter.end()

    return QIcon(pixmap)


def get_icon(
    icon_name: str,
    color: str = "#333333",
    size: int = 20
) -> QIcon:
    """아이콘 파일을 불러와 색상을 변경한 QIcon을 반환합니다."""
    icon_path = internal_path(f"resources/icons/{icon_name}")

    svg_data = load_svg(icon_path)
    svg_data = convert_svg_color(svg_data, color)

    return create_icon(svg_data, size)
