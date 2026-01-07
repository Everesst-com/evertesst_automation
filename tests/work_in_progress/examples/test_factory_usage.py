"""
Example test file demonstrating various ways to use BuilderFactory in tests.

This file shows common patterns and use cases for the factory.
"""

import pytest
import asyncio
from src.data.builders.factory import BuilderFactory
from src.utils.date_helpers import get_date


@pytest.fixture
async def factory(client):
    """Create a factory with shared configuration."""
    return BuilderFactory(
        client=client,
        global_start_date="2024-01-01",
        global_end_date="2024-12-31",
        finalization_group="FG_1",
    )


@pytest.fixture
async def idempotent_factory(client):
    """Create a factory with skip_if_exists enabled for development/debugging."""
    return BuilderFactory(
        client=client,
        global_start_date="2024-01-01",
        global_end_date="2024-12-31",
        finalization_group="FG_1",
        skip_if_exists=True,
    )


class TestBasicFactoryUsage:
    """Examples of basic factory usage."""

    async def test_create_full_setup_minimal(self, factory):
        """Create a complete setup with minimal configuration."""
        # Creates: company + person + employee agreement + wage validation
        result = await factory.create_full_setup(
            company_ess_reference="COMP-TEST01",
            person_ess_reference="PERS-TEST01",
        )

        assert result["company"]["company_ess_reference"]
        assert result["person"]["person_ess_reference"]
        assert result["agreement"]["agreement_ess_reference"]
        assert result["wage_validation"]["valid"]  # Auto-validated

    async def test_create_full_setup_white_collar(self, factory):
        """Create white collar employee with specific wage."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-WC01",
            person_ess_reference="PERS-WC01",
            nature_of_work="WHITE_COLLAR",
            full_time_basic_wage=3500.0,
            with_partner=True,
        )

        assert result["agreement"]["nature_of_work"] == "WHITE_COLLAR"
        assert result["wage_validation"]["valid"]

    async def test_create_full_setup_blue_collar(self, factory):
        """Create blue collar employee with hourly wage."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-BC01",
            person_ess_reference="PERS-BC01",
            nature_of_work="BLUE_COLLAR",
            full_time_basic_wage=18.50,  # Hourly rate
        )

        assert result["agreement"]["nature_of_work"] == "BLUE_COLLAR"

    async def test_create_managing_director(self, factory):
        """Create managing director with company car."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-MD01",
            person_ess_reference="PERS-MD01",
            agreement_type="managing_director",
            full_time_basic_wage=6000.0,
            with_company_car=True,
            fuel_type="DIESEL",
        )

        assert result["agreement"]["agreement_type"] == "managing_director"
        assert result["company_car"] is not None

    async def test_create_student_employee(self, factory):
        """Create student employee for summer job."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-STUDENT01",
            person_ess_reference="PERS-STUDENT01",
            nature_of_work="WHITE_COLLAR",
            is_student=True,
        )

        assert result["agreement"]["is_student"] is True

    async def test_create_flexi_employee(self, factory):
        """Create flexi employee."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-FLEXI01",
            person_ess_reference="PERS-FLEXI01",
            is_flexi=True,
        )

        assert result["agreement"]["is_flexi"] is True

    async def test_create_with_company_car(self, factory):
        """Create employee with company car from start."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-CAR01",
            person_ess_reference="PERS-CAR01",
            with_company_car=True,
            company_car_ess_reference="CAR-CUSTOM-01",
            fuel_type="ELECTRIC",
        )

        assert result["company_car"]["company_car_ess_reference"] == "CAR-CUSTOM-01"

    async def test_create_youth_employee(self, factory):
        """Create youth employee."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-YOUTH01",
            person_ess_reference="PERS-YOUTH01",
            age_category="youth",
        )

        # Youth employees may have specific wage rules
        assert result["wage_validation"]["valid"]

    async def test_create_senior_employee(self, factory):
        """Create senior employee."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-SENIOR01",
            person_ess_reference="PERS-SENIOR01",
            age_category="senior",
        )

        assert result["wage_validation"]["valid"]


