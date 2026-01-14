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
async def test_involuntary_part_time(client):
    """Test involuntary part-time work with guaranteed income benefits."""
    wage_period_end_date = get_date(month=8, day=31)
    
    factory, setup, start_date = await create_base_setup(
        client,
        prefix="ipt",
        wage_validation_end_date=wage_period_end_date,
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    
    triggered_at = get_triggered_at(setup)
    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]
    person_ess_ref = setup["person"]["person_ess_reference"]

    # Add involuntary part-time periods
    await factory.update_person_involuntary_part_times(
        person_ess_reference=person_ess_ref,
        involuntary_part_times=[
            {
                "code": "WITH_GUARANTEED_INCOME_BENEFIT",
                "period": {
                    "startDate": f"{get_date(month=7, day=1)}",
                    "endDate": f"{get_date(month=7, day=31)}"
                }
            },
            {
                "code": "NO_GUARANTEED_INCOME_BENEFIT",
                "period": {
                    "startDate": f"{get_date(month=8, day=1)}",
                    "endDate": f"{get_date(month=8, day=31)}"
                }
            }
        ],
    )

    # Add working time schedules
    wt_builder = factory.create_working_times(agreement_ess_ref)
    wt_builder.add_simple_weekly_schedule(
        start_date=get_date(month=1, day=1),
        end_date=get_date(month=6, day=30),
        hours_per_day={1: 8.0, 2: 8.0, 3: 8.0, 4: 8.0, 5: 8.0, 6: None, 7: None},
        denominator=40.0,
    )
    wt_builder.add_simple_weekly_schedule(
        start_date=get_date(month=7, day=1),
        end_date=get_date(month=8, day=31),
        hours_per_day={1: 4.0, 2: 4.0, 3: None, 4: 4.0, 5: 4.0, 6: None, 7: None},
        denominator=40.0,
    )
    result = await wt_builder.build()
    assert result["total_periods"] == 2
    # await asyncio.sleep(DEFAULT_SLEEP_TIME)

    wage_workflow = factory.get_wage_workflow()
    new_results, validation = await wait_for_calculation_and_validate(
        wage_workflow, wage_period_end_date, triggered_at
    )
    
    assert new_results is not None
    assert validation["valid"]
    assert validation["finalization_status"] == "NOT_VALIDATED", \
        f"Expected NOT_VALIDATED, got {validation['finalization_status']}"
