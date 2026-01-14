import asyncio
import pytest

from resources.utils.json_helpers import find_object_by_key_value
from resources.utils.date_helpers import get_date, get_workdays
from tests.ASR.test_helpers_asr import create_asr_setup, finalize_and_verify_declarations


async def _test_wech_009_010(client, age_category: str, expected_subrisk: str):
    """Helper to test WECH009/010 for youth or senior."""
    start_date = get_date(months=-6, day=1)
    wage_period_end_date = get_date(months=-5, day=31)

    factory, setup, triggered_at = await create_asr_setup(
        client, f"wech910", start_date, wage_period_end_date,
        age_category=age_category
    )

    company_ess_ref = setup["company"]["company_ess_reference"]
    person_ssin = setup["person"]["ssin"]
    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]

    # Add vacation performance
    perf_builder = factory.create_performances(
        agreement_ess_reference=agreement_ess_ref,
        agreement_type="employee",
    )
    perf_builder.add_performance(
        start_date=get_date(months=-5, day=1),
        end_date=get_date(months=-5, day=7),
        code="0462",
    )
    await perf_builder.build()

    wage_workflow = factory.get_wage_workflow()
    new_results = await wage_workflow.wait_for_new_calculation(
        wage_period_end_date=wage_period_end_date,
        triggered_at=triggered_at,
        timeout_seconds=60,
    )
    assert len(new_results) > 0

    new_validation = await wage_workflow.validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )
    assert new_validation["valid"]

    # Verify employment fraction
    workdays = get_workdays(start_date=get_date(months=-5, day=1), end_date=get_date(months=-4, day=1))
    workhours = workdays * 8
    worked_hours = workhours - 40

    for result in new_results:
        calc_id = result.get("wageCalculationId")
        wage_details = await wage_workflow.get_wage_calculation_details(calc_id)
        wage_element_id = find_object_by_key_value(wage_details, "wageCode", "0100").get("wageResultElementId")
        wage_element_details = await wage_workflow.get_wage_calculation_element_details(calc_id, wage_element_id)
        
        employment_fraction = find_object_by_key_value(wage_element_details, "identifier", "worktimeFraction")
        assert employment_fraction["value"] == f"{worked_hours}/{workhours}"
        
        excluded_performances = find_object_by_key_value(wage_element_details, "identifier", "YOUTH_OR_SENIOR_VACATION")
        assert excluded_performances["value"] == f"40/{workhours}"

    await finalize_and_verify_declarations(
        client, wage_workflow, wage_period_end_date, start_date,
        person_ssin, company_ess_ref,
        [f"WECH009/{expected_subrisk}", f"WECH010/{expected_subrisk}"],
        {"WECH009": f"SUB_RISK_{expected_subrisk}", "WECH010": f"SUB_RISK_{expected_subrisk}"}
    )


@pytest.mark.asyncio
async def test_wech_009_010_youth(client):
    """Test WECH009/010 for youth vacation."""
    await _test_wech_009_010(client, "youth", "001")


@pytest.mark.asyncio
async def test_wech_009_010_senior(client):
    """Test WECH009/010 for senior vacation."""
    await _test_wech_009_010(client, "senior", "002")