class TestStepByStepBuilding:
    """Examples of building resources step by step."""

    async def test_build_company_person_agreement_separately(self, factory):
        """Build each component separately with full control."""
        # 1. Create company
        company = await factory.build_and_track_company(
            company_ess_reference="COMP-STEP01"
        )

        # 2. Create person
        person = await factory.build_and_track_person(
            company_ess_reference="COMP-STEP01",
            person_ess_reference="PERS-STEP01",
            with_partner=True,
        )

        # 3. Create agreement
        agreement = await factory.build_and_track_agreement(
            person_ess_reference="PERS-STEP01",
            company_ess_reference="COMP-STEP01",
            nature_of_work="WHITE_COLLAR",
            full_time_basic_wage=3200.0,
        )

        # 4. Validate wages manually
        validation = await factory.validate_wage_results(
            agreement_ess_reference=agreement["agreement_ess_reference"],
        )

        assert validation["valid"]

    async def test_create_multiple_employees_same_company(self, factory):
        """Create multiple employees for same company."""
        company = await factory.build_and_track_company(
            company_ess_reference="COMP-MULTI01"
        )

        # Employee 1 - White collar
        person1 = await factory.build_and_track_person(
            company_ess_reference="COMP-MULTI01",
            person_ess_reference="PERS-MULTI01",
        )
        agreement1 = await factory.build_and_track_agreement(
            person_ess_reference="PERS-MULTI01",
            company_ess_reference="COMP-MULTI01",
            nature_of_work="WHITE_COLLAR",
            full_time_basic_wage=3500.0,
        )

        # Employee 2 - Blue collar
        person2 = await factory.build_and_track_person(
            company_ess_reference="COMP-MULTI01",
            person_ess_reference="PERS-MULTI02",
        )
        agreement2 = await factory.build_and_track_agreement(
            person_ess_reference="PERS-MULTI02",
            company_ess_reference="COMP-MULTI01",
            nature_of_work="BLUE_COLLAR",
            full_time_basic_wage=19.50,
        )

        # Employee 3 - Managing director
        person3 = await factory.build_and_track_person(
            company_ess_reference="COMP-MULTI01",
            person_ess_reference="PERS-MULTI03",
        )
        agreement3 = await factory.build_and_track_agreement(
            person_ess_reference="PERS-MULTI03",
            company_ess_reference="COMP-MULTI01",
            agreement_type="managing_director",
            full_time_basic_wage=7000.0,
        )

        # Verify all three agreements
        all_agreements = factory.get_all_created("agreements")
        assert len(all_agreements) == 3


class TestMultipleAgreements:
    """Examples of creating multiple agreements for the same person."""

    async def test_sequential_fixed_term_contracts(self, factory):
        """Create multiple sequential fixed-term contracts."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-SEQ01",
            person_ess_reference="PERS-SEQ01",
        )

        person_ref = result["person"]["person_ess_reference"]
        ess_agreement = result["agreement"]["ess_agreement"]

        # First 6-month contract
        agreement1 = await factory.build_and_track_agreement(
            person_ess_reference=person_ref,
            company_ess_reference="COMP-SEQ01",
            ess_agreement=ess_agreement,
            agreement_sequence=1,
            start_date="2024-07-01",
            end_date="2024-12-31",
            termination_reason="END_OF_EMPLOYMENT_DEFINED_PERIOD",
        )

        # Second 6-month contract (renewal)
        agreement2 = await factory.build_and_track_agreement(
            person_ess_reference=person_ref,
            company_ess_reference="COMP-SEQ01",
            ess_agreement=ess_agreement,
            agreement_sequence=2,
            start_date="2025-01-01",
            end_date="2025-06-30",
            termination_reason="END_OF_EMPLOYMENT_DEFINED_PERIOD",
        )

        # Permanent contract
        agreement3 = await factory.build_and_track_agreement(
            person_ess_reference=person_ref,
            company_ess_reference="COMP-SEQ01",
            ess_agreement=ess_agreement,
            agreement_sequence=3,
            start_date="2025-07-01",
            end_date="",
            generate_end_date=False,
        )

        assert agreement1["agreement_ess_reference"].endswith("-1")
        assert agreement2["agreement_ess_reference"].endswith("-2")
        assert agreement3["agreement_ess_reference"].endswith("-3")
        assert agreement3["end_date"] == ""

    async def test_agreement_with_early_termination(self, factory):
        """Create agreement with early termination."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-TERM01",
            person_ess_reference="PERS-TERM01",
        )

        person_ref = result["person"]["person_ess_reference"]
        ess_agreement = result["agreement"]["ess_agreement"]

        # Contract terminated early
        terminated_agreement = await factory.build_and_track_agreement(
            person_ess_reference=person_ref,
            company_ess_reference="COMP-TERM01",
            ess_agreement=ess_agreement,
            agreement_sequence=1,
            start_date="2024-07-01",
            end_date="2024-09-15",  # Terminated mid-contract
            termination_reason="DISMISSAL_EMPLOYER",
        )

        assert terminated_agreement["termination_reason"] == "DISMISSAL_EMPLOYER"


