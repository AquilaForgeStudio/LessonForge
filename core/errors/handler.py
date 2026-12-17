import traceback

from core.errors.dialog import ErrorDialog
from core.errors.logger import ErrorLogger


class ErrorHandler:
    @staticmethod
    def handle(error: Exception, source: str = "Unknown"):
        error_traceback = "".join(
            traceback.format_exception(
                type(error),
                error,
                error.__traceback__
            )
        )

        try:
            ErrorLogger.log(
                error,
                source,
                error_traceback
            )
        except Exception as log_error:
            print(f"Failed to write error log: {log_error}")

        dialog = ErrorDialog(
            error,
            source,
            error_traceback
        )
        dialog.exec()