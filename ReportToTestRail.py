import logging
import json
import re
from pathlib import Path
from typing import List, Dict
from datetime import datetime,timedelta
from robot.api import ExecutionResult, ResultVisitor
from robot.result.model import TestCase, Keyword
from rich.prompt import Prompt
from rich.console import Console
from rich.theme import Theme
from resources.api.testrailAPI import TestRailAPI, APIError
from resources.config.loader import ConfigLoader

logger = logging.getLogger(__name__)

class ReportToTestRailException(Exception):
    def __init__(self,msg:str):
        super().__init__(msg)

def collect_fail_details(item, depth: int = 0) -> List[str]:
    """Recursively collect ERROR log messages and failing keyword names."""
    details = []

    # Actual keyword with messages
    if isinstance(item, Keyword):
        for msg in item.messages:
            if msg.level == "ERROR":
                details.append(f"[{item.full_name}] {msg.message}")

    # Recurse into body for any item that has one (keywords, for loops, if branches, etc.)
    if hasattr(item, "body"):
        for child in item.body:
            details.extend(collect_fail_details(child, depth + 1))

    # If/For/While have branches or body items — also walk those
    if hasattr(item, "branches"):
        for branch in item.branches:
            details.extend(collect_fail_details(branch, depth + 1))

    return details

def sanitize_filename(name: str) -> str:
    """Must match the logic in ExceptionTracebackListener._sanitize_filename."""
    sanitized = re.sub(r"[^\w\s-]", "", name)
    sanitized = re.sub(r"\s+", "_", sanitized).strip("_")
    return sanitized[:150]


def load_entities_block(entity_report_dir: Path, test_name: str) -> str:
    """Load and format the entities block from the sidecar JSON file, if it exists."""
    filename = sanitize_filename(test_name) + ".json"
    json_path = entity_report_dir / filename
    if not json_path.exists():
        return ""
    try:
        payload = json.loads(json_path.read_text(encoding="utf-8"))
        lines = ["Created Entities:"]
        for entry in payload:
            lines.append(f"  [{entry['label']}]")
            formatted = json.dumps(entry["entity"], indent=4, default=str)
            for line in formatted.splitlines():
                lines.append(f"  {line}")
            lines.append("")
        return "\n".join(lines)
    except json.JSONDecodeError as e:
        return f"Created Entities:\n  (failed to load: {e})"

class MyResultVisitor(ResultVisitor):
    def __init__(self, entity_report_dir: Path):
        super().__init__()
        self.test_cases = []
        self._entity_report_dir = entity_report_dir

    def visit_test(self, test: TestCase):
        entities_block = load_entities_block(self._entity_report_dir, test.name)
        if test.status == "FAIL":
            fail_lines = []

            for item in test.body:
                if hasattr(item, "status"):  # top-level keywords
                    fail_lines.extend(collect_fail_details(item))

            message_parts = []
            if entities_block:
                message_parts.append(entities_block)
            if test.message:
                message_parts.append(f"Test failure message:\n{test.message}")
            if fail_lines:
                message_parts.append("Keyword error details:\n" + "\n".join(fail_lines))

            full_message = "\n\n".join(message_parts) if message_parts else "No details available"
        else:
            message_parts = []
            if entities_block:
                message_parts.append(entities_block)
            if test.message:
                message_parts.append(f"Test message:\n{test.message}")
            full_message = "\n\n".join(message_parts) if message_parts else "No details available"

        self.test_cases.append({
            "name": test.name,
            "status": test.status,
            "message": full_message,
            "tags": test.tags,
            "elapsed_time": self.format_timedelta(test.elapsed_time),
        })

    def get_all_test_cases(self) -> List[Dict]:
        """Get all cases"""
        return self.test_cases

    def format_timedelta(self, td: timedelta) -> str:
        """Format as TestRail expects, e.g. '45s', '5m 3s', '1h 2m 10s'.

        Days are folded into hours. Anything under a second is reported as
        '1s' so the value is never empty (TestRail ignores or rejects zero).
        """
        total = max(int(round(td.total_seconds())), 1)
        hours, remainder = divmod(total, 3600)
        minutes, seconds = divmod(remainder, 60)

        parts = []
        if hours:
            parts.append(f"{hours}h")
        if minutes:
            parts.append(f"{minutes}m")
        if seconds:
            parts.append(f"{seconds}s")
        return " ".join(parts)

RESULTS_SUITE_ID = 31
UI_RESULTS_SUITE_ID = 37

# Screenshots dropped next to the UI output.xml, named after the test that
# produced them, e.g. "Verify that OPERATOR can download Basisloon_1.png".
ATTACHMENT_EXTENSION = ".png"
ATTACHMENT_SUFFIX_PATTERN = re.compile(r"_(\d+)$")


