import asyncio
import pytest
import secrets

from resources.utils.date_helpers import get_date, convert_to_datetime
from resources.utils.json_helpers import find_object_by_key_value
from resources.helpers import fake
from libraries.factory import BuilderFactory
from resources.actions.events import EventsWorkflow
from resources.services.employer_employee_service import service as EmployerEmployeeService

# Constants
FULL_TIME_WAGE = 2500.0
NATURE_OF_WORK = "WHITE_COLLAR"
FINALIZATION_GROUP = "FG_1"


async def _create_base_setup(client, random_hash, transferred_employer_target_group_deductions=None):
    """Create a common base setup for all tests."""
    start_date = get_date(month=1, day=1)
    initial_wage_period_end_date = get_date(months=2, day=31)
    
    factory = BuilderFactory(
        client=client,
        finalization_group=FINALIZATION_GROUP,
        global_start_date=start_date,
        global_end_date="",
        skip_if_exists=True,
    )
    
    setup = await factory.create_full_setup(
        company_ess_reference=f"essd{random_hash}",
        person_ess_reference=f"wessd{random_hash}",
        agreement_type="employee",
        full_time_basic_wage=FULL_TIME_WAGE,
        nature_of_work=NATURE_OF_WORK,
        wage_validation_end_date=initial_wage_period_end_date,
        transferred_employer_target_group_deductions=transferred_employer_target_group_deductions,
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"
    
    return factory, setup, start_date


async def _validate_and_finalize_wages(wage_workflow, wage_period_end_date, start_date, triggered_at, expected_fraction=None):
    """Validate wage calculations and finalize for Q1."""
    new_results = await wage_workflow.wait_for_new_calculation(
        wage_period_end_date=wage_period_end_date,
        triggered_at=triggered_at,
        timeout_seconds=60,
    )
    assert new_results is not None

    validation = await wage_workflow.validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )
    assert validation["valid"]
    assert validation["finalization_status"] == "NOT_VALIDATED"
    
    if expected_fraction:
        for result in new_results:
            calc_id = result.get("wageCalculationId")
            wage_details = await wage_workflow.get_wage_calculation_details(calc_id)
            wage_element_id = find_object_by_key_value(wage_details, "wageCode", "0100").get("wageResultElementId")
            wage_element_details = await wage_workflow.get_wage_calculation_element_details(
                calc_id, wage_element_id
            )
            employment_fraction = find_object_by_key_value(wage_element_details, "identifier", "employmentFraction")
            assert employment_fraction["value"] == expected_fraction
    
    # Finalize February and Q1
    finalization_result = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=get_date(month=2, day=31),
        start_date=start_date,
    )
    assert finalization_result["success"]
    
    finalize_quarter = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=get_date(month=3, day=31),
        start_date=start_date,
    )
    assert finalize_quarter["success"]


async def _verify_events(client):
    """Verify that employer social security events were generated."""
    event_workflow = EventsWorkflow(client=client)
    events = await event_workflow.get_employer_social_security_public_events()
    # TODO: Improve verification by checking specific events
    assert len(events) > 0


@pytest.mark.asyncio
async def test_mu_global_fulltime_to_parttime_march(client):
    """Test employee transition from full-time to part-time in March with target group deduction."""
    random_hash = secrets.token_hex(2)
    factory, setup, start_date = await _create_base_setup(client, random_hash)
    
    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]
    triggered_at = convert_to_datetime(setup["wage_validation"]["results"][0]["creationTime"])

    # Add part-time schedule starting March
    wt_builder = factory.create_working_times(agreement_ess_reference=agreement_ess_ref)
    wt_builder.add_simple_weekly_schedule(
        start_date=get_date(month=3, day=1),
        end_date="",
        hours_per_day={1: 8.0, 2: 8.0, 3: None, 4: 8.0, 5: 8.0, 6: None, 7: None},
        denominator=40.0,
    )
    result = await wt_builder.build()
    assert result["total_periods"] == 1
    
    # Register target group deduction
    tgd_body = {
        "noRecentSustainableWorkExperienceFlanders": {
            "startDate": get_date(month=1, day=1)
        }
    }
    register_tgd = await EmployerEmployeeService.v1.structural_employee_agreements.by_ess_reference.target_group_deductions.put(
        client, agreement_ess_ref, tgd_body
    )
    assert register_tgd.status == 204

    wage_workflow = factory.get_wage_workflow()
    await _validate_and_finalize_wages(
        wage_workflow, 
        get_date(month=3, day=31), 
        start_date, 
        triggered_at,
        expected_fraction="32/40"
    )
    
    await _verify_events(client)


