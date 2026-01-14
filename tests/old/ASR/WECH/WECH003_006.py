import asyncio
import secrets
import pytest
from pprint import pprint

from resources.utils.json_helpers import find_object_by_key_value
from resources.utils.date_helpers import get_date, convert_to_datetime, get_workdays, get_weekdays

from libraries.factory import BuilderFactory
from resources.services.social_risk_declaration_service import service as SocialRiskDeclarationService


@pytest.mark.asyncio
async def test_wech_003_006(client):
    start_date = get_date(months=-6, day=1)
    end_date = ""
    initial_wage_period_end_date = get_date(months=2, day=31)
    wage_period_end_date = get_date(months=-5, day=31)

    factory = BuilderFactory(
        client=client,
        global_start_date=start_date,
        global_end_date=end_date,
        finalization_group="FG_1",
        skip_if_exists=True,
    )

    random_hash = secrets.token_hex(2)
    setup = await factory.create_full_setup(
        company_ess_reference=f"wech36{random_hash}",
        person_ess_reference=f"wwech36{random_hash}",
        age_category="youth",
        agreement_type="employee",
        nature_of_work="WHITE_COLLAR",
        wage_validation_end_date=initial_wage_period_end_date,
    )

    company_ess_ref = setup["company"]["company_ess_reference"]
    person_ssin = setup["person"]["ssin"]
    ess_agreement = setup["agreement"]["ess_agreement"]

    triggered_at = convert_to_datetime(setup["wage_validation"]["results"][0]["creationTime"])
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]

    await factory.update_person_involuntary_part_times(
        person_ess_reference=setup["person"]["person_ess_reference"],
        involuntary_part_times=[
            {
                "code": "WITH_GUARANTEED_INCOME_BENEFIT",
                "period": {
                    "startDate": f"{get_date(months=-5, day=1)}",
                    "endDate": f"{get_date(months=-5, day=31)}"
                }
            }
        ],
    )

    wt_builder = factory.create_working_times(setup["agreement"]["agreement_ess_reference"])

    wt_builder.add_simple_weekly_schedule(
        start_date=get_date(months=-6, day=1),
        end_date=get_date(months=-6, day=31),
        hours_per_day={1: 8.0, 2: 8.0, 3: 8.0, 4: 8.0, 5: 8.0, 6: None, 7: None},
        denominator=40.0,
    )

    wt_builder.add_simple_weekly_schedule(
        start_date=get_date(months=-5, day=1),
        end_date=get_date(months=-5, day=31),
        hours_per_day={1: None, 2: 8.0, 3: 8.0, 4: 8.0, 5: None, 6: None, 7: None},
        denominator=40.0,
    )
    
    wt_builder.add_simple_weekly_schedule(
        start_date=get_date(months=-4, day=1),
        end_date="",
        hours_per_day={1: 8.0, 2: 8.0, 3: 8.0, 4: 8.0, 5: 8.0, 6: None, 7: None},
        denominator=40.0,
    )
    
    result = await wt_builder.build()
    assert result["total_periods"] == 3
    
    wage_workflow = factory.get_wage_workflow()
    
    new_results = await wage_workflow.wait_for_new_calculation(
        wage_period_end_date=wage_period_end_date,
        triggered_at=triggered_at,
        timeout_seconds=60,
        poll_interval_seconds=2,
    )

    assert len(new_results) > 0

    new_validation = await wage_workflow.validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )
    assert new_validation["valid"]

    start = get_date(months=-5, day=1)
    end = get_date(months=-4, day=1)
    all_workdays = get_workdays(start_date=start, end_date=end)
    mondays = get_weekdays(start_date=start, end_date=end, day="Mon")
    fridays = get_weekdays(start_date=start, end_date=end, day="Fri")
    workdays = all_workdays - mondays - fridays
    workhours = workdays * 8

    for result in new_results:
        calc_id = result.get("wageCalculationId")
        wage_details = await wage_workflow.get_wage_calculation_details(calc_id)
        wage_element_id = find_object_by_key_value(wage_details, "wageCode", "0100").get("wageResultElementId")
        wage_element_details = await wage_workflow.get_wage_calculation_element_details(
            calc_id, wage_element_id
        )
        employment_fraction = find_object_by_key_value(wage_element_details, "identifier", "employmentFraction")
        assert employment_fraction["value"] == "24/40"
        employment_fraction = find_object_by_key_value(wage_element_details, "identifier", "worktimeFraction")
        assert employment_fraction["value"] == f"{workhours}/{workhours}"

    finalization_result = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
    )

    assert finalization_result["success"]

    declarations_result = await SocialRiskDeclarationService.v1.declaration_overviews.get(
        client, 
        ssin=person_ssin, 
        company_ess_reference=company_ess_ref,
        scenario_subrisks=["WECH003/001","WECH006/001"],
    )
    assert declarations_result.body.get("totalElements") == 2
    declarations = declarations_result.body.get("content")
    wech003 = find_object_by_key_value(declarations, "scenario", "WECH003")
    wech006 = find_object_by_key_value(declarations, "scenario", "WECH006")
    assert wech003 is not None
    assert wech003.get("subRisks")[0] == "SUB_RISK_001"
    assert wech006 is not None
    assert wech006.get("subRisks")[0] == "SUB_RISK_001"