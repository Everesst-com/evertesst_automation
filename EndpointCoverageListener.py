from resources.api.client import endpoint_hits
from datetime import datetime

class EndpointCoverageListener:
    ROBOT_LISTENER_VERSION = 2

    def close(self):
        """Called once after all tests finish."""
        date_str = datetime.now().strftime("%Y%m%d-%H%M%S")
        self._generate_report(f"results/endpoint_coverage_{date_str}.html")

    def _generate_report(self, path):
        rows = ""
        total_calls = 0

        for endpoint, data in sorted(endpoint_hits.items()):
            count = data["count"]
            statuses = data["status"]
            total_calls += count
            pass_count = statuses.count("PASS")
            fail_count = statuses.count("FAIL")
            color = "#d4edda" if fail_count == 0 else "#f8d7da"
            rows += f"""
            <tr style="background:{color}">
                <td>{endpoint}</td>
                <td>{count}</td>
                <td style="color:green">{pass_count} ✅</td>
                <td style="color:red">{fail_count} ❌</td>
            </tr>"""

        html = f"""<!DOCTYPE html>
        <html>
        <head>
            <title>API Coverage Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; padding: 20px; }}
                table {{ border-collapse: collapse; width: 100%; }}
                th, td {{ border: 1px solid #ccc; padding: 10px; text-align: left; }}
                th {{ background: #343a40; color: white; }}
            </style>
        </head>
        <body>
            <h1>API Endpoint Coverage</h1>
            <p>Total endpoints tracked: <strong>{len(endpoint_hits)}</strong> |
            Total calls: <strong>{total_calls}</strong></p>
            <table>
                <tr>
                    <th>Endpoint</th>
                    <th>Times Hit</th>
                    <th>Pass</th>
                    <th>Fail</th>
                </tr>
                {rows}
            </table>
        </body>
        </html>"""

        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"\nCoverage report written to: {path}")