@pytest.mark.asyncio
async def test_mu_global_fulltime_to_parttime_mid_february(client):
    """Test employee transition from full-time to part-time mid-February with transferred employer TGD."""
    random_hash = secrets.token_hex(2)
    
    # Prepare target group deductions to be included during company creation
    tgd_body = {
        "rights": {
            "firstEmployeeTargetGroupDeductionRight": {
                "actionRight": "APPLY",
                "startDate": get_date(month=1, day=1),
                "startQuarter": "20251",
                "endQuarter": "20251",
                "numberOfQuartersAppliedAtStart": 1
            },
            **{f"{ordinal}EmployeeTargetGroupDeductionRight": {"actionRight": "AWAITING_INFO_CUSTOMER"}
               for ordinal in ["second", "third", "fourth", "fifth", "sixth"]}
        },
        "numberOfEmployees": [
            {
                "period": {"startDate": "1900-01-01", "endDate": "2060-01-01"},
                "numberOfEmployees": 0,
            }
        ],
    }
    
    factory, setup, start_date = await _create_base_setup(client, random_hash, tgd_body)
    
    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]
    triggered_at = convert_to_datetime(setup["wage_validation"]["results"][0]["creationTime"])

    # Add part-time schedule starting mid-February
    wt_builder = factory.create_working_times(agreement_ess_reference=agreement_ess_ref)
    wt_builder.add_simple_weekly_schedule(
        start_date=get_date(month=2, day=15),
        end_date="",
        hours_per_day={1: 8.0, 2: 8.0, 3: None, 4: 8.0, 5: 8.0, 6: None, 7: None},
        denominator=40.0,
    )
    result = await wt_builder.build()
    assert result["total_periods"] == 1

    wage_workflow = factory.get_wage_workflow()
    await _validate_and_finalize_wages(
        wage_workflow, 
        get_date(month=3, day=31), 
        start_date, 
        triggered_at,
        expected_fraction="32/40"
    )
    
    await _verify_events(client)


@pytest.mark.asyncio
async def test_mu_global_fulltime_to_parttime_to_fulltime(client):
    """Test employee transition from full-time to part-time (Feb) and back to full-time (March)."""
    random_hash = secrets.token_hex(2)
    factory, setup, start_date = await _create_base_setup(client, random_hash)
    
    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]
    triggered_at = convert_to_datetime(setup["wage_validation"]["results"][0]["creationTime"])

    # Add part-time schedule in February, full-time again in March
    wt_builder = factory.create_working_times(agreement_ess_reference=agreement_ess_ref)
    wt_builder.add_simple_weekly_schedule(
        start_date=get_date(month=2, day=1),
        end_date=get_date(month=2, day=31),
        hours_per_day={1: 8.0, 2: 8.0, 3: None, 4: 8.0, 5: 8.0, 6: None, 7: None},
        denominator=40.0,
    )
    wt_builder.add_simple_weekly_schedule(
        start_date=get_date(month=3, day=1),
        end_date="",
        hours_per_day={1: 8.0, 2: 8.0, 3: 8.0, 4: 8.0, 5: 8.0, 6: None, 7: None},
        denominator=40.0,
    )
    result = await wt_builder.build()
    assert result["total_periods"] == 2

    wage_workflow = factory.get_wage_workflow()
    await _validate_and_finalize_wages(
        wage_workflow, 
        get_date(month=3, day=31), 
        start_date, 
        triggered_at,
        expected_fraction="40/40"
    )
    
    await _verify_events(client)


@pytest.mark.asyncio
async def test_mu_global_change_establishment_unit(client):
    """Test changing establishment unit with corrections and performance registration."""
    random_hash = secrets.token_hex(2)
    factory, setup, start_date = await _create_base_setup(client, random_hash)
    
    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]
    company_ess_ref = setup["company"]["company_ess_reference"]
    wage_workflow = factory.get_wage_workflow()
    
    # Initial finalization
    finalize_quarter = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=get_date(month=3, day=31),
        start_date=start_date,
    )
    assert finalize_quarter["success"]
    
    establishment_unit = fake.establishment_unit_number()
    
    # Update establishment unit for March
    body = {
        "impactedPeriod": {"startDate": get_date(month=3, day=1), "endDate": ""},
        "establishmentUnits": [{
            "period": {"startDate": get_date(month=3, day=1), "endDate": ""},
            "establishmentUnitNumber": establishment_unit,
            "region": "FLANDERS"
        }]
    }
    update_result = await EmployerEmployeeService.v1.structural_employee_agreements.by_ess_reference.establishment_units.put(
        client, agreement_ess_ref, body
    )
    assert update_result.status == 204

    finalize_corrections = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=get_date(month=3, day=31),
        finalization_type="CORRECTIONS_ONLY",
    )
    assert finalize_corrections["success"]
    
    # Update establishment unit for February with different region
    body["impactedPeriod"]["startDate"] = get_date(month=2, day=1)
    body["establishmentUnits"][0]["period"]["startDate"] = get_date(month=2, day=1)
    body["establishmentUnits"][0]["region"] = "WALLONIA"
    
    update_result = await EmployerEmployeeService.v1.structural_employee_agreements.by_ess_reference.establishment_units.put(
        client, agreement_ess_ref, body
    )
    assert update_result.status == 204
    
    # Add performance
    perf_builder = factory.create_performances(
        agreement_ess_reference=agreement_ess_ref,
        agreement_type="employee",
    )
    perf_builder.add_performance(
        start_date=get_date(month=2, day=2),
        end_date=get_date(month=2, day=8),
        code="0471",
    )
    await perf_builder.build()
    
    # Finalize corrections for February
    finalize_corrections = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=get_date(month=2, day=31),
        finalization_type="CORRECTIONS_ONLY",
    )
    assert finalize_corrections["success"]
    
    await _verify_events(client)