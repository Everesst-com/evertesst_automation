import logging
import json
from typing import Dict, Optional, List
import copy
from libraries.execution_exception import ExecutionException
from libraries.utils import calculate_global_period
from resources.services.employer_employee_service import service as EmployerEmployeeService

logger = logging.getLogger(__name__)
class WorkingTimesBuilder:
    """Builder for creating and managing working times for structural employee agreements."""

    def __init__(
        self,
        client,
        agreement_id: str,
        validate_responses: bool = True,
    ):
        self.client = client
        self.service = EmployerEmployeeService
        self.agreement_id = agreement_id
        self.overrides: Dict = {}
        self.working_times: List[Dict] = []
        self.global_denominator: Optional[float] = None
        self.global_reference_date: Optional[str] = "1990-01-01"
        self.validate_responses = validate_responses

    def with_global_denominator(self, denominator: float) -> "WorkingTimesBuilder":
        """Set a global denominator for all working times unless overridden."""
        self.global_denominator = denominator
        return self

    def with_global_reference_date(self, reference_date: str) -> "WorkingTimesBuilder":
        """Set a global reference date for all working times unless overridden."""
        self.global_reference_date = reference_date
        return self

    def add_working_time(
        self,
        start_date: str,
        end_date: str,
        days: List[Dict],
        denominator: Optional[float] = None,
        reference_date: Optional[str] = None,
    ) -> "WorkingTimesBuilder":
        """Add a working time period with day configurations."""
        working_time = {
            "period": {"startDate": start_date, "endDate": end_date},
            "denominator": denominator if denominator is not None else self.global_denominator,
            "days": days,
        }

        ref_date = reference_date if reference_date is not None else self.global_reference_date
        if ref_date is not None:
            working_time["referenceDate"] = ref_date

        self.working_times.append(working_time)
        return self

    def add_working_times(
        self, working_times: List[Dict]
    ) -> "WorkingTimesBuilder":
        """Add multiple working time periods at once."""
        for wt in working_times:
            self.add_working_time(
                start_date=wt["start_date"],
                end_date=wt["end_date"],
                days=wt["days"],
                denominator=wt.get("denominator"),
                reference_date=wt.get("reference_date"),
            )
        return self

    def add_simple_weekly_schedule(
        self,
        start_date: str,
        end_date: str,
        hours_per_day: Dict,
        denominator: Optional[float] = None,
        reference_date: Optional[str] = None,
    ) -> "WorkingTimesBuilder":
        """Add a simple weekly schedule where each day has fixed hours."""
        days = [
            {"dayNumber": day_num, "employmentHours": hours}
            for day_num, hours in sorted(hours_per_day.items())
        ]

        return self.add_working_time(
            start_date=start_date,
            end_date=end_date,
            days=days,
            denominator=denominator,
            reference_date=reference_date,
        )

    def get_working_time(self) -> List:
        """Returns the current list of working times"""
        return self.working_times

    def clear_working_times(self) -> "WorkingTimesBuilder":
        """Clear all working time periods."""
        self.working_times = []
        return self

    def with_overrides(
        self, step: str, overrides: Dict
    ) -> "WorkingTimesBuilder":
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

    async def register(self) -> Dict:
        """Register the working times with the API."""
        if not self.working_times:
            raise ValueError("No working times to register. Use add_working_time() first.")

        body = {
            "period": calculate_global_period(self.working_times),
            "workingTimes": copy.deepcopy(self.working_times),
        }

        body = self._merge_overrides(body, "working_times")
        logger.info(f'Adding Working Times for Agreement ID: {self.agreement_id} with body: {json.dumps(body)}')
        response = await self.service.v2.structural_employee_agreements.by_id.working_times.put(
            self.client, self.agreement_id, body
        )

        if self.validate_responses and response.status not in [200, 204]:
            raise ExecutionException(f"Failed to register working times. Status: {response.status}, Body: {response.body}")
        return {"status": response.status, "body": response.body}

    async def build(self) -> Dict:
        """Execute registration and return working times data."""
        await self.register()

        return {
            "agreement_id": self.agreement_id,
            "period": calculate_global_period(self.working_times),
            "working_times": self.working_times,
            "total_periods": len(self.working_times),
        }

    def get_summary(self) -> Dict:
        """Get a summary of the working times configuration."""
        if not self.working_times:
            return {
                "total_periods": 0,
                "global_period": None,
                "denominators": [],
                "total_days_configured": 0,
            }

        denominators = [
            wt.get("denominator") for wt in self.working_times if "denominator" in wt
        ]

        total_days = sum(len(wt.get("days", [])) for wt in self.working_times)

        return {
            "total_periods": len(self.working_times),
            "global_period": calculate_global_period(self.working_times),
            "denominators": denominators,
            "total_days_configured": total_days,
            "has_career_breaks": any(
                any("careerBreaks" in day for day in wt.get("days", []))
                for wt in self.working_times
            ),
            "has_medical_absences": any(
                any(
                    "medicalAbsenceOfProgressiveWorkResumption" in day
                    for day in wt.get("days", [])
                )
                for wt in self.working_times
            ),
        }
