
import logging
from pathlib import Path

from util.path import appdata_path


class ErrorLogger:
    logger = logging.getLogger("LessonForge")
    logger.setLevel(logging.INFO)

    @staticmethod
    def log(
        error: Exception,
        source: str = "Unknown",
        error_traceback: str = ""
    ):
        log_path = Path(
            appdata_path("logs/lessonforge.log")
        )

        # 로그 디렉터리 생성
        log_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if not ErrorLogger.logger.handlers:
            handler = logging.FileHandler(
                log_path,
                encoding="utf-8"
            )

            formatter = logging.Formatter(
                "%(asctime)s [%(levelname)s] %(message)s"
            )

            handler.setFormatter(formatter)
            ErrorLogger.logger.addHandler(handler)

        ErrorLogger.logger.error(
            "[%s] %s\n%s",
            source,
            error,
            error_traceback
        )
