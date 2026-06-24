import json
from robot import running, result
from robot.api import logger as robot_logger
from robot.utils.error import get_error_details
from typing import Literal


class ExceptionTracebackListener:

    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    ROBOT_LISTENER_API_VERSION = 3

    def __init__(
        self,
        exception_details_log_level: Literal["DEBUG", "INFO", "WARN", "ERROR"] = "INFO",
    ):
        match exception_details_log_level:
            case "DEBUG":
                self.logger_func = robot_logger.debug
            case "INFO":
                self.logger_func = robot_logger.info
            case "WARN":
                self.logger_func = robot_logger.warn
            case "ERROR":
                self.logger_func = robot_logger.error
            case _:
                raise ValueError("invalid value for exception_details_log_level")

        # List of (label, dict) tuples, in capture order
        self._captured_entities: list[tuple[str, dict]] = []

    def start_test(self, data: running.TestCase, result: result.TestCase):
        """Reset captured entities at the start of each test."""
        self._captured_entities = []

    def capture_created_data(self, label: str, entity: dict):
        """Keyword: store a created entity with a descriptive label.

        Example usage in .robot file:
            ${customer}=    Create Customer    ...
            Capture Created Data    customer    ${customer}
        """
        if not isinstance(entity, dict):
            self.logger_func(msg=f"Capture Created Data: '{label}' is not a dict, skipping.")
            return
        self._captured_entities.append((label, entity))

    def _format_entities_block(self) -> str:
        """Format all captured entities into a readable block."""
        lines = ["Created Entities:"]
        if not self._captured_entities:
            lines.append("  (none)")
        else:
            for label, entity in self._captured_entities:
                lines.append(f"  [{label}]")
                formatted = json.dumps(entity, indent=4, default=str)
                for line in formatted.splitlines():
                    lines.append(f"  {line}")
                lines.append("")  # blank line between entities
        return "\n".join(lines)

    def end_test(self, data: running.TestCase, result: result.TestCase):
        """Prepend the created entities block to the test result message."""
        entities_block = self._format_entities_block()
        original_message = result.message or ""
        result.message = (
            f"{entities_block}\n"
            f"--- Test Result ---\n"
            f"{original_message}"
        )

    # https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html#listener-version-3
    def end_keyword(self, data: running.Keyword, result: result.Keyword):
        if result.status == "FAIL":
            error_message, error_traceback = get_error_details(full_traceback=True)
            trace_details = (
                f"keyword failed with error message: {error_message}\n"
                f"{error_traceback}"
            )
            self.logger_func(msg=trace_details)