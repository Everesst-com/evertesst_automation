import asyncio
import pytest

from resources.utils.date_helpers import get_date
from resources.utils.json_helpers import find_object_by_key_value
from resources.test_helpers import (
    create_base_setup,
    wait_for_calculation_and_validate,
    finalize_wages,
    get_triggered_at,
    DEFAULT_SLEEP_TIME,
)


@pytest.mark.asyncio
async def test_wage_workflow_with_performances(client):
    """Test wage workflow with performance additions."""
    wage_period_end_date = get_date(month=4, day=30)
    
    factory, setup, start_date = await create_base_setup(
        client, 
        prefix="wages",
        wage_validation_end_date=get_date(months=2, day=31),
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"

    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]
    triggered_at = get_triggered_at(setup)

    # Add performance
    perf_builder = factory.create_performances(
        agreement_ess_reference=agreement_ess_ref,
        agreement_type="employee",
    )
    perf_builder.add_performance(
        start_date=get_date(month=4, day=1),
        end_date=get_date(month=4, day=4),
        code="0050",
    )
    await perf_builder.build()
    # await asyncio.sleep(DEFAULT_SLEEP_TIME)

    wage_workflow = factory.get_wage_workflow()
    new_results, validation = await wait_for_calculation_and_validate(
        wage_workflow, wage_period_end_date, triggered_at
    )
    
    assert len(new_results) > 0
    assert validation["valid"]
    assert validation["finalization_status"] == "NOT_VALIDATED"

    # Verify wage code 0250 exists
    for result in new_results:
        calc_id = result.get("wageCalculationId")
        wage_details = await wage_workflow.get_wage_calculation_details(calc_id)
        assert find_object_by_key_value(wage_details, "wageCode", "0250") is not None

    finalization_result = await finalize_wages(
        wage_workflow, wage_period_end_date, start_date
    )
    assert finalization_result["success"]

    # Verify finalization status transitions
    for period in finalization_result["periods_processed"]:
        assert period.get("initial_status") == "NOT_VALIDATED"
        assert period.get("validated_status") == "VALIDATED"
        assert period.get("finalized_status") == "FINALIZED"


@pytest.mark.asyncio
async def test_wage_workflow_with_working_times(client):
    """Test wage workflow with changing working times (full-time to part-time)."""
    wage_period_end_date = get_date(month=8, day=31)
    
    factory, setup, start_date = await create_base_setup(
        client,
        prefix="wages",
        wage_validation_end_date=get_date(months=2, day=31),
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"

    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]
    triggered_at = get_triggered_at(setup)

    # Add working time schedules
    wt_builder = factory.create_working_times(agreement_ess_reference=agreement_ess_ref)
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
    assert validation["finalization_status"] == "NOT_VALIDATED"
    
    # Verify employment fraction
    for result in new_results:
        calc_id = result.get("wageCalculationId")
        wage_details = await wage_workflow.get_wage_calculation_details(calc_id)
        wage_element_id = find_object_by_key_value(wage_details, "wageCode", "0100").get("wageResultElementId")
        wage_element_details = await wage_workflow.get_wage_calculation_element_details(
            calc_id, wage_element_id
        )
        employment_fraction = find_object_by_key_value(wage_element_details, "identifier", "employmentFraction")
        assert employment_fraction["value"] == "16/40"


