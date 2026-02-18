import json
from typing import Any, Dict, Optional, List, Literal
import copy
from datetime import datetime, timedelta
from resources.services.employer_employee_service import service as EmployerEmployeeService

import logging
logger = logging.getLogger(__name__)

class PerformancesBuilder:
    """Builder for creating and managing performances (calendar days) for agreements."""

    def __init__(
        self,
        client,
        service: EmployerEmployeeService,
        agreement_ess_reference: str,
        agreement_type: Literal["employee", "managing_director"] = "employee",
        validate_responses: bool = True,
    ):
        self.client = client
        self.service = service
        self.agreement_ess_reference = agreement_ess_reference
        self.agreement_type = agreement_type
        self.overrides: Dict = {}
        self.calendar_days: Dict = {}
        self.validate_responses = validate_responses

    def add_performance(
        self,
        start_date: str,
        end_date: str,
        code: str,
        hours: Optional[float] = None,
        skip_weekends: bool = False,
    ) -> "PerformancesBuilder":
        """Add performance(s) for a date range."""
        start = datetime.fromisoformat(start_date)
        end = datetime.fromisoformat(end_date)

        current = start
        while current <= end:
            if skip_weekends and current.weekday() >= 5:
                current += timedelta(days=1)
                continue

            date_str = current.strftime("%Y-%m-%d")

            if date_str not in self.calendar_days:
                self.calendar_days[date_str] = {"entries": []}

            entry = {"workTimeElementCode": code}
            if hours is not None:
                entry["numberOfHours"] = hours

            self.calendar_days[date_str]["entries"].append(entry)
            current += timedelta(days=1)

        return self

    def add_performances(
        self,
        performances: List[Dict],
        skip_weekends: bool = False,
    ) -> "PerformancesBuilder":
        """Add multiple performances at once."""
        for perf in performances:
            self.add_performance(
                start_date=perf["start_date"],
                end_date=perf["end_date"],
                code=perf["code"],
                hours=perf.get("hours"),
                skip_weekends=skip_weekends,
            )
        return self

    def clear_calendar(self) -> "PerformancesBuilder":
        """Clear all calendar entries."""
        self.calendar_days = {}
        return self

    def with_overrides(
        self, step: str, overrides: Dict
    ) -> "PerformancesBuilder":
        """Set field overrides for a specific step."""
        self.overrides[step] = overrides
        return self

    def _merge_overrides(self, body: Dict, step: str) -> Dict:
        """Deep merge overrides into the body."""
        if step not in self.overrides:
            return body

        def deep_merge(base: Dict, updates: Dict) -> Dict:
            result = base.copy()
            for key, value in updates.items():
                if (
                    key in result
                    and isinstance(result[key], dict)
                    and isinstance(value, dict)
                ):
                    result[key] = deep_merge(result[key], value)
                else:
                    result[key] = value
            return result

        return deep_merge(body, self.overrides[step])

    async def register_calendar(self) -> Dict:
        """Register the calendar days with the API."""
        if not self.calendar_days:
            raise ValueError("No calendar days to register. Use add_performance() first.")

        body = copy.deepcopy(self.calendar_days)
        body = self._merge_overrides(body, "calendar")
        logger.info(f"Registering calendar for agreement {self.agreement_ess_reference} with body: {json.dumps(body)}")
        if self.agreement_type == "employee":
            response = await self.service.v1.structural_employee_agreements.by_ess_reference.calendar.put(
                self.client, self.agreement_ess_reference, body
            )
        else:
            raise ValueError("Calendar registration is only supported for employee agreements")

        if self.validate_responses and response.status not in [200, 204]:
            raise Exception(f"Failed to register calendar. Status: {response.status}, Body: {response.body}")

        return {"status": response.status, "body": response.body}

    async def simulate_calendar(self) -> Dict:
        """Simulate the calendar calculation without persisting."""
        if not self.calendar_days:
            raise ValueError("No calendar days to simulate. Use add_performance() first.")

        body = copy.deepcopy(self.calendar_days)
        body = self._merge_overrides(body, "calendar")

        if self.agreement_type == "employee":
            response = await self.service.v1.structural_employee_agreements.by_ess_reference.calendar.simulate.put(
                self.client, self.agreement_ess_reference, body
            )
            return response.body
        else:
            raise ValueError("Calendar simulation is only supported for employee agreements")

    async def build(self) -> Dict:
        """Execute all steps and return performance data."""
        await self.register_calendar()

        return {
            "agreement_ess_reference": self.agreement_ess_reference,
            "agreement_type": self.agreement_type,
            "calendar_days": self.calendar_days,
            "total_days": len(self.calendar_days),
            "total_entries": sum(
                len(day["entries"]) for day in self.calendar_days.values()
            ),
        }

    def get_calendar_summary(self) -> Dict:
        """Get a summary of the calendar entries."""
        if not self.calendar_days:
            return {
                "total_days": 0,
                "total_entries": 0,
                "date_range": None,
                "codes_used": [],
            }

        dates = sorted(self.calendar_days.keys())
        codes = {
            entry["workTimeElementCode"]
            for day in self.calendar_days.values()
            for entry in day["entries"]
        }

        return {
            "total_days": len(self.calendar_days),
            "total_entries": sum(
                len(day["entries"]) for day in self.calendar_days.values()
            ),
            "date_range": {"start": dates[0], "end": dates[-1]},
            "codes_used": sorted(list(codes)),
        }
