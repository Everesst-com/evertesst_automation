import asyncio
import pytest
import logging
import secrets

from resources.utils.date_helpers import get_date
from libraries.factory import BuilderFactory
from resources.test_helpers import (
    create_base_setup,
    finalize_wages,
    verify_events,
    DEFAULT_SLEEP_TIME,
)

logger = logging.getLogger(__name__)


@pytest.mark.asyncio
async def test_wage_calculation_calculated_event(client):
    """Test that WageCalculationCalculatedPublicEvent is generated with company car data."""
    factory, setup, _ = await create_base_setup(
        client,
        prefix="evt",
        with_company_car=True,
        company_car_ess_reference=f"wevt{secrets.token_hex(2)}-car1",
        fuel_type="ELECTRIC",
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"

    events_workflow = factory.get_events_workflow()

    for result in setup["wage_validation"]["results"]:
        wageCalculationId = result.get("wageCalculationId")
        events = await verify_events(
            events_workflow,
            wage_calculation_id=wageCalculationId,
            event_type="WageCalculationCalculatedPublicEvent",
            max_results=500,
        )
        
        assert len(events) > 0

        test_event = next((e for e in events if e["topic"] == "wage-calculation-v3"), {})
        assert test_event["payload"]["wageCalculationProfile"]["agreements"][0]["agreementCompanyCars"][0]["agreementCompanyCars"][0]["essReference"] is not None


@pytest.mark.asyncio
async def test_wage_calculation_finalized_event(client):
    """Test that WageCalculationFinalizedPublicEvent is generated after finalization."""
    wage_period_end_date = get_date(month=1, day=31)
    
    factory, setup, start_date = await create_base_setup(
        client,
        prefix="evt",
        wage_validation_end_date=wage_period_end_date,
        with_company_car=True,
        company_car_ess_reference=f"wevt{secrets.token_hex(2)}-car1",
        fuel_type="ELECTRIC",
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"

    wage_workflow = factory.get_wage_workflow()
    finalization_result = await finalize_wages(wage_workflow, wage_period_end_date, start_date)
    assert finalization_result["success"]

    logger.info("Waiting for events to be processed...")
    await asyncio.sleep(5)

    events_workflow = factory.get_events_workflow()

    for result in setup["wage_validation"]["results"]:
        wageCalculationId = result.get("wageCalculationId")
        events = await verify_events(
            events_workflow,
            wage_calculation_id=wageCalculationId,
            event_type="WageCalculationFinalizedPublicEvent",
            max_results=500,
        )
        
        assert len(events) > 0
        
        test_event = next((e for e in events if e["topic"] == "finalized-wage-calculation-v3"), {})
        assert test_event["payload"]["wageCalculationProfile"]["agreements"][0]["agreementCompanyCars"][0]["agreementCompanyCars"][0]["essReference"] is not None


@pytest.mark.asyncio
async def test_invalid_wage_calculation_calculated_event(client):
    """Test that InvalidWageCalculationCalculatedPublicEvent is generated for invalid calculations."""
    start_date = get_date(month=1, day=1)
    wage_period_end_date = get_date(month=1, day=31)
    random_hash = secrets.token_hex(2)

    factory = BuilderFactory(
        client=client,
        finalization_group="FG_1",
        global_start_date=start_date,
        global_end_date="",
        skip_if_exists=True,
    )

    # Build setup with invalid imposed wage element
    company = await factory.build_and_track_company(
        company_ess_reference=f"evt{random_hash}",
        skip_if_exists=True,
    )
    person = await factory.build_and_track_person(
        company_ess_reference=company["company_ess_reference"],
        person_ess_reference=f"wevt{random_hash}",
        skip_if_exists=True,
    )
    agreement = await factory.build_and_track_agreement(
        person_ess_reference=person["person_ess_reference"],
        company_ess_reference=company["company_ess_reference"],
        agreement_type="employee",
        nature_of_work="WHITE_COLLAR",
        imposed_wage_elements=[
            {
                "code": "0591",
                "period": {"startDate": start_date, "endDate": ""},
                "baseAmount": 1.09,
            }
        ],
        overwrite_imposed=True,
        skip_if_exists=True,
    )

    initial_validation = await factory.validate_wage_results(
        agreement_ess_reference=agreement["agreement_ess_reference"],
        company_ess_reference=company["company_ess_reference"],
        wage_validation_end_date=wage_period_end_date,
    )

    assert initial_validation["total_calculations"] > 0
    assert initial_validation["valid"] is False
    assert initial_validation["finalization_status"] == "NOT_VALIDATED"

    events_workflow = factory.get_events_workflow()

    for result in initial_validation["results"]:
        wageCalculationId = result.get("wageCalculationId")
        events = await verify_events(
            events_workflow,
            wage_calculation_id=wageCalculationId,
            event_type="InvalidWageCalculationCalculatedPublicEvent",
            max_results=100,
        )
        assert len(events) > 0