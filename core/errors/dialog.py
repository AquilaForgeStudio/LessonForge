
from PySide6.QtCore import Qt, QUrl, QUrlQuery
from PySide6.QtGui import QDesktopServices, QGuiApplication
from PySide6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
)


class ErrorDialog(QDialog):
    def __init__(
        self,
        error: Exception,
        source: str = "Unknown",
        error_traceback: str = "",
        parent=None
    ):
        super().__init__(parent)

        self.error = error
        self.source = source
        self.error_traceback = error_traceback

        self.setWindowTitle("LessonForge - 오류")
        self.setMinimumWidth(520)
        self.setWindowFlag(
            Qt.WindowType.WindowContextHelpButtonHint,
            False
        )

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(24, 24, 24, 24)

        # 제목
        title = QLabel("오류가 발생했습니다.")
        title.setStyleSheet(
            "font-size: 20px; font-weight: bold;"
        )

        # 오류 메시지
        message = QLabel(str(self.error))
        message.setWordWrap(True)
        message.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )

        # 발생 위치
        source = QLabel(f"발생 위치: {self.source}")
        source.setStyleSheet("color: #777777;")

        # 상세 정보
        self.details = QPlainTextEdit()
        self.details.setReadOnly(True)
        self.details.setPlainText(self.error_traceback)
        self.details.setVisible(False)
        self.details.setMaximumHeight(180)

        # 상세 정보 버튼
        self.details_button = QPushButton("상세 정보 보기")
        self.details_button.clicked.connect(
            self.toggle_details
        )

        # 복사 버튼
        copy_button = QPushButton("오류 내용 복사")
        copy_button.clicked.connect(self.copy_error)

        # issue 신고 버튼
        issue_button = QPushButton("Issue 신고하기")
        issue_button.clicked.connect(self.report_issue)

        # 닫기 버튼
        close_button = QPushButton("닫기")
        close_button.clicked.connect(self.accept)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.details_button)
        button_layout.addStretch()
        button_layout.addWidget(issue_button)
        button_layout.addWidget(copy_button)
        button_layout.addWidget(close_button)

        layout.addWidget(title)
        layout.addWidget(message)
        layout.addWidget(source)
        layout.addWidget(self.details)
        layout.addLayout(button_layout)

    def toggle_details(self):
        visible = not self.details.isVisible()

        self.details.setVisible(visible)
        self.details_button.setText(
            "상세 정보 접기" if visible else "상세 정보 보기"
        )

    def copy_error(self):
        text = (
            f"LessonForge 오류\n"
            f"발생 위치: {self.source}\n"
            f"오류: {self.error}\n\n"
            f"{self.error_traceback}"
        )

        QGuiApplication.clipboard().setText(text)

    def report_issue(self):
        title = f"[Bug] {self.error}"

        body = (
            "## 오류 설명\n"
            f"- 발생 위치: {self.source}\n"
            f"- 오류 유형: {type(self.error).__name__}\n"
            f"- 오류 메시지: {self.error}\n\n"
            "## Traceback\n"
            "```text\n"
            f"{self.error_traceback}\n"
            "```\n\n"
            "## 추가 정보\n"
            "추가 설명을 작성해 주세요.\n"
        )

        url = QUrl(
            "https://github.com/AquilaForgeStudio/LessonForge/issues/new"
        )

        query = QUrlQuery()
        query.addQueryItem("title", title)
        query.addQueryItem("body", body)

        url.setQuery(query)

        opened = QDesktopServices.openUrl(url)

        if not opened:
            QMessageBox.warning(
                self,
                "Issue 신고",
                "GitHub 페이지를 열 수 없습니다."
            )