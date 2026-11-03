import asyncio
import logging
from typing import Dict, Optional, List, Literal
from datetime import datetime, timedelta, timezone
from dateutil.relativedelta import relativedelta
from resources.utils.json_helpers import convert_payload_to_dict

from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.services.wage_finalization_component import service as WageFinalizationComponent
from resources.services.wage_determination_testsupport_component import service as WageDeterminationService
from resources.services.wage_finalization_service import service as WageFinalizationService
from resources.api.decode_payload import decode_payload
from libraries.execution_exception import ExecutionException

logger = logging.getLogger(__name__)


class WageProcessWorkflow:
    """Workflow for managing wage results, finalization, and corrections."""

    def __init__(
        self,
        client,
        company_ess_reference: str,
        ess_agreement: Optional[str] = None,
        finalization_group_code: Optional[str] = None,
    ):
        self.client = client
        self.ee_service = EmployerEmployeeService
        self.wfc_service = WageFinalizationComponent
        self.wd_service = WageDeterminationService
        self.wfs_service = WageFinalizationService
        self.company_ess_reference = company_ess_reference
        self.ess_agreement = ess_agreement
        self.finalization_group_code = finalization_group_code
        self._company_id: Optional[str] = None
        self._finalization_group_id: Optional[int] = None

    async def get_company_id(self) -> str:
        """Get company ID from company ESS reference."""
        if self._company_id is None:
            response = await self.ee_service.test_support.companies.by_ess_reference.get(
                self.client, self.company_ess_reference
            )
            self._company_id = response.body["companyId"]
            logger.info(f"Retrieved company ID: {self._company_id}")
        return self._company_id

    async def get_finalization_group_id(self) -> int:
        """Get finalization group ID from company via finalization-groups endpoint."""
        if self._finalization_group_id is None:
            company_id = await self.get_company_id()
            finalization_group_code = self.finalization_group_code

            if finalization_group_code is None:

                if self.ess_agreement is None:
                    raise ValueError(
                        "ess_agreement must be provided to retrieve finalization group ID"
                    )

                agreement_response = await self.wfc_service.v1.agreements.get(
                    self.client, self.ess_agreement
                )

                agreements = (
                    agreement_response.body
                    if isinstance(agreement_response.body, list)
                    else [agreement_response.body]
                )

                if not agreements:
                    raise ValueError(f"No agreement data found for {self.ess_agreement}")

                agreement_data = agreements[0]
                finalization_group_code = agreement_data.get("finalizationGroupCode")

                if not finalization_group_code:
                    raise ValueError(
                        f"No finalizationGroupCode found for agreement {self.ess_agreement}"
                    )

                logger.info(f"Agreement has finalization group code: {finalization_group_code}")

            response = await self.wfc_service.v1.finalization_groups.get_return_all_finalization_groups_for_company_id(
                self.client, company_id=company_id
            )

            finalization_groups = (
                response.body if isinstance(response.body, list) else [response.body]
            )

            if not finalization_groups:
                raise ValueError(f"No finalization groups found for company {company_id}")

            matching_group = next(
                (g for g in finalization_groups if g.get("code") == finalization_group_code),
                None
            )

            if not matching_group:
                raise ValueError(
                    f"No finalization group found with code {finalization_group_code} "
                    f"for company {company_id}"
                )

            self._finalization_group_id = matching_group["id"]
            logger.info(
                f"Retrieved finalization group ID: {self._finalization_group_id} "
                f"(code: {finalization_group_code})"
            )

        return self._finalization_group_id

    async def get_wage_period_dates(
        self,
        ess_agreement: Optional[str] = None,
        finalization_group_id: Optional[int] = None,
        excluded_ess_agreements: Optional[List[str]] = None
    ) -> tuple[str, str]:
        """Get wage period start and end dates from agreement ESS reference or finalization group id.
        
        Returns:
            Tuple of (start_date, end_date) in ISO format (YYYY-MM-DD)
        """
        if ess_agreement is None:
            if finalization_group_id is None:
                raise ValueError("No ESS agreement or finalization group ID available.")
            response = await self.wfc_service.v1.finalization_groups.by_finalization_group_id.current_wage_period.get_return_current_wage_period_for_a_finalization_group(
                self.client, finalization_group_id, excluded_ess_agreements
            )
        else:
            response = await self.wfc_service.v1.agreements.by_ess_agreement.current_wage_period.get(
                self.client, ess_agreement
            )
        start_date = response.body.get("startDate")
        end_date = response.body.get("endDate")

        if not start_date or not end_date:
            raise ValueError(f"Invalid wage period dates: start={start_date}, end={end_date}")

        logger.info(f"Current wage period: {start_date} to {end_date}")
        return start_date, end_date

    def _generate_monthly_periods(
        self, end_date: str, start_date: Optional[str] = None
    ) -> List[str]:
        """Generate list of month-end dates up to the specified end date.
        
        Args:
            end_date: End date in ISO format (YYYY-MM-DD)
            start_date: Optional start date in ISO format (YYYY-MM-DD).
                If not provided, uses the first day of end_date's month.
        
        Returns:
            List of period end dates in ISO format (YYYY-MM-DD)
        """
        end = datetime.fromisoformat(end_date)
        start = datetime.fromisoformat(start_date) if start_date else end.replace(day=1)

        periods = []
        current = start

        while current <= end:
            # Get last day of current month
            next_month = current + relativedelta(months=1)
            last_day_of_month = next_month.replace(day=1) - timedelta(days=1)

            # Only include if it's within our range
            if last_day_of_month <= end:
                periods.append(last_day_of_month.strftime("%Y-%m-%d"))

            current = next_month

        logger.info(f"Generated {len(periods)} periods from {start.date()} to {end.date()}")
        return periods

    async def get_wage_results(
        self,
        wage_period_end_date: str,
        created_after: Optional[datetime] = None,
    ) -> List[Dict]:
        """Get wage calculation results for a specific period, optionally filtered by creation time."""
        logger.info(
            f"Fetching wage results for agreement {self.ess_agreement}, "
            f"period ending {wage_period_end_date}"
        )

        response = await self.wfc_service.v1.wageresults.get(
            self.client, self.ess_agreement
        )

        results_by_period = response.body if isinstance(response.body, dict) else {}
        logger.info(f'The API returned: {results_by_period}')
        filtered_results = results_by_period.get(wage_period_end_date, [])
        logger.info(f'Filtered results for period {wage_period_end_date}: {filtered_results}')
        if created_after:
            filtered_results = [
                r for r in filtered_results if self._is_created_after(r, created_after)
            ]
            logger.info(
                f"Found {len(filtered_results)} wage results created after {created_after.isoformat()}"
            )
        else:
            logger.info(f"Found {len(filtered_results)} wage results for the period")

        return filtered_results

    def _is_created_after(self, wage_result: Dict, threshold: datetime) -> bool:
        """Check if a wage result was created after a given threshold time."""
        creation_time_str = wage_result.get("creationTime")

        if not creation_time_str:
            logger.warning(
                f"No creationTime found for calculation {wage_result.get('wageCalculationId')}"
            )
            return False

        try:
            creation_time = datetime.fromisoformat(
                creation_time_str.replace("Z", "+00:00")
            )
            return creation_time > threshold
        except (ValueError, AttributeError) as e:
            logger.error(f"Error parsing creationTime '{creation_time_str}': {e}")
            return False

    async def wait_for_new_calculation(
        self,
        wage_period_end_date: str,
        triggered_at: Optional[datetime] = None,
        timeout_seconds: int = 60,
        poll_interval_seconds: int = 2,
        stabilization_checks: int = 2,
        stabilization_interval_seconds: int = 3,
    ) -> Optional[List[Dict]]:
        """Wait for new wage calculations to appear after triggering a calculation.
        
        Args:
            wage_period_end_date: The wage period end date
            triggered_at: Timestamp to filter calculations created after this time
            timeout_seconds: Maximum time to wait for calculations
            poll_interval_seconds: Time between polling attempts
            stabilization_checks: Number of consecutive checks with same results to consider stable
            stabilization_interval_seconds: Time between stabilization checks
            
        Returns:
            List of wage calculation results, or None if timeout reached
        """
        if triggered_at is None:
            triggered_at = datetime.now(timezone.utc)
            logger.info(f"No triggered_at provided, using current time: {triggered_at.isoformat()}")

        logger.info(f"Waiting for new calculations created after {triggered_at.isoformat()}")

        start_time = datetime.now(timezone.utc)
        end_time = start_time + timedelta(seconds=timeout_seconds)

        previous_results = None
        stable_count = 0

        while datetime.now(timezone.utc) < end_time:
            new_results = await self.get_wage_results(
                wage_period_end_date, created_after=triggered_at
            )

            if new_results:
                # Check if results have stabilized
                if self._results_are_stable(previous_results, new_results):
                    stable_count += 1
                    logger.debug(f"Results stable for {stable_count}/{stabilization_checks} checks")

                    if stable_count >= stabilization_checks:
                        elapsed = (datetime.now(timezone.utc) - start_time).total_seconds()
                        logger.info(
                            f"Found {len(new_results)} new stable calculation(s) after {elapsed:.1f}s"
                        )
                        return new_results

                    # Wait longer between stabilization checks
                    await asyncio.sleep(stabilization_interval_seconds)
                else:
                    # Results changed, reset stability counter
                    if previous_results is not None:
                        logger.debug("Results changed, resetting stability counter")
                    stable_count = 0
                    previous_results = new_results
                    await asyncio.sleep(poll_interval_seconds)
            else:
                await asyncio.sleep(poll_interval_seconds)

        logger.error(f"Timeout reached waiting for new stable calculations after {timeout_seconds}s")
        return []

    def _results_are_stable(
        self,
        previous: Optional[List[Dict]],
        current: List[Dict]
    ) -> bool:
        """Check if wage calculation results are stable (unchanged between checks).
        
        Args:
            previous: Previous list of wage results
            current: Current list of wage results
            
        Returns:
            True if results are considered stable (same calculation IDs and creation times)
        """
        if previous is None:
            return False

        if len(previous) != len(current):
            return False

        # Compare calculation IDs and creation times to detect changes
        prev_data = {
            (r.get("wageCalculationId"), r.get("creationTime"))
            for r in previous
        }
        curr_data = {
            (r.get("wageCalculationId"), r.get("creationTime"))
            for r in current
        }

        return prev_data == curr_data

    async def get_wage_calculation_details(
        self, wage_calculation_id: str
    ) -> Dict:
        """Get detailed wage calculation results."""
        logger.info(f"Fetching detailed wage calculation: {wage_calculation_id}")
        response = await self.wfc_service.v1.wageresults.by_wage_calculation_id.get(
            self.client, wage_calculation_id
        )
        if response.status != 200:
            raise ExecutionException(f"Failed to get wage calculation details. Status: {response.status}, Body: {response.body}")
        return response.body

    async def get_wage_calculation_element_details(
        self, wage_calculation_id: str, wage_result_element_id: str
    ) -> Dict:
        """Get wage calculation result element details."""
        logger.info(f"Fetching wage element details: {wage_calculation_id}, {wage_result_element_id}")
        response = await self.wfc_service.v1.wageresults.by_wage_calculation_id.by_wage_result_element_id.get(
            self.client, wage_calculation_id, wage_result_element_id
        )
        if response.status != 200:
            raise ExecutionException(f"Failed to get wage element details. Status: {response.status}, Body: {response.body}")

        return response.body

    async def get_finalization_status(self, wage_period_end_date: str) -> Optional[str]:
        """Get the complete wage finalization status for a period."""
        results = await self.get_wage_results(wage_period_end_date)

        if not results:
            logger.warning(f"No wage results found for period {wage_period_end_date}")
            return None

        status = results[0].get("completeWageFinalizationStatus")
        logger.info(f"Finalization status for period {wage_period_end_date}: {status} and the results are {results}")
        return status

    async def get_finalization_details(self, wage_period_end_date: str) -> Dict:
        """Get the complete wage finalization details for a period."""
        results = await self.get_wage_results(wage_period_end_date)
        return results[0]

    async def validate_wage_results(
        self,
        wage_period_end_date: str,
        timeout_seconds: int = 60,
        poll_interval_seconds: int = 2,
        stabilization_checks: int = 2,
        stabilization_interval_seconds: int = 3,
    ) -> Dict:
        """Validate wage results for a period, waiting for results to appear if necessary.
        
        Args:
            wage_period_end_date: End date of the wage period
            timeout_seconds: Maximum time to wait for results
            poll_interval_seconds: Time between polling attempts
            stabilization_checks: Number of consecutive checks with same results to consider stable
            stabilization_interval_seconds: Time between stabilization checks
            
        Returns:
            Dictionary containing validation results
        """
        logger.info(f"Validating wage results for period {wage_period_end_date}")

        start_time = datetime.now(timezone.utc)
        end_time = start_time + timedelta(seconds=timeout_seconds)
        waited = False

        previous_results = None
        stable_count = 0

        results = await self.get_wage_results(wage_period_end_date)

        while datetime.now(timezone.utc) < end_time:
            # Check if we have results and they're complete
            if results and not results[0].get("incomplete", True):
                # Check if results have stabilized
                if self._results_are_stable(previous_results, results):
                    stable_count += 1
                    logger.debug(f"Results stable for {stable_count}/{stabilization_checks} checks")

                    if stable_count >= stabilization_checks:
                        break

                    # Wait longer between stabilization checks
                    await asyncio.sleep(stabilization_interval_seconds)
                else:
                    # Results changed, reset stability counter
                    if previous_results is not None:
                        logger.debug("Results changed, resetting stability counter")
                    stable_count = 0
                    previous_results = results
                    await asyncio.sleep(poll_interval_seconds)
            else:
                # No results yet or incomplete, keep polling
                waited = True
                logger.debug(f"No complete results yet for period {wage_period_end_date}, waiting...")
                await asyncio.sleep(poll_interval_seconds)

            results = await self.get_wage_results(wage_period_end_date)

        wait_time = (datetime.now(timezone.utc) - start_time).total_seconds()

        if waited or stable_count > 0:
            if results:
                logger.info(f"Results stabilized after {wait_time:.1f}s")
            else:
                logger.error(f"Timeout reached after {wait_time:.1f}s")

        finalization_status = results[0].get("completeWageFinalizationStatus") if results else None

        validation: Dict = {
            "results": results,
            "period_end_date": wage_period_end_date,
            "total_calculations": len(results),
            "valid": False,
            "finalization_status": finalization_status,
            "details": [],
            "waited": waited,
        }

        if waited or stable_count > 0:
            validation["wait_time_seconds"] = wait_time

        for result in results:
            calc_id = result.get("wageCalculationId")
            is_invalid = result.get("invalid", True)
            cal_details = await self.get_wage_calculation_details(calc_id)
            validation["details"].append(cal_details)

            if is_invalid is False:
                validation["valid"] = True
                validation["details"].append(f"Calculation {calc_id} is valid")
            else:
                validation["details"].append(f"Calculation {calc_id} is invalid")

        logger.info(
            f"Validation complete: valid={validation['valid']}, "
            f"status={validation['finalization_status']}, "
            f"calculations={validation['total_calculations']}"
        )

        return validation

    async def _get_finalization_proposal(
        self,
        wage_period_end_date: str,
        finalization_type: Literal["CURRENT_WAGE_PERIOD_AND_CORRECTIONS", "CORRECTIONS_ONLY"],
        excluded_ess_agreements: Optional[List[str]] = None,
        use_individual_agreement: bool = True,
    ) -> Dict:
        """Get finalization proposal for a period.
        
        Args:
            wage_period_end_date: End date of the wage period
            finalization_type: Type of finalization
            excluded_ess_agreements: List of agreements to exclude
            use_individual_agreement: If False, get proposal for entire group without individual filter
        """
        if finalization_type is None:
            raise ValueError("finalization_type cannot be None")
        
        finalization_group_id = await self.get_finalization_group_id()

        logger.info(f"Getting finalization proposal for period {wage_period_end_date}, type {finalization_type}")

        params = {
            "wage_period_range_end_date": wage_period_end_date,
            "type": finalization_type,
            "finalization_group_id": finalization_group_id,
        }
        
        if use_individual_agreement and self.ess_agreement:
            params["individual_ess_agreement"] = self.ess_agreement
            logger.info(f"Getting proposal for individual agreement: {self.ess_agreement}")
        else:
            logger.info(f"Getting proposal for entire finalization group: {finalization_group_id}")
        
        if excluded_ess_agreements:
            logger.info(f"Excluding ESS agreements: {excluded_ess_agreements}")
            params["excluded_ess_agreement"] = excluded_ess_agreements
        
        response = await self.wfc_service.v1.completewagefinalizations.proposals.get(
            self.client, **params
        )
        if response.status != 200:
            raise ExecutionException(f"Failed to get finalization proposal. Status: {response.status}, Body: {response.body}. The request was: {params}")
        return response.body

    async def _get_existing_finalization_id(
        self,
        wage_period_end_date: str,
        status: Literal["NOT_VALIDATED", "VALIDATED", "FINALIZED"],
    ) -> Optional[str]:
        """Get existing finalization ID for a period with specific status."""
        company_id = await self.get_company_id()

        logger.info(f"Looking for existing finalization with status {status} for period {wage_period_end_date}")

        try:
            response = await self.wfs_service.test_support.finalization_for_company.get(
                self.client, company_id=company_id, max_amount_of_results=200
            )

            finalization_groups = (
                response.body if isinstance(response.body, list) else [response.body]
            )

            for group_data in finalization_groups:
                finalizations = group_data.get("completeWageFinalizations", [])

                for finalization in finalizations:
                    range_end_date = finalization.get("rangeEndDate")
                    agreement_filter = finalization.get("agreementFilter", {})
                    agreement_id = agreement_filter.get("agreementIdentification", {})
                    ess_agreement = agreement_id.get("essAgreement")

                    validated_on = finalization.get("validatedOn")
                    finalized_on = finalization.get("finalizedOn")

                    current_status = "NOT_VALIDATED"
                    if finalized_on:
                        current_status = "FINALIZED"
                    elif validated_on:
                        current_status = "VALIDATED"

                    if (
                        range_end_date == wage_period_end_date
                        and current_status == status
                        and ess_agreement == self.ess_agreement
                    ):
                        finalization_id = finalization.get("completeWageFinalizationId")
                        logger.info(f"Found existing finalization {finalization_id} with status {status}")
                        return finalization_id

            logger.info(f"No existing finalization found with status {status}")
            return None

        except ExecutionException as e:
            logger.warning(f"Error retrieving existing finalizations: {e}")
            return None

    async def finalize_employee_wages(
        self,
        wage_period_end_date: str,
        finalization_type: Literal["CURRENT_WAGE_PERIOD_AND_CORRECTIONS", "CORRECTIONS_ONLY"] = "CURRENT_WAGE_PERIOD_AND_CORRECTIONS",
        start_date: Optional[str] = None,
        cancel: bool = False,
    ) -> Dict:
        """Finalize employee wages or process corrections month by month up to the specified end date."""
        logger.info(f"Starting emp wage finalization period {start_date} until {wage_period_end_date} with type {finalization_type}")
        if finalization_type is None:
            finalization_type = "CURRENT_WAGE_PERIOD_AND_CORRECTIONS"

        finalization_group_id = await self.get_finalization_group_id()
        periods, skip_reason = await self._determine_periods_to_process(
            wage_period_end_date, finalization_type, start_date
        )
        logger.info(f"Determined periods to process: {periods}, skip reason: {skip_reason}")
        if skip_reason:
            return {
                "periods_processed": [],
                "success": True,
                "errors": [],
                "skipped_reason": skip_reason
            }
        try:
            return await self._process_finalization_periods(
                periods, finalization_type, finalization_group_id, cancel=cancel, use_individual_agreement=True
            )
        except ExecutionException as e:
            logger.error(f"Error during employee wage finalization: {e}")

    async def finalize_group_wages(
        self,
        wage_period_end_date: str,
        finalization_type: Literal["CURRENT_WAGE_PERIOD_AND_CORRECTIONS", "CORRECTIONS_ONLY"] = "CURRENT_WAGE_PERIOD_AND_CORRECTIONS",
        start_date: Optional[str] = None,
        excluded_ess_agreements: Optional[List[str]] = None,
        cancel: bool = False,
    ) -> Dict:
        """Finalize group wages or process corrections month by month up to the specified end date."""
        if finalization_type is None:
            finalization_type = "CURRENT_WAGE_PERIOD_AND_CORRECTIONS"

        finalization_group_id = await self.get_finalization_group_id()
        periods, skip_reason = await self._determine_periods_to_process(
            wage_period_end_date, finalization_type, start_date, excluded_ess_agreements
        )

        if skip_reason:
            return {
                "periods_processed": [],
                "success": True,
                "errors": [],
                "skipped_reason": skip_reason
            }
        try:
            return await self._process_finalization_periods(
                periods, finalization_type, finalization_group_id, excluded_ess_agreements, cancel, use_individual_agreement=False
            )
        except ExecutionException as e:
            logger.error(f"Error during group wage finalization: {e}")

    async def finalize_managing_director_wages(
        self,
        wage_period_end_date: str,
        finalization_type: Literal["CURRENT_WAGE_PERIOD_AND_CORRECTIONS", "CORRECTIONS_ONLY"] = "CURRENT_WAGE_PERIOD_AND_CORRECTIONS",
        start_date: Optional[str] = None,
    ) -> Dict:
        """Finalize managing director wages or process corrections using automatic finalization."""
        periods, skip_reason = await self._determine_periods_to_process(
            wage_period_end_date, finalization_type, start_date
        )

        if skip_reason:
            return {
                "periods_processed": [],
                "success": True,
                "errors": [],
                "skipped_reason": skip_reason
            }

        results = {"periods_processed": [], "success": True, "errors": []}

        for period_end in periods:
            try:
                logger.info(f"Processing managing director period ending {period_end} (type: {finalization_type})")

                initial_status = await self.get_finalization_status(period_end)

                finalization_body = {
                    "companyEssReference": self.company_ess_reference,
                    "essAgreement": self.ess_agreement,
                }

                if finalization_type == "CORRECTIONS_ONLY":
                    finalization_body["endDate"] = period_end
                    response = await self.wfc_service.v1.completewagefinalizations.automatic_corrections_finalize.post(
                        self.client, finalization_body
                    )
                    if response.status != 200:
                        raise ExecutionException(f"Failed to finalize corrections for period {period_end}. Status: {response.status}, Body: {response.body}")
                else:
                    finalization_body["currentWagePeriodEndDate"] = period_end
                    response = await self.wfc_service.v1.completewagefinalizations.automatic_finalize.post(
                        self.client, finalization_body
                    )
                    if response.status != 200:
                        raise ExecutionException(f"Failed to finalize managing director period {period_end}. Status: {response.status}, Body: {response.body}")

                logger.info(f"Successfully finalized managing director period {period_end}")

                finalized_status = await self.get_finalization_status(period_end)
                finalized_details = await self.get_finalization_details(period_end)
                logger.info(f"Finalization details for period {period_end}: {finalized_details}")

                results["periods_processed"].append({
                    "period_end": period_end,
                    "status": "success",
                    "wageCalculationId": finalized_details.get("wageCalculationId"),
                    "response": response.body,
                    "initial_status": initial_status,
                    "finalized_status": finalized_status,
                })

            except Exception as e:
                logger.error(f"Error processing managing director period {period_end}: {e}")
                results["success"] = False
                results["errors"].append({"period_end": period_end, "error": str(e)})

        return results

    async def _determine_periods_to_process(
        self,
        wage_period_end_date: str,
        finalization_type: Literal["CURRENT_WAGE_PERIOD_AND_CORRECTIONS", "CORRECTIONS_ONLY"],
        start_date: Optional[str] = None,
        excluded_ess_agreements: Optional[List[str]] = None,
    ) -> tuple[List[str], Optional[str]]:
        """Determine which periods need processing based on finalization type.
        
        Returns:
            Tuple of (periods_list, skip_reason)
        """
        logger.info(f"Determining periods to process for finalization type {finalization_type} and wage period end date {wage_period_end_date}")
        if finalization_type == "CORRECTIONS_ONLY":
            logger.info(f"Processing corrections for single period {wage_period_end_date}")
            return [wage_period_end_date], None

        # For regular finalization, check current period bounds
        finalization_group_id = await self.get_finalization_group_id()
        current_start_date, current_end_date = await self.get_wage_period_dates(
            self.ess_agreement, finalization_group_id, excluded_ess_agreements
        )

        if start_date and datetime.fromisoformat(start_date) < datetime.fromisoformat(current_start_date):
            start_date = None

        if datetime.fromisoformat(current_end_date) > datetime.fromisoformat(wage_period_end_date):
            skip_reason = f"Current period {current_end_date} is after requested period {wage_period_end_date}"
            logger.warning(skip_reason)
            return [], skip_reason

        periods = self._generate_monthly_periods(wage_period_end_date, start_date)
        logger.info(f"Processing {len(periods)} periods: {periods}")
        return periods, None

    async def _should_skip_period(
        self, period_end: str, finalization_type: str
    ) -> tuple[bool, Optional[str]]:
        """Check if a period should be skipped during finalization."""
        if finalization_type != "CURRENT_WAGE_PERIOD_AND_CORRECTIONS":
            return False, None

        status = await self.get_finalization_status(period_end)
        if status == "FINALIZED":
            logger.info(f"Period {period_end} already finalized, skipping")
            return True, "Already finalized"

        return False, None

    async def _create_or_retrieve_finalization(
        self,
        period_end: str,
        finalization_type: str,
        finalization_group_id: int,
        excluded_ess_agreements: Optional[List[str]] = None,
        use_individual_agreement: bool = True,
    ) -> tuple[str, str, str]:
        """Create new finalization or retrieve existing one.
        
        Args:
            period_end: End date of the wage period
            finalization_type: Type of finalization
            finalization_group_id: ID of the finalization group
            excluded_ess_agreements: List of agreements to exclude
            use_individual_agreement: If False, finalize for entire group without individual filter
        
        Returns:
            Tuple of (finalization_id, initial_status, validated_status)
        """
        initial_status = await self.get_finalization_status(period_end)
        logger.info(f"Initial status for period {period_end}: {initial_status}")

        # Try to retrieve existing validated finalization
        if initial_status == "VALIDATED":
            logger.info(f"Period {period_end} already validated, retrieving existing finalization")
            finalization_id = await self._get_existing_finalization_id(period_end, "VALIDATED")

            if finalization_id:
                return finalization_id, initial_status, initial_status

            logger.warning(
                f"Could not find existing finalization for validated period {period_end}, creating new one"
            )

        # Create new finalization - pass use_individual_agreement to proposal
        proposal = await self._get_finalization_proposal(
            period_end, finalization_type, excluded_ess_agreements, use_individual_agreement
        )

        calculation_hash = proposal.get("wageCalculationsHashCode")
        if calculation_hash is None:
            raise ValueError(f"No calculation hash code in proposal for period {period_end}")

        finalization_body = {
            "wagePeriodRange": {"endDate": period_end},
            "finalizationGroupId": finalization_group_id,
            "type": finalization_type,
            "wageCalculationsHashCode": calculation_hash,
        }

        if use_individual_agreement and self.ess_agreement:
            finalization_body["individualEssAgreement"] = self.ess_agreement
            logger.info(f"Creating finalization for individual agreement: {self.ess_agreement}")
        else:
            logger.info(f"Creating finalization for entire finalization group: {finalization_group_id}")

        if excluded_ess_agreements:
            finalization_body["excludedEssAgreement"] = excluded_ess_agreements

        create_response = await self.wfc_service.v1.completewagefinalizations.post(
            self.client, finalization_body
        )
        if create_response.status != 200:
            raise ExecutionException(f"Failed to create finalization for period {period_end}. Status: {create_response.status}")

        finalization_id = create_response.body.get("id")
        logger.info(f"Created finalization {finalization_id} for period {period_end}")

        validated_status = await self.get_finalization_status(period_end)
        logger.info(f"Status after validation: {validated_status}")

        return finalization_id, initial_status, validated_status

    async def _execute_finalization_action(
        self, finalization_id: str, period_end: str, cancel: bool = False
    ) -> str:
        """Execute finalization or cancellation action.
        
        Returns:
            Final status after action
        """
        if cancel:
            await self.wfc_service.v1.completewagefinalizations.by_complete_wage_finalization_id.delete(
                self.client, finalization_id
            )
            logger.info(f"Successfully canceled finalization for period {period_end}")
        else:
            await self.wfc_service.v1.completewagefinalizations.by_complete_wage_finalization_id.finalize.post(
                self.client, finalization_id
            )
            logger.info(f"Successfully finalized period {period_end}")

        await asyncio.sleep(1)  # Small delay to allow status update
        final_status = await self.get_finalization_status(period_end)
        logger.info(f"Final status for period {period_end}: {final_status}")
        return final_status

    async def _process_finalization_periods(
        self,
        periods: List[str],
        finalization_type: str,
        finalization_group_id: int,
        excluded_ess_agreements: Optional[List[str]] = None,
        cancel: bool = False,
        use_individual_agreement: bool = True,
    ) -> Dict:
        """Process finalization for multiple periods.
        
        Args:
            periods: List of period end dates to process
            finalization_type: Type of finalization
            finalization_group_id: ID of the finalization group
            excluded_ess_agreements: List of agreements to exclude
            cancel: If True, cancel instead of finalize
            use_individual_agreement: If False, finalize for entire group without individual filter
        
        Returns:
            Dictionary with processing results
        """
        results = {"periods_processed": [], "success": True, "errors": []}

        for period_end in periods:
            try:
                logger.info(f"Processing period ending {period_end} (type: {finalization_type})")

                # Check if period should be skipped
                should_skip, skip_reason = await self._should_skip_period(period_end, finalization_type)
                if should_skip:
                    results["periods_processed"].append({
                        "period_end": period_end,
                        "status": "skipped",
                        "reason": skip_reason,
                    })
                    continue
                # Create or retrieve finalization
                finalization_id, initial_status, validated_status = await self._create_or_retrieve_finalization(
                    period_end, finalization_type, finalization_group_id, excluded_ess_agreements, use_individual_agreement
                )
                # Execute finalization action
                finalized_status = await self._execute_finalization_action(
                    finalization_id, period_end, cancel
                )

                finalized_details = await self.get_finalization_details(period_end)
                logger.info(f"Finalization details for period {period_end}: {finalized_details}")

                results["periods_processed"].append({
                    "period_end": period_end,
                    "finalization_id": finalization_id,
                    "wageCalculationId": finalized_details.get("wageCalculationId"),
                    "status": "success",
                    "initial_status": initial_status,
                    "validated_status": validated_status,
                    "finalized_status": finalized_status,
                })
            except ExecutionException as e:
                logger.error(f"Error processing period {period_end}: {e}")
                results["success"] = False

        return results

    # Legacy method aliases for backward compatibility
    async def process_employee_corrections(
        self, wage_period_end_date: str
    ) -> Dict:
        """Process wage corrections for employee. (Legacy method - use finalize_employee_wages with finalization_type='CORRECTIONS_ONLY')"""
        return await self.finalize_employee_wages(
            wage_period_end_date=wage_period_end_date,
            finalization_type="CORRECTIONS_ONLY"
        )

    async def process_group_corrections(
        self,
        wage_period_end_date: str,
        excluded_ess_agreements: Optional[List[str]] = None,
    ) -> Dict:
        """
        Process wage corrections for a finalization group.
        (Legacy method - use finalize_group_wages with finalization_type='CORRECTIONS_ONLY')
        """
        return await self.finalize_group_wages(
            wage_period_end_date=wage_period_end_date,
            finalization_type="CORRECTIONS_ONLY",
            excluded_ess_agreements=excluded_ess_agreements
        )

    async def process_managing_director_corrections(
        self, wage_period_end_date: str
    ) -> Dict:
        """
        Process wage corrections for managing director.
        (Legacy method - use finalize_managing_director_wages with finalization_type='CORRECTIONS_ONLY')
        """
        return await self.finalize_managing_director_wages(
            wage_period_end_date=wage_period_end_date,
            finalization_type="CORRECTIONS_ONLY"
        )

    async def get_wage_determination_events(self, company_ess_reference: str) -> List[Dict]:
        """Get wage determination events for a company."""
        logger.info(f"Fetching wage determination events for company {company_ess_reference}")
        response = await self.wd_service.test_support.events.publicevents.get(self.client, max_amount_of_results=15)
        body = response.body
        logger.debug(f"Retrieved {body} public events")
        events: List[Dict] = []
        for event in body:
            try:
                payload = decode_payload(event['payload'])
            except ValueError as e:
                logger.warning(f"Failed to decode payload, attempting to parse as JSON: {str(e)}")
                payload = convert_payload_to_dict(event['payload'])

            logger.info(f"Decoded payload for event {event['id']}: {payload}")
            logger.debug(f"Got companyEssReference: {payload.get('companyEssReference')}") 
            if payload.get('companyEssReference') == company_ess_reference:
                events.append(payload)
        return events
