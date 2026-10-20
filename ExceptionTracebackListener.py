import json
import re
from datetime import datetime
from pathlib import Path
from typing import Literal
from robot import running, result
from robot.api import logger as robot_logger
from robot.utils.error import get_error_details


class ExceptionTracebackListener:

    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    ROBOT_LISTENER_API_VERSION = 3

    def __init__(
        self,
        report_created:str,
        exception_details_log_level: Literal["DEBUG", "INFO", "WARN", "ERROR"] = "INFO",
        ui_tests:bool= False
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
        # This makes Robot Framework use THIS instance as the listener too
        self.ROBOT_LIBRARY_LISTENER = self
        date_str = datetime.now().strftime("%Y%m%d")
        if ui_tests:
            self._entity_report_dir = Path("ui-results") / f"entity-reports-{date_str}"
        else:
            self._entity_report_dir = Path("results") / f"entity-reports-{date_str}"
        self._report_created = int(report_created) if str(report_created).strip().isdigit() else 0
        if self._report_created == 1:
            self._entity_report_dir.mkdir(parents=True, exist_ok=True)

    def start_test(self, data: running.TestCase, result: result.TestCase):
        """Reset captured entities at the start of each test."""
        self._captured_entities = []

    def capture_created_data(self, label: str, entity: dict | list[dict]):
        """Keyword: store a created entity (or a list of entities) with a descriptive label.
        A single dict is stored under `label`. A list of dicts is stored as one
        entry per element, labelled `label[0]`, `label[1]`, ...

        Example usage in .robot file:
            ${customer}=     Create Customer     ...
            Capture Created Data    customer     ${customer}

            ${customers}=    Create Customers    ...
            Capture Created Data    customers    ${customers}
        """
        if isinstance(entity, dict):
            self._captured_entities.append((label, entity))
        elif isinstance(entity, list):
            for index, item in enumerate(entity):
                if not isinstance(item, dict):
                    robot_logger.error(
                        msg=f"Capture Created Data: '{label}[{index}]' is not a dict, skipping."
                    )
                    continue
                self._captured_entities.append((f"{label}[{index}]", item))
        else:
            robot_logger.error(
                msg=f"Capture Created Data: '{label}' is not a dict or list of dicts, skipping."
            )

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

    @staticmethod
    def _sanitize_filename(name: str) -> str:
        """Convert a test name to a safe filename."""
        sanitized = re.sub(r"[^\w\s-]", "", name)
        sanitized = re.sub(r"\s+", "_", sanitized).strip("_")
        return sanitized[:150]  # cap length for long test names

    def end_test(self, data: running.TestCase, result: result.TestCase):
        """Write captured entities to a sidecar JSON file."""
        if not self._captured_entities:
            return
        filename = self._sanitize_filename(data.name) + ".json"
        output_path = self._entity_report_dir / filename
        payload = [
            {"label": label, "entity": entity}
            for label, entity in self._captured_entities
        ]
        if self._report_created == 1:
            output_path.write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")

    # https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html#listener-version-3
    def end_keyword(self, data: running.Keyword, result: result.Keyword):
        if result.status == "FAIL":
            error_message, error_traceback = get_error_details(full_traceback=True)
            trace_details = (
                f"keyword failed with error message: {error_message}\n"
                f"{error_traceback}"
            )
            self.logger_func(msg=trace_details)