class TestPerformancesAndWorkingTimes:
    """Examples of performances and working times."""

    async def test_add_basic_performances(self, factory):
        """Add basic work performances."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-PERF01",
            person_ess_reference="PERS-PERF01",
        )

        perf_result = await factory.build_and_track_performances(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
            performances=[
                {
                    "start_date": "2024-01-01",
                    "end_date": "2024-01-31",
                    "code": "0001",  # Normal work
                    "hours": 8.0,
                },
            ],
            skip_weekends=True,
        )

        assert perf_result["total_days"] > 0

    async def test_add_vacation_performances(self, factory):
        """Add vacation performances."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-VAC01",
            person_ess_reference="PERS-VAC01",
        )

        agreement_ref = result["agreement"]["agreement_ess_reference"]

        # Regular work in January
        await factory.build_and_track_performances(
            agreement_ess_reference=agreement_ref,
            performances=[
                {
                    "start_date": "2024-01-01",
                    "end_date": "2024-01-31",
                    "code": "0001",
                    "hours": 8.0,
                },
            ],
            skip_weekends=True,
        )

        # Vacation in February
        await factory.build_and_track_performances(
            agreement_ess_reference=agreement_ref,
            performances=[
                {
                    "start_date": "2024-02-01",
                    "end_date": "2024-02-07",
                    "code": "0462",  # Vacation
                },
            ],
            skip_weekends=True,
        )

        # Verify both performance periods created
        all_performances = factory.get_all_created("performances")
        assert len(all_performances) == 2

    async def test_add_illness_performances(self, factory):
        """Add illness/absence performances."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-ILL01",
            person_ess_reference="PERS-ILL01",
        )

        perf_builder = factory.create_performances(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
        )

        # Regular work
        perf_builder.add_performance(
            start_date="2024-01-01",
            end_date="2024-01-15",
            code="0001",
            hours=8.0,
        )

        # Illness period
        perf_builder.add_performance(
            start_date="2024-01-16",
            end_date="2024-01-22",
            code="0050",  # Illness
        )

        # Back to work
        perf_builder.add_performance(
            start_date="2024-01-23",
            end_date="2024-01-31",
            code="0001",
            hours=8.0,
        )

        result = await perf_builder.build()
        assert result["total_days"] > 0

    async def test_add_fulltime_working_times(self, factory):
        """Add full-time working schedule."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-WT01",
            person_ess_reference="PERS-WT01",
        )

        wt_result = await factory.build_and_track_working_times(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
            hours_per_day={1: 8.0, 2: 8.0, 3: 8.0, 4: 8.0, 5: 8.0},
            denominator=40.0,
        )

        assert wt_result["total_periods"] == 1

    async def test_add_parttime_working_times(self, factory):
        """Add part-time working schedule."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-PT01",
            person_ess_reference="PERS-PT01",
        )

        # 60% part-time (3 days, 24h/week)
        wt_result = await factory.build_and_track_working_times(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
            hours_per_day={1: 8.0, 2: 8.0, 3: 8.0, 4: None, 5: None},
            denominator=40.0,
        )

        assert wt_result["total_periods"] == 1

    async def test_add_changing_working_times(self, factory):
        """Add working schedule that changes over time."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-CHG01",
            person_ess_reference="PERS-CHG01",
        )

        wt_builder = factory.create_working_times(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"]
        )

        # Full-time first 6 months
        wt_builder.add_simple_weekly_schedule(
            start_date="2024-01-01",
            end_date="2024-06-30",
            hours_per_day={1: 8.0, 2: 8.0, 3: 8.0, 4: 8.0, 5: 8.0},
            denominator=40.0,
        )

        # Part-time next 6 months
        wt_builder.add_simple_weekly_schedule(
            start_date="2024-07-01",
            end_date="2024-12-31",
            hours_per_day={1: 6.0, 2: 6.0, 3: 6.0, 4: 6.0},
            denominator=24.0,
        )

        result = await wt_builder.build()
        assert result["total_periods"] == 2

    async def test_add_complex_working_times(self, factory):
        """Add complex working schedule with career breaks."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-CWT01",
            person_ess_reference="PERS-CWT01",
        )

        wt_builder = factory.create_working_times(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"]
        )

        # Week with parental leave on Wednesday
        wt_builder.add_working_time(
            start_date="2024-03-01",
            end_date="2024-03-31",
            days=[
                {"dayNumber": 1, "employmentHours": 8},
                {"dayNumber": 2, "employmentHours": 8},
                {
                    "dayNumber": 3,
                    "employmentHours": 8,
                    "careerBreaks": [
                        {"type": "PART_TIME_PARENTAL_LEAVE", "hours": 8}
                    ],
                },
                {"dayNumber": 4, "employmentHours": 8},
                {"dayNumber": 5, "employmentHours": 8},
                {"dayNumber": 6},
                {"dayNumber": 7},
            ],
            denominator=40.0,
        )

        result = await wt_builder.build()
        assert result["total_periods"] == 1


class TestWageWorkflowUsage:
    """Examples of using wage workflow."""

    async def test_basic_wage_validation(self, factory):
        """Validate wages after setup."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-VAL01",
            person_ess_reference="PERS-VAL01",
            validate_wages=False,
        )

        # Manual validation
        validation = await factory.validate_wage_results(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
            wage_validation_end_date=get_date(month=2, day=28),
        )

        assert validation["valid"]
        assert validation["total_calculations"] > 0
        assert validation["finalization_status"] == "NOT_VALIDATED"

    async def test_wait_for_new_wage_calculation(self, factory):
        """Wait for new wage calculation after making changes."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-WAIT01",
            person_ess_reference="PERS-WAIT01",
        )

        from src.utils.date_helpers import convert_to_datetime

        triggered_at = convert_to_datetime(
            result["wage_validation"]["results"][0]["creationTime"]
        )

        # Add performances to trigger new calculation
        await factory.build_and_track_performances(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
            performances=[
                {
                    "start_date": get_date(month=3, day=1),
                    "end_date": get_date(month=3, day=7),
                    "code": "0462",
                },
            ],
            skip_weekends=True,
        )

        await asyncio.sleep(2)

        # Wait for new calculation
        wage_workflow = factory.get_wage_workflow()
        new_results = await wage_workflow.wait_for_new_calculation(
            wage_period_end_date=get_date(month=3, day=31),
            triggered_at=triggered_at,
            timeout_seconds=60,
        )

        assert new_results is not None
        assert len(new_results) > 0

    async def test_get_wage_calculation_details(self, factory):
        """Get detailed wage calculation information."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-DET01",
            person_ess_reference="PERS-DET01",
        )

        wage_workflow = factory.get_wage_workflow()

        # Get calculation ID from validation
        calc_id = result["wage_validation"]["results"][0]["wageCalculationId"]

        # Get detailed breakdown
        details = await wage_workflow.get_wage_calculation_details(calc_id)

        assert details["wageCalculationId"] == calc_id
        assert "wageResultElements" in details

    async def test_get_wage_element_details(self, factory):
        """Get specific wage element details."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-ELEM01",
            person_ess_reference="PERS-ELEM01",
        )

        from src.utils.json_helpers import find_object_by_key_value

        wage_workflow = factory.get_wage_workflow()
        calc_id = result["wage_validation"]["results"][0]["wageCalculationId"]

        # Get calculation details
        details = await wage_workflow.get_wage_calculation_details(calc_id)

        # Find basic wage element
        basic_wage = find_object_by_key_value(details, "wageCode", "0100")
        if basic_wage:
            element_id = basic_wage["wageResultElementId"]

            # Get detailed element info
            element_details = await wage_workflow.get_wage_calculation_element_details(
                calc_id, element_id
            )

            assert element_details is not None

    async def test_finalize_single_period(self, factory):
        """Finalize wages for a single period."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-FIN01",
            person_ess_reference="PERS-FIN01",
        )

        wage_workflow = factory.get_wage_workflow()

        finalization = await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=1, day=31),
            start_date=get_date(month=1, day=1),
        )

        assert finalization["success"]
        assert len(finalization["periods_processed"]) == 1
        assert finalization["periods_processed"][0]["finalized_status"] == "FINALIZED"

    async def test_finalize_multiple_periods(self, factory):
        """Finalize wages for multiple periods at once."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-MULTI-FIN01",
            person_ess_reference="PERS-MULTI-FIN01",
        )

        wage_workflow = factory.get_wage_workflow()

        # Finalize first 3 months
        finalization = await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=3, day=31),
            start_date=get_date(month=1, day=1),
        )

        assert finalization["success"]
        assert len(finalization["periods_processed"]) == 3

    async def test_process_wage_corrections(self, factory):
        """Process wage corrections after finalization."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-CORR01",
            person_ess_reference="PERS-CORR01",
        )

        wage_workflow = factory.get_wage_workflow()

        # Finalize January
        await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=1, day=31),
            start_date=get_date(month=1, day=1),
        )

        # Make retroactive change
        await factory.update_agreement_basic_wages(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
            full_time_basic_wage=3800.0,
            start_date="2024-01-01",
        )

        # Process corrections
        corrections = await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=1, day=31),
            finalization_type="CORRECTIONS_ONLY",
        )

        assert corrections["success"]

    async def test_cancel_wage_validation(self, factory):
        """Cancel a wage validation."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-CANCEL01",
            person_ess_reference="PERS-CANCEL01",
        )

        wage_workflow = factory.get_wage_workflow()

        # Validate and then cancel
        cancellation = await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=1, day=31),
            start_date=get_date(month=1, day=1),
            cancel=True,
        )

        assert cancellation["success"]
        # Status should be back to NOT_VALIDATED
        for period in cancellation["periods_processed"]:
            assert period["finalized_status"] == "NOT_VALIDATED"

    async def test_finalize_group_wages(self, factory):
        """Finalize wages for entire finalization group."""
        company_ref = "COMP-GROUP01"

        # Create multiple employees
        await factory.create_full_setup(
            company_ess_reference=company_ref,
            person_ess_reference="PERS-GROUP01",
        )

        await factory.create_full_setup(
            company_ess_reference=company_ref,
            person_ess_reference="PERS-GROUP02",
        )

        await factory.create_full_setup(
            company_ess_reference=company_ref,
            person_ess_reference="PERS-GROUP03",
        )

        # Finalize for entire group
        wage_workflow = factory.get_wage_workflow(company_ess_reference=company_ref)

        finalization = await wage_workflow.finalize_group_wages(
            wage_period_end_date=get_date(month=1, day=31),
            start_date=get_date(month=1, day=1),
        )

        assert finalization["success"]

    async def test_finalize_group_with_exclusions(self, factory):
        """Finalize group wages excluding specific agreements."""
        company_ref = "COMP-EXCL01"

        setup1 = await factory.create_full_setup(
            company_ess_reference=company_ref,
            person_ess_reference="PERS-EXCL01",
        )

        setup2 = await factory.create_full_setup(
            company_ess_reference=company_ref,
            person_ess_reference="PERS-EXCL02",
        )

        setup3 = await factory.create_full_setup(
            company_ess_reference=company_ref,
            person_ess_reference="PERS-EXCL03",
        )

        # Finalize group excluding one employee
        wage_workflow = factory.get_wage_workflow(company_ess_reference=company_ref)

        finalization = await wage_workflow.finalize_group_wages(
            wage_period_end_date=get_date(month=1, day=31),
            start_date=get_date(month=1, day=1),
            excluded_ess_agreements=[setup3["agreement"]["ess_agreement"]],
        )

        assert finalization["success"]

        # Verify excluded employee is still NOT_VALIDATED
        workflow3 = factory.get_wage_workflow(
            agreement_ess_reference=setup3["agreement"]["agreement_ess_reference"]
        )
        validation = await workflow3.validate_wage_results(
            wage_period_end_date=get_date(month=1, day=31)
        )
        assert validation["finalization_status"] == "NOT_VALIDATED"

    async def test_finalize_managing_director(self, factory):
        """Finalize managing director wages (different process)."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-MD-FIN01",
            person_ess_reference="PERS-MD-FIN01",
            agreement_type="managing_director",
        )

        wage_workflow = factory.get_wage_workflow()

        finalization = await wage_workflow.finalize_managing_director_wages(
            wage_period_end_date=get_date(month=1, day=31),
            start_date=get_date(month=1, day=1),
        )

        assert finalization["success"]


