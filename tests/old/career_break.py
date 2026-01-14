import asyncio
import pytest

from resources.utils.date_helpers import get_date
from resources.test_helpers import (
    create_base_setup,
    wait_for_calculation_and_validate,
    get_triggered_at,
    DEFAULT_SLEEP_TIME,
)


@pytest.mark.asyncio
async def test_career_break(client):
    """Test career break (part-time parental leave)."""
    wage_period_end_date = get_date(month=3, day=31)
    
    factory, setup, start_date = await create_base_setup(
        client,
        prefix="cb",
        wage_validation_end_date=wage_period_end_date,
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    
    triggered_at = get_triggered_at(setup)
    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]
    
    # Add working time with career break
    wt_builder = factory.create_working_times(agreement_ess_reference=agreement_ess_ref)
    wt_builder.add_working_time(
        start_date=get_date(month=3, day=1),
        end_date=get_date(month=3, day=31),
        days=[
            {"dayNumber": i, "employmentHours": 8, 
             **({"careerBreaks": [{"type": "PART_TIME_PARENTAL_LEAVE", "hours": 8}]} if i == 3 else {})}
            if i < 6 else {"dayNumber": i}
            for i in range(1, 8)
        ],
        denominator=40.0,
    )
    result = await wt_builder.build()
    assert result["total_periods"] == 1
    # await asyncio.sleep(DEFAULT_SLEEP_TIME)

    wage_workflow = factory.get_wage_workflow()
    new_results, validation = await wait_for_calculation_and_validate(
        wage_workflow, wage_period_end_date, triggered_at
    )
    
    assert new_results is not None
    assert validation["valid"]
    assert validation["finalization_status"] == "NOT_VALIDATED", \
        f"Expected NOT_VALIDATED, got {validation['finalization_status']}"
