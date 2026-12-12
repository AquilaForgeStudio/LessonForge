
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)


class TOCPanel(QWidget):
    page_selected = Signal(object)

    def __init__(self, pages, is_lesson, parent=None):
        super().__init__(parent)

        self.pages = pages
        self.is_lesson = is_lesson

        self.setup_ui()
        self.load_toc()

    def setup_ui(self):
        self.toc_layout = QVBoxLayout(self)
        self.toc_layout.setContentsMargins(0, 0, 0, 0)
        self.toc_layout.setSpacing(12)

        # 목차 헤더
        self.toc_header = QHBoxLayout()

        self.toc_title = QLabel("목차")
        self.toc_title.setStyleSheet("""
            QLabel {
                color: #1F2937;
                font-size: 19px;
                font-weight: 700;
            }
        """)

        self.toc_header.addWidget(self.toc_title)

        # 목차 트리
        self.toc = QTreeWidget()

        self.toc.setIndentation(0)
        self.toc.setRootIsDecorated(False)
        self.toc.setItemsExpandable(False)
        self.toc.setHeaderHidden(True)

        self.toc.itemClicked.connect(self.on_item_clicked)

        self.toc.setStyleSheet("""
            QTreeWidget {
                border: none;
                padding: 0px;
                background-color: white;
                color: #374151;
                font-size: 14px;
                outline: none;
            }

            QTreeWidget::item {
                height: 38px;
                margin: 0px;
                padding: 0px;
            }

            QTreeWidget::item:hover {
                background-color: #FFF0E5;
                border-radius: 5px;
            }

            QTreeWidget::item:selected {
                background-color: #FFE4D1;
                color: #EA580C;
                border-radius: 5px;
            }
        """)

        self.toc_layout.addLayout(self.toc_header)
        self.toc_layout.addWidget(self.toc)

    def load_toc(self):
        self.toc.clear()

        if not self.is_lesson:
            self.toc.addTopLevelItem(
                QTreeWidgetItem(["목차를 표시할 수 없습니다."])
            )
            return

        if not isinstance(self.pages, list):
            return

        for page in self.pages:
            if not isinstance(page, dict):
                continue

            metadata = page.get("metadata")

            if not isinstance(metadata, dict):
                continue

            if metadata.get("bookmark") is not True:
                continue

            title = metadata.get("title", "제목 없음")
            page_id = metadata.get("id")

            item = QTreeWidgetItem([title])

            item.setData(
                0,
                Qt.ItemDataRole.UserRole,
                page_id
            )

            self.toc.addTopLevelItem(item)

    def set_active_page(self, page_id):
        for index in range(self.toc.topLevelItemCount()):
            item = self.toc.topLevelItem(index)

            item_page_id = item.data(
                0,
                Qt.ItemDataRole.UserRole
            )

            if item_page_id == page_id:
                self.toc.setCurrentItem(item)
                return

        self.toc.clearSelection()
        self.toc.setCurrentItem(None)

    def on_item_clicked(self, item, column):
        page_id = item.data(
            0,
            Qt.ItemDataRole.UserRole
        )

        if page_id is not None:
            self.page_selected.emit(page_id)
