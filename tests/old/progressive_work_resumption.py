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
async def test_progressive_work_resumption(client):
    """Test progressive work resumption with medical absence."""
    wage_period_end_date = get_date(month=3, day=31)
    
    factory, setup, start_date = await create_base_setup(
        client,
        prefix="pwr",
        wage_validation_end_date=wage_period_end_date,
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    
    triggered_at = get_triggered_at(setup)
    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]
    person_ess_ref = setup["person"]["person_ess_reference"]
    
    # Add illness performance
    perf_builder = factory.create_performances(
        agreement_ess_reference=agreement_ess_ref,
        agreement_type="employee",
    )
    perf_builder.add_performance(
        start_date=get_date(month=2, day=15),
        end_date=get_date(month=2, day=28),
        code="0050",
    )
    await perf_builder.build()
        
    # Add progressive work resumption permissions
    await factory.update_person_progressive_work_resumption_permissions(
        person_ess_reference=person_ess_ref,
        progressive_work_resumption_permissions=[
            {
                "period": {
                    "startDate": f"{get_date(month=3, day=1)}",
                    "endDate": f"{get_date(month=3, day=31)}"
                }
            }
        ],
    )
        
    # Add working time with progressive illness
    wt_builder = factory.create_working_times(agreement_ess_reference=agreement_ess_ref)
    wt_builder.add_working_time(
        start_date=get_date(month=3, day=1),
        end_date=get_date(month=3, day=31),
        days=[
            {
                "dayNumber": i,
                "employmentHours": 8,
                **({"medicalAbsenceOfProgressiveWorkResumption": {
                    "type": "PROGRESSIVE_PRIVATE_ILLNESS",
                    "hours": 4
                }} if i in [1, 3, 5] else {})
            } if i < 6 else {"dayNumber": i}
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