@pytest.mark.asyncio
async def test_cancel_wage_validation(client):
    """Test canceling wage validation."""
    wage_period_end_date = get_date(month=1, day=31)
    
    factory, setup, start_date = await create_base_setup(
        client,
        prefix="wages",
        wage_validation_end_date=get_date(months=2, day=31),
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"

    wage_workflow = factory.get_wage_workflow()
    finalization_result = await finalize_wages(
        wage_workflow, wage_period_end_date, start_date, cancel=True
    )
    
    assert finalization_result["success"]

    # Verify cancellation kept status as NOT_VALIDATED
    for period in finalization_result["periods_processed"]:
        assert period.get("initial_status") == "NOT_VALIDATED"
        assert period.get("validated_status") == "VALIDATED"
        assert period.get("finalized_status") == "NOT_VALIDATED"


@pytest.mark.asyncio
async def test_finalize_group_without_exclusions(client):
    """Test finalizing a group of employees without exclusions."""
    wage_period_end_date = get_date(month=1, day=31)
    
    # Create two employees for the same company
    factory, setup1, start_date = await create_base_setup(
        client,
        prefix="wages",
        wage_validation_end_date=get_date(months=2, day=31),
    )
    
    assert setup1["wage_validation"]["total_calculations"] > 0
    assert setup1["wage_validation"]["valid"]
    assert setup1["wage_validation"]["finalization_status"] == "NOT_VALIDATED"
    
    company_ess_ref = setup1["company"]["company_ess_reference"]
    agreement_ess_ref1 = setup1["agreement"]["agreement_ess_reference"]
    
    # Second employee - reuse factory with same company
    setup2 = await factory.create_full_setup(
        company_ess_reference=company_ess_ref,
        person_ess_reference=f"{setup1['person']['person_ess_reference']}b",
        agreement_type="employee",
        nature_of_work="WHITE_COLLAR",
        wage_validation_end_date=get_date(months=2, day=31),
    )
    agreement_ess_ref2 = setup2["agreement"]["agreement_ess_reference"]
    
    assert setup2["wage_validation"]["total_calculations"] > 0
    assert setup2["wage_validation"]["valid"]
    assert setup2["wage_validation"]["finalization_status"] == "NOT_VALIDATED"

    # Finalize group - use factory.get_wage_workflow with company_ess_reference only
    wage_workflow = factory.get_wage_workflow(company_ess_reference=company_ess_ref)
    finalization_result = await wage_workflow.finalize_group_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
    )
    assert finalization_result["success"]

    # Verify both agreements are finalized
    validation1 = await factory.get_wage_workflow(agreement_ess_ref1).validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )
    assert validation1["finalization_status"] == "FINALIZED"

    validation2 = await factory.get_wage_workflow(agreement_ess_ref2).validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )
    assert validation2["finalization_status"] == "FINALIZED"


@pytest.mark.asyncio
async def test_finalize_group_with_exclusions(client):
    """Test finalizing a group with specific exclusions."""
    wage_period_end_date = get_date(month=1, day=31)
    
    # Create three employees
    factory, setup1, start_date = await create_base_setup(
        client,
        prefix="wages",
        wage_validation_end_date=get_date(months=2, day=31),
    )
    
    assert setup1["wage_validation"]["total_calculations"] > 0
    assert setup1["wage_validation"]["valid"]
    assert setup1["wage_validation"]["finalization_status"] == "NOT_VALIDATED"
    
    company_ess_ref = setup1["company"]["company_ess_reference"]
    agreement_ess_ref1 = setup1["agreement"]["agreement_ess_reference"]
    
    setup2 = await factory.create_full_setup(
        company_ess_reference=company_ess_ref,
        person_ess_reference=f"{setup1['person']['person_ess_reference']}b",
        agreement_type="employee",
        nature_of_work="WHITE_COLLAR",
        wage_validation_end_date=get_date(months=2, day=31),
    )
    agreement_ess_ref2 = setup2["agreement"]["agreement_ess_reference"]
    
    assert setup2["wage_validation"]["total_calculations"] > 0
    assert setup2["wage_validation"]["valid"]
    assert setup2["wage_validation"]["finalization_status"] == "NOT_VALIDATED"
    
    setup3 = await factory.create_full_setup(
        company_ess_reference=company_ess_ref,
        person_ess_reference=f"{setup1['person']['person_ess_reference']}c",
        agreement_type="employee",
        nature_of_work="WHITE_COLLAR",
        wage_validation_end_date=get_date(months=2, day=31),
    )
    agreement_ess_ref3 = setup3["agreement"]["agreement_ess_reference"]
    ess_agreement3 = setup3["agreement"]["ess_agreement"]
    
    assert setup3["wage_validation"]["total_calculations"] > 0
    assert setup3["wage_validation"]["valid"]
    assert setup3["wage_validation"]["finalization_status"] == "NOT_VALIDATED"

    # Finalize group excluding third agreement - use company_ess_reference only
    wage_workflow = factory.get_wage_workflow(company_ess_reference=company_ess_ref)
    finalization_result = await wage_workflow.finalize_group_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
        excluded_ess_agreements=[ess_agreement3],
    )
    assert finalization_result["success"]

    # Verify first two are finalized, third is not
    validation1 = await factory.get_wage_workflow(agreement_ess_ref1).validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )
    assert validation1["finalization_status"] == "FINALIZED"

    validation2 = await factory.get_wage_workflow(agreement_ess_ref2).validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )
    assert validation2["finalization_status"] == "FINALIZED"

    validation3 = await factory.get_wage_workflow(agreement_ess_ref3).validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )
    assert validation3["finalization_status"] == "NOT_VALIDATED"
