import sys


class CustomException(Exception):
    def __init__(self, error_message, error_detail=None):
        super().__init__(error_message)

        if error_detail is not None:
            _, _, exc_tb = error_detail.exc_info()
        else:
            exc_tb = None

        if exc_tb is not None:
            file_name = exc_tb.tb_frame.f_code.co_filename
            line_number = exc_tb.tb_lineno

            self.error_message = (
                f"Error in [{file_name}] at line [{line_number}] -> {error_message}"
            )
        else:
            # fallback when no traceback exists
            self.error_message = f"{error_message}"

    def __str__(self):
        return self.error_message