import asyncio
import pytest

from resources.utils.json_helpers import find_object_by_key_value
from resources.utils.date_helpers import get_date
from tests.ASR.test_helpers_asr import create_asr_setup, finalize_and_verify_declarations


async def _test_wech_008_activa(client, type_code: str, expected_subrisk: str):
    """Helper to test WECH008 for different ACTIVA types."""
    start_date = get_date(months=-6, day=1)
    wage_period_end_date = get_date(months=-5, day=31)

    factory, setup, triggered_at = await create_asr_setup(
        client, "wech8", start_date, wage_period_end_date
    )

    company_ess_ref = setup["company"]["company_ess_reference"]
    person_ssin = setup["person"]["ssin"]
    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]

    # Add activation allowance
    await factory.update_agreement_activation_allowance(
        agreement_ess_reference=agreement_ess_ref,
        start_date=get_date(months=-5, day=1),
        type_code=type_code,
    )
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

    # Verify wage code 9400
    for result in new_results:
        calc_id = result.get("wageCalculationId")
        wage_details = await wage_workflow.get_wage_calculation_details(calc_id)
        assert find_object_by_key_value(wage_details, "wageCode", "9400") is not None

    await finalize_and_verify_declarations(
        client, wage_workflow, wage_period_end_date, start_date,
        person_ssin, company_ess_ref,
        ["WECH008/020", "WECH008/021"],
        {"WECH008": f"SUB_RISK_{expected_subrisk}"}
    )


@pytest.mark.asyncio
async def test_wech_008_activa_brussels(client):
    """Test WECH008 with ACTIVA Brussels."""
    await _test_wech_008_activa(client, "ACTIVA_BRUSSELS", "020")


@pytest.mark.asyncio
async def test_wech_008_activa_brussels_plus(client):
    """Test WECH008 with ACTIVA Brussels Plus."""
    await _test_wech_008_activa(client, "ACTIVA_BRUSSELS_PLUS", "020")


@pytest.mark.asyncio
async def test_wech_008_activa_brussels_reduced_work_ability(client):
    """Test WECH008 with ACTIVA Brussels reduced work ability."""
    await _test_wech_008_activa(client, "ACTIVA_BRUSSELS_REDUCED_WORK_ABILITY", "021")