from resources.api.client import endpoint_hits
from endpoint_coverage_report import generate_html_report
import json
import os

PARTIAL_RESULTS_DIR = os.path.join("results", ".coverage_partial")


class EndpointCoverageListener:
    ROBOT_LISTENER_VERSION = 2

    def close(self):
        """Called once after all tests finish in this process.

        Under pabot, each parallel process gets its own copy of
        `endpoint_hits` (separate OS processes = separate memory), so this
        only ever contains the hits from suites run in *this* process.
        Rather than writing a full HTML report per process, dump the raw
        data to a per-process JSON file. A separate merge step (run once,
        after all pabot processes finish) combines these into the single
        endpoint_coverage_*.html report.

        This also still works correctly for a plain, non-pabot `robot`
        run: there's only ever one process, so the merge step just
        combines a single JSON file.
        """
        os.makedirs(PARTIAL_RESULTS_DIR, exist_ok=True)
        partial_path = os.path.join(
            PARTIAL_RESULTS_DIR, f"endpoint_hits_{os.getpid()}.json"
        )
        with open(partial_path, "w", encoding="utf-8") as f:
            json.dump(endpoint_hits, f)

    def _generate_report(self, path):
        # Kept for backward compatibility / manual single-process use.
        generate_html_report(endpoint_hits, path)