class TestEventsWorkflowUsage:
    """Examples of using events workflow."""

    async def test_get_wage_calculation_events(self, factory):
        """Get wage calculation events."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-EVENT01",
            person_ess_reference="PERS-EVENT01",
        )

        events_workflow = factory.get_events_workflow()
        calc_id = result["wage_validation"]["results"][0]["wageCalculationId"]

        events = await events_workflow.get_wage_calculation_public_events(
            wage_calculation_id=calc_id,
            event_type="WageCalculationCalculatedPublicEvent",
        )

        assert len(events) > 0

    async def test_get_finalized_wage_events(self, factory):
        """Get events after wage finalization."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-EVENT02",
            person_ess_reference="PERS-EVENT02",
        )

        # Finalize wages
        wage_workflow = factory.get_wage_workflow()
        await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=1, day=31),
            start_date=get_date(month=1, day=1),
        )

        await asyncio.sleep(3)

        # Get finalization events
        events_workflow = factory.get_events_workflow()
        calc_id = result["wage_validation"]["results"][0]["wageCalculationId"]

        events = await events_workflow.get_wage_calculation_public_events(
            wage_calculation_id=calc_id,
            event_type="WageCalculationFinalizedPublicEvent",
        )

        assert len(events) > 0

    async def test_get_employer_social_security_events(self, factory):
        """Get employer social security events."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-ESS-EVENT01",
            person_ess_reference="PERS-ESS-EVENT01",
        )

        # Finalize wages to generate events
        wage_workflow = factory.get_wage_workflow()
        await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=1, day=31),
            start_date=get_date(month=1, day=1),
        )

        await asyncio.sleep(3)

        # Get ESS events
        events_workflow = factory.get_events_workflow()
        events = await events_workflow.get_employer_social_security_public_events()

        assert len(events) > 0


class TestCompanyCar:
    """Examples of company car management."""

    async def test_create_car_with_setup(self, factory):
        """Create company car with employee setup."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-CAR01",
            person_ess_reference="PERS-CAR01",
            with_company_car=True,
            fuel_type="ELECTRIC",
        )

        assert result["company_car"] is not None

    async def test_add_car_later(self, factory):
        """Add company car after employee setup."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-CAR02",
            person_ess_reference="PERS-CAR02",
        )

        # Add car after 3 months
        car_result = await factory.build_and_track_company_car(
            company_ess_reference="COMP-CAR02",
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
            fuel_type="HYBRID",
            carbon_dioxide=45,
            catalog_value=35000.0,
            start_date=get_date(month=4, day=1),
        )

        assert car_result["company_car_ess_reference"]

    async def test_create_multiple_cars_for_company(self, factory):
        """Create company car pool."""
        company_ref = "COMP-POOL01"

        company = await factory.build_and_track_company(
            company_ess_reference=company_ref
        )

        # Create car builder for pool cars
        car1 = factory.create_company_car(
            company_ess_reference=company_ref,
            company_car_ess_reference="POOL-CAR-01",
            fuel_type="ELECTRIC",
            pool_car=True,
        )
        result1 = await car1.build()

        car2 = factory.create_company_car(
            company_ess_reference=company_ref,
            company_car_ess_reference="POOL-CAR-02",
            fuel_type="DIESEL",
            pool_car=True,
        )
        result2 = await car2.build()

        assert result1["company_car_ess_reference"] == "POOL-CAR-01"
        assert result2["company_car_ess_reference"] == "POOL-CAR-02"


class TestResourceTracking:
    """Examples of resource tracking."""

    async def test_track_and_retrieve_resources(self, factory):
        """Track resources and retrieve them."""
        await factory.build_and_track_company(company_ess_reference="COMP-TRACK01")
        await factory.build_and_track_person(
            company_ess_reference="COMP-TRACK01",
            person_ess_reference="PERS-TRACK01",
        )
        await factory.build_and_track_agreement(
            person_ess_reference="PERS-TRACK01",
            company_ess_reference="COMP-TRACK01",
        )

        # Get last created
        last_company = factory.get_last_created("companies")
        last_person = factory.get_last_created("persons")
        last_agreement = factory.get_last_created("agreements")

        assert last_company["company_ess_reference"] == "COMP-TRACK01"
        assert last_person["person_ess_reference"] == "PERS-TRACK01"

    async def test_get_all_resources(self, factory):
        """Get all created resources of a type."""
        # Create multiple companies
        for i in range(3):
            await factory.build_and_track_company(
                company_ess_reference=f"COMP-ALL{i:02d}"
            )

        all_companies = factory.get_all_created("companies")
        assert len(all_companies) == 3

    async def test_clear_tracking(self, factory):
        """Clear resource tracking."""
        await factory.build_and_track_company(company_ess_reference="COMP-CLEAR01")

        assert len(factory.get_all_created("companies")) == 1

        factory.clear_tracking()

        assert len(factory.get_all_created("companies")) == 0


class TestUpdatingExistingResources:
    """Examples of updating existing resources."""

    async def test_update_basic_wages(self, factory):
        """Update basic wages (e.g., annual raise)."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-UPDATE01",
            person_ess_reference="PERS-UPDATE01",
            full_time_basic_wage=3000.0,
        )

        # Give raise after 1 year
        await factory.update_agreement_basic_wages(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
            full_time_basic_wage=3200.0,
            start_date=get_date(month=1, day=1, years=1),
        )

    async def test_update_imposed_wage_elements(self, factory):
        """Update imposed gross wage elements."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-IMP-UPDATE01",
            person_ess_reference="PERS-IMP-UPDATE01",
        )

        # Add meal vouchers mid-year
        await factory.update_agreement_imposed_gross_wage_elements(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
            imposed_wage_elements=[
                {
                    "code": "0830",
                    "period": {"startDate": get_date(month=7, day=1), "endDate": ""},
                    "baseAmount": 8.0,
                }
            ],
            overwrite=False,
        )

    async def test_add_involuntary_part_time(self, factory):
        """Add involuntary part-time status."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-IPT01",
            person_ess_reference="PERS-IPT01",
        )

        # Add IPT status
        await factory.update_person_involuntary_part_times(
            person_ess_reference=result["person"]["person_ess_reference"],
            involuntary_part_times=[
                {
                    "code": "WITH_GUARANTEED_INCOME_BENEFIT",
                    "period": {
                        "startDate": get_date(month=7, day=1),
                        "endDate": get_date(month=12, day=31),
                    },
                }
            ],
        )

    async def test_add_progressive_work_resumption(self, factory):
        """Add progressive work resumption permission."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-PWR01",
            person_ess_reference="PERS-PWR01",
        )

        # Add PWR permission
        await factory.update_person_progressive_work_resumption_permissions(
            person_ess_reference=result["person"]["person_ess_reference"],
            progressive_work_resumption_permissions=[
                {
                    "period": {
                        "startDate": get_date(month=3, day=1),
                        "endDate": get_date(month=3, day=31),
                    }
                }
            ],
        )


class TestIdempotentBuilding:
    """Examples of idempotent test execution."""

    async def test_idempotent_full_setup(self, idempotent_factory):
        """Run same setup multiple times safely."""
        # First run
        result1 = await idempotent_factory.create_full_setup(
            company_ess_reference="COMP-IDEM01",
            person_ess_reference="PERS-IDEM01",
        )

        # Second run - should skip existing
        result2 = await idempotent_factory.create_full_setup(
            company_ess_reference="COMP-IDEM01",
            person_ess_reference="PERS-IDEM01",
        )

        # Both return same references
        assert result1["company"]["company_ess_reference"] == result2["company"]["company_ess_reference"]


class TestCompleteRealWorldScenarios:
    """Complete real-world test scenarios."""

    async def test_employee_full_lifecycle(self, factory):
        """Complete employee lifecycle from hire to termination."""
        # 1. Hire employee
        result = await factory.create_full_setup(
            company_ess_reference="COMP-LIFE01",
            person_ess_reference="PERS-LIFE01",
            nature_of_work="WHITE_COLLAR",
            full_time_basic_wage=3000.0,
        )

        # 2. First month work
        await factory.build_and_track_performances(
            performances=[
                {
                    "start_date": "2024-01-01",
                    "end_date": "2024-01-31",
                    "code": "0001",
                    "hours": 8.0,
                }
            ],
            skip_weekends=True,
        )

        # 3. Finalize first month
        wage_workflow = factory.get_wage_workflow()
        await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=1, day=31),
            start_date=get_date(month=1, day=1),
        )

        # 4. Take vacation in February
        await factory.build_and_track_performances(
            performances=[
                {
                    "start_date": "2024-02-01",
                    "end_date": "2024-02-07",
                    "code": "0462",
                }
            ],
            skip_weekends=True,
        )

        # 5. Get raise in March
        await factory.update_agreement_basic_wages(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
            full_time_basic_wage=3200.0,
            start_date="2024-03-01",
        )

        # 6. Get company car in April
        await factory.build_and_track_company_car(
            company_ess_reference="COMP-LIFE01",
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
            fuel_type="HYBRID",
            start_date="2024-04-01",
        )

        # 7. Finalize full quarter
        await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=3, day=31),
            start_date=get_date(month=1, day=1),
        )

        # Verify everything was created
        all_performances = factory.get_all_created("performances")
        all_cars = factory.get_all_created("company_cars")
        assert len(all_performances) == 2
        assert len(all_cars) == 1

    async def test_multi_employee_company_setup(self, factory):
        """Setup company with multiple employee types."""
        company_ref = "COMP-MULTI-SETUP01"

        # Create company
        await factory.build_and_track_company(company_ess_reference=company_ref)

        # CEO - Managing Director
        ceo = await factory.create_full_setup(
            company_ess_reference=company_ref,
            person_ess_reference="PERS-CEO01",
            agreement_type="managing_director",
            full_time_basic_wage=8000.0,
            with_company_car=True,
            fuel_type="DIESEL",
        )

        # Manager - White Collar
        manager = await factory.create_full_setup(
            company_ess_reference=company_ref,
            person_ess_reference="PERS-MGR01",
            nature_of_work="WHITE_COLLAR",
            full_time_basic_wage=4500.0,
            with_company_car=True,
            fuel_type="HYBRID",
        )

        # Employee - White Collar
        employee = await factory.create_full_setup(
            company_ess_reference=company_ref,
            person_ess_reference="PERS-EMP01",
            nature_of_work="WHITE_COLLAR",
            full_time_basic_wage=3200.0,
        )

        # Worker - Blue Collar
        worker = await factory.create_full_setup(
            company_ess_reference=company_ref,
            person_ess_reference="PERS-WORK01",
            nature_of_work="BLUE_COLLAR",
            full_time_basic_wage=18.50,
        )

        # Part-timer
        parttimer = await factory.create_full_setup(
            company_ess_reference=company_ref,
            person_ess_reference="PERS-PT01",
            nature_of_work="WHITE_COLLAR",
            full_time_basic_wage=2800.0,
        )

        # Add part-time schedule
        await factory.build_and_track_working_times(
            agreement_ess_reference=parttimer["agreement"]["agreement_ess_reference"],
            hours_per_day={1: 8.0, 2: 8.0, 3: 8.0},
            denominator=24.0,
        )

        # Verify all created
        all_agreements = factory.get_all_created("agreements")
        assert len(all_agreements) == 5

    async def test_wage_correction_workflow(self, factory):
        """Complete wage correction scenario."""
        result = await factory.create_full_setup(
            company_ess_reference="COMP-CORR-WF01",
            person_ess_reference="PERS-CORR-WF01",
            full_time_basic_wage=3000.0,
        )

        wage_workflow = factory.get_wage_workflow()

        # Finalize Q1
        await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=3, day=31),
            start_date=get_date(month=1, day=1),
        )

        # Discover wage was wrong - should have been 3200
        await factory.update_agreement_basic_wages(
            agreement_ess_reference=result["agreement"]["agreement_ess_reference"],
            full_time_basic_wage=3200.0,
            start_date="2024-01-01",  # Retroactive
        )

        # Add missed vacation days
        await factory.build_and_track_performances(
            performances=[
                {
                    "start_date": "2024-02-15",
                    "end_date": "2024-02-16",
                    "code": "0462",
                }
            ],
            skip_weekends=True,
        )

        await asyncio.sleep(2)

        # Process corrections for all affected periods
        jan_corr = await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=1, day=31),
            finalization_type="CORRECTIONS_ONLY",
        )

        feb_corr = await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=2, day=29),
            finalization_type="CORRECTIONS_ONLY",
        )

        mar_corr = await wage_workflow.finalize_employee_wages(
            wage_period_end_date=get_date(month=3, day=31),
            finalization_type="CORRECTIONS_ONLY",
        )

        assert jan_corr["success"]
        assert feb_corr["success"]
        assert mar_corr["success"]
