"""
find_automated_case_matches.py

Fuzzy-matches case titles in the automated-tests suites (results/ui-results)
against case titles in every Release* suite, to shortlist which Release-suite
cases are likely covered by automation. Output is a CSV of candidate case IDs
for manual review - this script does NOT change anything in TestRail.

You still confirm each match and set Type = Automated by hand in TestRail.

Usage:
    python find_automated_case_matches.py
"""

from pathlib import Path
from datetime import datetime
from difflib import SequenceMatcher
import csv

from resources.api.testrailAPI import TestRailAPI
from resources.config.loader import ConfigLoader

PROJECT_ID = 1
AUTOMATED_SUITE_IDS = [31, 37]  # RESULTS_SUITE_ID, UI_RESULTS_SUITE_ID (see ReportToTestRail.py)

MATCH_THRESHOLD = 0.80     # >= this: "Matched"
NEAR_MISS_THRESHOLD = 0.65 # >= this and < MATCH_THRESHOLD: "Near-miss" (flagged for manual review)

OUTPUT_HEADERS = ["Release", "Section", "Case ID", "Title", "Matched Automated Title", "Score", "Match Status"]


def get_all_cases(testrail: TestRailAPI, project_id: int, suite_id: int, limit: int = 250) -> list[dict]:
    """Fetch all cases for a suite, handling TestRail's paginated response format."""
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


def build_section_lookup(testrail: TestRailAPI, project_id: int, suite_id: int) -> dict[int, str]:
    """Map section_id -> section name for a suite."""
    sections = testrail.get_sections(project_id, suite_id)
    sections = sections.get("sections", sections) if isinstance(sections, dict) else sections
    return {s["id"]: s["name"] for s in sections}


def normalize_title(title: str) -> str:
    return " ".join(title.strip().lower().split())


def collect_automated_titles(testrail: TestRailAPI, project_id: int, suite_ids: list[int]) -> list[str]:
    """Collect all (normalized) case titles from the automated-tests suites."""
    titles = []
    for suite_id in suite_ids:
        cases = get_all_cases(testrail, project_id, suite_id)
        titles.extend(normalize_title(c["title"]) for c in cases if c.get("title"))
    return titles


def best_match(title: str, candidate_titles: list[str]) -> tuple[str, float]:
    """Return (best matching candidate title, similarity score) for a title."""
    normalized = normalize_title(title)
    best_title, best_score = "", 0.0
    for candidate in candidate_titles:
        score = SequenceMatcher(None, normalized, candidate).ratio()
        if score > best_score:
            best_title, best_score = candidate, score
    return best_title, best_score


def find_matches(testrail: TestRailAPI, project_id: int) -> list[dict]:
    automated_titles = collect_automated_titles(testrail, project_id, AUTOMATED_SUITE_IDS)
    if not automated_titles:
        raise ValueError(f"No cases found in automated suites {AUTOMATED_SUITE_IDS}. Check suite IDs/permissions.")

    rows = []
    for suite in get_release_suites(testrail, project_id):
        suite_id = suite["id"]
        suite_name = suite["name"]
        section_lookup = build_section_lookup(testrail, project_id, suite_id)
        cases = get_all_cases(testrail, project_id, suite_id)

        for case in cases:
            matched_title, score = best_match(case["title"], automated_titles)
            if score < NEAR_MISS_THRESHOLD:
                continue  # not worth reporting

            status = "Matched" if score >= MATCH_THRESHOLD else "Near-miss"
            rows.append({
                "release": suite_name,
                "section": section_lookup.get(case.get("section_id"), f"Section {case.get('section_id')}"),
                "case_id": case["id"],
                "title": case["title"],
                "matched_automated_title": matched_title,
                "score": round(score, 3),
                "status": status,
            })

    rows.sort(key=lambda r: (r["release"], r["section"], -r["score"]))
    return rows


def write_csv(rows: list[dict], output_path: Path) -> None:
    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(OUTPUT_HEADERS)
        for row in rows:
            writer.writerow([
                row["release"],
                row["section"],
                row["case_id"],
                row["title"],
                row["matched_automated_title"],
                row["score"],
                row["status"],
            ])


def main():
    config = ConfigLoader().load('test')
    testrail = TestRailAPI(
        base_url=config["testrail_url"],
        username=config["testrail_user"],
        api_key=config["testrail_api"],
    )

    rows = find_matches(testrail, PROJECT_ID)
    matched = sum(1 for r in rows if r["status"] == "Matched")
    near_miss = sum(1 for r in rows if r["status"] == "Near-miss")

    output_path = Path(f"automated_case_matches_{datetime.now().strftime('%Y%m%d')}.csv")
    write_csv(rows, output_path)

    print(f"Match report written to: {output_path}")
    print(f"{matched} matched (>= {MATCH_THRESHOLD:.0%}), {near_miss} near-miss "
    f"({NEAR_MISS_THRESHOLD:.0%}-{MATCH_THRESHOLD:.0%}) for manual review.")


if __name__ == '__main__':
    main()
