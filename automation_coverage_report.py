"""
automation_coverage_report.py

Generates an Excel report showing automation coverage per TestRail Release
suite, broken down by section. Coverage is determined by the case-level
`Type` field: cases whose Type is set to "Automated" (set manually in
TestRail) count as covered.

This script is READ-ONLY against TestRail - it never writes to cases.

Usage:
    python automation_coverage_report.py
"""

from pathlib import Path
from datetime import datetime

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

from resources.api.testrailAPI import TestRailAPI
from resources.config.loader import ConfigLoader

PROJECT_ID = 1
AUTOMATED_TYPE_NAME = "Automated"

EVERESST_TEAL = "156082"
HEADER_FONT = Font(name="Open Sans", bold=True, color="FFFFFF", size=11)
HEADER_FILL = PatternFill(start_color=EVERESST_TEAL, end_color=EVERESST_TEAL, fill_type="solid")
BODY_FONT = Font(name="Open Sans", size=10)

COLUMN_WIDTHS = [20, 30, 12, 12, 12, 80]
HEADERS = ["Release", "Section", "Total Cases", "Automated", "% Automated", "Not Automated (Titles)"]


def get_all_cases(testrail: TestRailAPI, project_id: int, suite_id: int, limit: int = 250) -> list[dict]:
    """Fetch all cases for a suite, handling TestRail's paginated response format.

    Kept separate from TestRailAPI.get_cases() to avoid changing that method's
    existing behavior/signature used elsewhere (e.g. ReportToTestRail.py).
    """
    offset = 0
    all_cases: list[dict] = []
    while True:
        uri = f"get_cases/{project_id}&suite_id={suite_id}&limit={limit}&offset={offset}"
        result = testrail.send_get(uri)
        cases = result.get("cases", []) if isinstance(result, dict) else result
        if not cases:
            break
        all_cases.extend(cases)
        if len(cases) < limit:
            break
        offset += limit
    return all_cases


def get_release_suites(testrail: TestRailAPI, project_id: int) -> list[dict]:
    """Return all suites whose name starts with 'Release'."""
    suites = testrail.get_suites(project_id)
    suites = suites.get("suites", suites) if isinstance(suites, dict) else suites
    return [s for s in suites if s["name"].strip().lower().startswith("release")]


def get_automated_type_id(testrail: TestRailAPI) -> int:
    """Look up the type_id for the 'Automated' case type."""
    case_types = testrail.get_case_types()
    case_types = case_types.get("case_types", case_types) if isinstance(case_types, dict) else case_types
    for ct in case_types:
        if ct["name"].strip().lower() == AUTOMATED_TYPE_NAME.lower():
            return ct["id"]
    raise ValueError(
        f"No case type named '{AUTOMATED_TYPE_NAME}' found in TestRail. "
        "Check the Type field configuration."
    )


def build_section_lookup(testrail: TestRailAPI, project_id: int, suite_id: int) -> dict[int, str]:
    """Map section_id -> section name for a suite."""
    sections = testrail.get_sections(project_id, suite_id)
    sections = sections.get("sections", sections) if isinstance(sections, dict) else sections
    return {s["id"]: s["name"] for s in sections}


def compute_coverage(testrail: TestRailAPI, project_id: int, automated_type_id: int) -> list[dict]:
    """Compute per-section automation coverage across all Release suites."""
    rows = []
    for suite in get_release_suites(testrail, project_id):
        suite_id = suite["id"]
        suite_name = suite["name"]
        section_lookup = build_section_lookup(testrail, project_id, suite_id)
        cases = get_all_cases(testrail, project_id, suite_id)

        by_section: dict[int, list[dict]] = {}
        for case in cases:
            by_section.setdefault(case.get("section_id"), []).append(case)

        for section_id, section_cases in by_section.items():
            section_name = section_lookup.get(section_id, f"Section {section_id}")
            automated = [c for c in section_cases if c.get("type_id") == automated_type_id]
            not_automated = [c for c in section_cases if c.get("type_id") != automated_type_id]
            total = len(section_cases)
            pct = (len(automated) / total) if total else 0.0

            rows.append({
                "release": suite_name,
                "section": section_name,
                "total": total,
                "automated": len(automated),
                "pct_automated": pct,
                "not_automated_titles": "; ".join(c["title"] for c in not_automated),
            })

    rows.sort(key=lambda r: (r["release"], r["section"]))
    return rows


def write_excel(rows: list[dict], output_path: Path) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Automation Coverage"

    ws.append(HEADERS)
    for col_idx in range(1, len(HEADERS) + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    for row in rows:
        ws.append([
            row["release"],
            row["section"],
            row["total"],
            row["automated"],
            row["pct_automated"],
            row["not_automated_titles"],
        ])

    for i, width in enumerate(COLUMN_WIDTHS, start=1):
        ws.column_dimensions[get_column_letter(i)].width = width

    for r in range(2, ws.max_row + 1):
        ws.cell(row=r, column=5).number_format = "0.0%"
        for c in range(1, len(HEADERS) + 1):
            cell = ws.cell(row=r, column=c)
            cell.font = BODY_FONT
            cell.alignment = Alignment(vertical="top", wrap_text=(c == 6))

    ws.freeze_panes = "A2"
    wb.save(output_path)


def main():
    config = ConfigLoader().load('test')
    testrail = TestRailAPI(
        base_url=config["testrail_url"],
        username=config["testrail_user"],
        api_key=config["testrail_api"],
    )

    automated_type_id = get_automated_type_id(testrail)
    rows = compute_coverage(testrail, PROJECT_ID, automated_type_id)

    output_path = Path(f"automation_coverage_{datetime.now().strftime('%Y%m%d')}.xlsx")
    write_excel(rows, output_path)
    print(f"Coverage report written to: {output_path}")
    print(f"{len(rows)} section rows across {len({r['release'] for r in rows})} release suite(s).")


if __name__ == '__main__':
    main()
