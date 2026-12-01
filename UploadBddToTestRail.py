"""Upload the Given/When/Then steps of Robot tests to a TestRail section as BDD cases.

The suite follows from the section. The case id per suite lives in a tag: C_<id>
for the automation suites (31, 37), S<suite>_C_<id> for any other suite
(e.g. S137_C_45678), so one test can be in several suites.

- Test with a case tag for the section's suite -> update_case (title + BDD scenario),
  the case stays in the section it is in.
- Test without one -> add_case in the section, then the new tag is written back
  into the [Tags] line of the .robot file (replacing C_TODO for the automation suites).

Usage:
    python UploadBddToTestRail.py --tag PYP-4497 --section-id 1321 --dry-run
    python UploadBddToTestRail.py --tag PYP-4497 --section-id 1321
    python UploadBddToTestRail.py --tag "Regression AND WhiteCollar" --dir business-configuration --section-id 835
"""
import argparse
import logging
from pathlib import Path

from robot.api import TestSuiteBuilder

from ReportToTestRailByTag import case_id_for_suite, case_tag_prefix
from resources.api.testrailAPI import TestRailAPI, APIError
from resources.config.loader import ConfigLoader

logger = logging.getLogger(__name__)

BDD_TEMPLATE_ID = 4


def bdd_scenario(test) -> list:
    """Top-level keyword calls of the test, one per line, as written in the .robot file.

    TestRail returns this field as a JSON string on GET, but add_case/update_case want a real array.
    """
    lines = ["    ".join([kw.name, *kw.args]) for kw in test.body if kw.type == "KEYWORD"]
    return [{"content": "\n".join(lines)}]


def write_case_tag(test, case_tag: str) -> bool:
    """Put case_tag in the test's [Tags] line; a plain C_<id> replaces C_TODO if present."""
    path = Path(test.source)
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    # test.lineno is the test name line; its body is indented until the next unindented line
    for i in range(test.lineno, len(lines)):
        line = lines[i]
        if line.strip() and not line[0].isspace():
            break
        if "[Tags]" in line:
            if case_tag.startswith("C_") and "C_TODO" in line:
                lines[i] = line.replace("C_TODO", case_tag, 1)
            else:
                lines[i] = line.replace("[Tags]", f"[Tags]    {case_tag}", 1)
            path.write_text("".join(lines), encoding="utf-8")
            return True
    return False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tag", required=True, help="Robot tag expression, e.g. PYP-4497 or 'Regression AND WhiteCollar'")
    parser.add_argument("--dir", default="tests", help="test directory (default: tests)")
    parser.add_argument("--section-id", type=int, required=True, help="TestRail section; its suite decides which case tag is used")
    parser.add_argument("--dry-run", action="store_true", help="only print what would happen")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO)

    suite = TestSuiteBuilder().build(args.dir)
    suite.filter(included_tags=[args.tag])
    tests = list(suite.all_tests)
    if not tests:
        logger.warning(f"No tests matching tag '{args.tag}' in {args.dir}")
        return

    config = ConfigLoader().load('test')
    testrail = TestRailAPI(config["testrail_url"], config["testrail_user"], config["testrail_api"])
    section = testrail.send_get(f"get_section/{args.section_id}")
    suite_id = section["suite_id"]
    prefix = case_tag_prefix(suite_id)
    logger.info(f"Section {args.section_id} '{section['name']}' is in suite {suite_id}, using {prefix}<id> tags")

    for test in tests:
        case_id = case_id_for_suite(test.tags, suite_id)
        payload = {
            "title": test.name,
            "template_id": BDD_TEMPLATE_ID,
            "custom_testrail_bdd_scenario": bdd_scenario(test),
        }
        action = f"update C{case_id}" if case_id else f"create in section {args.section_id}"
        if args.dry_run:
            logger.info(f"[dry-run] {action}: '{test.name}'\n{payload['custom_testrail_bdd_scenario'][0]['content']}")
            continue
        try:
            if case_id:
                testrail.send_post(f"update_case/{case_id}", payload)
                logger.info(f"Updated C{case_id}: '{test.name}'")
            else:
                created = testrail.send_post(f"add_case/{args.section_id}", payload)
                case_tag = f"{prefix}{created['id']}"
                if write_case_tag(test, case_tag):
                    logger.info(f"Created C{created['id']}: '{test.name}' ({case_tag} written to {test.source})")
                else:
                    logger.warning(f"Created C{created['id']} but no [Tags] line found for '{test.name}', add {case_tag} by hand")
        except APIError as e:
            logger.warning(f"Failed to {action} for '{test.name}': {e}")


if __name__ == '__main__':
    main()