def find_attachment(attachment_dir: Path, test_name: str) -> Path | None:
    """Return the attachment belonging to a test, highest number wins.

    Matches `<test name>.png` and `<test name>_<number>.png`. The unnumbered
    file counts as number 0, so it is only used when no numbered file exists.
    Returns None when the test has no attachment.
    """
    if not attachment_dir.exists():
        return None

    candidates: List[tuple[int, Path]] = []
    for path in attachment_dir.glob(f"*{ATTACHMENT_EXTENSION}"):
        stem = path.stem
        if stem == test_name:
            candidates.append((0, path))
            continue
        if not stem.startswith(test_name):
            continue
        match = ATTACHMENT_SUFFIX_PATTERN.fullmatch(stem[len(test_name):])
        if match:
            candidates.append((int(match.group(1)), path))

    if not candidates:
        return None

    # max() on the number, so _10 beats _9 (a plain sort on the name would not)
    return max(candidates, key=lambda candidate: candidate[0])[1]


def report_results_with_attachments(
    testrail: TestRailAPI,
    run_id: int,
    attachment_dir: Path,
    case_info_list: List[Dict]
) -> None:
    """Report results one case at a time and attach the test's screenshot.

    Results are posted per case (rather than in one batch) because only
    `add_result_for_case` returns the result id that
    `add_attachment_to_result/{result_id}` needs. Failures are logged and
    skipped so one bad case cannot block the rest of the run.
    """
    for case_info in case_info_list:
        case_id = case_info.get('case_id')
        if case_id is None:
            logger.warning(f"Skipping '{case_info['name']}': no C_ tag found, cannot map to a TestRail case")
            continue

        try:
            result = testrail.add_result_for_single_case(run_id, case_id, case_info)
        except APIError as e:
            logger.warning(f"Failed to report result for case C{case_id} ('{case_info['name']}'): {e}")
            continue

        attachment = find_attachment(attachment_dir, case_info['name'])
        if attachment is None:
            continue

        try:
            testrail.add_attachment_to_result(result['id'], attachment)
            logger.info(f"Attached {attachment.name} to result {result['id']} (case C{case_id})")
        except APIError as e:
            logger.warning(f"Failed to attach {attachment.name} to result {result['id']}: {e}")


def find_report_matches(report_dir: Path, report_date: str) -> List[Path]:
    """Return output-{date}-*.xml matches for a given report directory."""
    if not report_dir.exists():
        return []
    return list(report_dir.glob(f'output-{report_date}-*.xml'))


def process_report(
    report_dir: Path,
    report_date: str,
    suite_id: int,
    testrail: TestRailAPI,
    project_id: int = 1,
    upload_attachments: bool = False
) -> None:
    """Parse the output.xml in report_dir, extract case IDs, and report results to TestRail for the given suite_id.

    When `upload_attachments` is True, results are posted per case and any
    matching `.png` in `report_dir` is attached to the result.
    """
    matches = find_report_matches(report_dir, report_date)

    if len(matches) > 1:
        raise ReportToTestRailException(f"Multiple report files found for date: {report_date} in {report_dir}")

    output_file = matches[0]
    entity_report_dir = report_dir / f"entity-reports-{report_date}"
    logger.info(f"Reading Robot Framework output from: {output_file}")
    logger.info(f"Reading entity reports from: {entity_report_dir}")

    result = ExecutionResult(output_file)
    visitor = MyResultVisitor(entity_report_dir=entity_report_dir)
    result.visit(visitor)
    case_ids: List[int] = []
    case_info_list = visitor.get_all_test_cases()
    for case in case_info_list:
        case_id = next((tag for tag in case['tags'] if tag.startswith('C_')), None)
        if case_id:
            case_ids.append(int(case_id[2:]))  # Remove "C_" prefix to get the numeric ID
            case['case_id'] = int(case_id[2:])
    run = testrail.create_test_run(project_id, suite_id, name=f"Automated Test Run_{report_date}", include_all=False, case_ids=case_ids)
    logger.info(f"Created test run in TestRail with ID: {run}")

    if upload_attachments:
        # Per-case reporting: needed to get a result id for the attachments
        report_results_with_attachments(testrail, run['id'], report_dir, case_info_list)
        logger.info(f"Reported test results and attachments to TestRail for run {run['id']}")
        return

    #Will report results to the created run, mapping test cases by their case_id
    testrail.add_result_for_case(run_id=run['id'], test_case_info=case_info_list)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    custom_theme = Theme (
        {"info": "bold cyan", "warning": "magenta", "danger": "bold red"}
    )
    console = Console(width=100, theme=custom_theme)
    choice = Prompt.ask("Enter the amount of days to go back",default="0")
    report_date = (datetime.now() - timedelta(days=int(choice))).strftime("%Y%m%d")  # Use the specified number of days ago for testing

    results_dir = Path("results")
    ui_results_dir = Path("ui-results")

    results_matches = find_report_matches(results_dir, report_date)
    ui_results_matches = find_report_matches(ui_results_dir, report_date)

    if not results_matches and not ui_results_matches:
        raise ReportToTestRailException(f"Report file not found for date: {report_date} in either '{results_dir}' or '{ui_results_dir}'")

    config = ConfigLoader().load('test')
    testrail = TestRailAPI(
        base_url=config["testrail_url"],
        username=config["testrail_user"],
        api_key=config["testrail_api"]
    )

    if results_matches:
        process_report(results_dir, report_date, suite_id=RESULTS_SUITE_ID, testrail=testrail)

    if ui_results_matches:
        process_report(ui_results_dir, report_date, suite_id=UI_RESULTS_SUITE_ID, testrail=testrail, upload_attachments=True)
