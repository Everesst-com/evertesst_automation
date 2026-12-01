"""Report only the tests matching a Robot tag expression to TestRail.

Usage: python ReportToTestRailByTag.py --tag "Regression AND WhiteCollar"
Reuses everything from ReportToTestRail.py; only the tag filter and run name differ.
"""
import argparse
import logging
import re
from datetime import datetime, timedelta
from pathlib import Path
from typing import List

from robot.api import ExecutionResult
from rich.prompt import Prompt

from ReportToTestRail import (
    MyResultVisitor,
    ReportToTestRailException,
    RESULTS_SUITE_ID,
    UI_RESULTS_SUITE_ID,
    find_report_matches,
    report_results_with_attachments,
)
from resources.api.testrailAPI import TestRailAPI
from resources.config.loader import ConfigLoader

logger = logging.getLogger(__name__)

AUTOMATION_SUITES = {RESULTS_SUITE_ID, UI_RESULTS_SUITE_ID}


def case_tag_prefix(suite_id: int) -> str:
    """Automation suites use the plain C_<id> tag, any other suite S<suite>_C_<id>."""
    return "C_" if suite_id in AUTOMATION_SUITES else f"S{suite_id}_C_"


def case_id_for_suite(tags, suite_id: int) -> int | None:
    pattern = re.compile(rf"^{re.escape(case_tag_prefix(suite_id))}(\d+)$")
    return next((int(m.group(1)) for t in tags if (m := pattern.match(t))), None)


def process_report_by_tag(
    report_dir: Path,
    report_date: str,
    suite_id: int,
    testrail: TestRailAPI,
    tag: str,
    project_id: int = 1,
    upload_screenshots: bool = False,
    run_id: int | None = None
) -> None:
    """Like ReportToTestRail.process_report, but only for tests matching `tag`."""
    matches = find_report_matches(report_dir, report_date)
    if len(matches) > 1:
        raise ReportToTestRailException(f"Multiple report files found for date: {report_date} in {report_dir}")

    output_file = matches[0]
    result = ExecutionResult(output_file)
    # Same tag expression syntax as robot -i, e.g. "Regression AND WhiteCollar"
    result.suite.filter(included_tags=[tag])
    if not result.suite.test_count:
        logger.warning(f"No tests matching tag '{tag}' in {output_file}, nothing reported")
        return

    if run_id is not None:
        # The run decides the suite, and so which case tag (C_ or S<suite>_C_) to use
        suite_id = testrail.send_get(f"get_run/{run_id}")["suite_id"]

    visitor = MyResultVisitor()
    result.visit(visitor)
    case_info_list = visitor.get_all_test_cases()
    case_ids: List[int] = []
    for case in case_info_list:
        case_id = case_id_for_suite(case['tags'], suite_id)
        if case_id:
            case['case_id'] = case_id
            case_ids.append(case_id)
    if not case_ids:
        logger.warning(f"No tests with a {case_tag_prefix(suite_id)}<id> tag for suite {suite_id}, nothing reported")
        return

    if run_id is None:
        run = testrail.create_test_run(
            project_id, suite_id, name=f"Automated Test Run_{report_date}_{tag}",
            include_all=False, case_ids=case_ids
        )
        run_id = run['id']
        logger.info(f"Created test run in TestRail with ID: {run_id}")
    else:
        # Cases that are not part of this run are rejected by TestRail and logged as warnings
        logger.info(f"Reporting to existing TestRail run {run_id}")

    report_results_with_attachments(
        testrail, run_id, report_dir, report_dir / f"entity-reports-{report_date}",
        case_info_list, upload_screenshots=upload_screenshots
    )
    logger.info(f"Reported {len(case_info_list)} tests with tag '{tag}' to TestRail run {run_id}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("--tag", required=True, help="Robot tag expression, e.g. PYP-4497 or 'Regression AND WhiteCollar'")
    parser.add_argument("--run-id", type=int, help="report into this existing TestRail run instead of creating a new one")
    args = parser.parse_args()
    tag, run_id = args.tag, args.run_id

    logging.basicConfig(level=logging.INFO)
    choice = Prompt.ask("Enter the amount of days to go back", default="0")
    report_date = (datetime.now() - timedelta(days=int(choice))).strftime("%Y%m%d")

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
        process_report_by_tag(results_dir, report_date, RESULTS_SUITE_ID, testrail, tag, run_id=run_id)
    if ui_results_matches:
        process_report_by_tag(ui_results_dir, report_date, UI_RESULTS_SUITE_ID, testrail, tag, upload_screenshots=True, run_id=run_id)
