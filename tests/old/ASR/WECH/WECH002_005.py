import asyncio
import pytest
import secrets
from pprint import pprint

from resources.utils.json_helpers import find_object_by_key_value
from resources.utils.date_helpers import get_date, convert_to_datetime, get_workdays

from libraries.factory import BuilderFactory
from resources.services.social_risk_declaration_service import service as SocialRiskDeclarationService


@pytest.mark.asyncio
async def test_wech_002_005_force_majeur(client):
    start_date = get_date(months=-6, day=1)
    end_date = ""
    initial_wage_period_end_date = get_date(months=2, day=31)
    wage_period_end_date = get_date(months=-4, day=31)

    factory = BuilderFactory(
        client=client,
        global_start_date=start_date,
        global_end_date=end_date,
        finalization_group="FG_1",
        skip_if_exists=True,
    )

    random_hash = secrets.token_hex(2)
    setup = await factory.create_full_setup(
        company_ess_reference=f"wech25{random_hash}",
        person_ess_reference=f"wwech25{random_hash}",
        agreement_type="employee",
        nature_of_work="WHITE_COLLAR",
        wage_validation_end_date=initial_wage_period_end_date,
    )

    company_ess_ref = setup["company"]["company_ess_reference"]
    person_ssin = setup["person"]["ssin"]
    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]
    ess_agreement = setup["agreement"]["ess_agreement"]

    triggered_at = convert_to_datetime(setup["wage_validation"]["results"][0]["creationTime"])

    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]

    perf_builder = factory.create_performances(
        agreement_ess_reference=agreement_ess_ref,
        agreement_type="employee",
    )

    perf_builder.add_performance(
        start_date=get_date(months=-4, day=1),
        end_date=get_date(months=-4, day=7),
        code="0471",
    )

    await perf_builder.build()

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

    workdays = get_workdays(start_date=get_date(months=-4, day=1), end_date=get_date(months=-3, day=1))
    workhours = workdays * 8
    worked_hours = workhours - 40

    for result in new_results:
        calc_id = result.get("wageCalculationId")
        wage_details = await wage_workflow.get_wage_calculation_details(calc_id)
        wage_element_id = find_object_by_key_value(wage_details, "wageCode", "0100").get("wageResultElementId")
        wage_element_details = await wage_workflow.get_wage_calculation_element_details(
            calc_id, wage_element_id
        )
        employment_fraction = find_object_by_key_value(wage_element_details, "identifier", "worktimeFraction")
        assert employment_fraction["value"] == f"{worked_hours}/{workhours}"
        excluded_performances = find_object_by_key_value(wage_element_details, "identifier", "UNEMPLOYMENT_FORCE_MAJEURE")
        assert excluded_performances["value"] == f"40/{workhours}"

    finalization_result = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
    )
    assert finalization_result["success"]

    declarations_result = await SocialRiskDeclarationService.v1.declaration_overviews.get(
        client, 
        ssin=person_ssin, 
        company_ess_reference=company_ess_ref,
        scenario_subrisks=["WECH002/004","WECH005/004"],
    )
    assert declarations_result.body.get("totalElements") == 2
    declarations = declarations_result.body.get("content")
    wech002 = find_object_by_key_value(declarations, "scenario", "WECH002")
    wech005 = find_object_by_key_value(declarations, "scenario", "WECH005")
    assert wech002 is not None
    assert wech002.get("subRisks")[0] == "SUB_RISK_004"
    assert wech005 is not None
    assert wech005.get("subRisks")[0] == "SUB_RISK_004"

@pytest.mark.asyncio
async def test_wech_002_005_economic_reasons_011(client):
    start_date = get_date(months=-6, day=1)
    end_date = ""
    initial_wage_period_end_date = get_date(months=2, day=31)
    wage_period_end_date = get_date(months=-4, day=31)

    factory = BuilderFactory(
        client=client,
        global_start_date=start_date,
        global_end_date=end_date,
        finalization_group="FG_1",
        skip_if_exists=True,
    )

    random_hash = secrets.token_hex(2)
    setup = await factory.create_full_setup(
        company_ess_reference=f"wech25{random_hash}",
        person_ess_reference=f"wwech25{random_hash}",
        agreement_type="employee",
        nature_of_work="WHITE_COLLAR",
        wage_validation_end_date=initial_wage_period_end_date,
    )

    company_ess_ref = setup["company"]["company_ess_reference"]
    person_ssin = setup["person"]["ssin"]
    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]
    ess_agreement = setup["agreement"]["ess_agreement"]

    triggered_at = convert_to_datetime(setup["wage_validation"]["results"][0]["creationTime"])

    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]

    perf_builder = factory.create_performances(
        agreement_ess_reference=agreement_ess_ref,
        agreement_type="employee",
    )

    perf_builder.add_performance(
        start_date=get_date(months=-4, day=1),
        end_date=get_date(months=-4, day=7),
        code="0371",
    )

    await perf_builder.build()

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

    workdays = get_workdays(start_date=get_date(months=-4, day=1), end_date=get_date(months=-3, day=1))
    workhours = workdays * 8
    worked_hours = workhours - 40

    for result in new_results:
        calc_id = result.get("wageCalculationId")
        wage_details = await wage_workflow.get_wage_calculation_details(calc_id)
        wage_element_id = find_object_by_key_value(wage_details, "wageCode", "0100").get("wageResultElementId")
        wage_element_details = await wage_workflow.get_wage_calculation_element_details(
            calc_id, wage_element_id
        )
        employment_fraction = find_object_by_key_value(wage_element_details, "identifier", "worktimeFraction")
        assert employment_fraction["value"] == f"{worked_hours}/{workhours}"
        excluded_performances = find_object_by_key_value(wage_element_details, "identifier", "UNEMPLOYMENT_ECONOMIC_REASONS")
        assert excluded_performances["value"] == f"40/{workhours}"

    finalization_result = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
    )
    assert finalization_result["success"]
        
    declarations_result = await SocialRiskDeclarationService.v1.declaration_overviews.get(
        client, 
        ssin=person_ssin, 
        company_ess_reference=company_ess_ref,
        scenario_subrisks=["WECH002/011","WECH005/011"],
    )
    assert declarations_result.body.get("totalElements") == 2
    declarations = declarations_result.body.get("content")
    wech002 = find_object_by_key_value(declarations, "scenario", "WECH002")
    wech005 = find_object_by_key_value(declarations, "scenario", "WECH005")
    assert wech002 is not None
    assert wech002.get("subRisks")[0] == "SUB_RISK_011"
    assert wech005 is not None
    assert wech005.get("subRisks")[0] == "SUB_RISK_011"
    
@pytest.mark.asyncio
async def test_wech_002_005_economic_reasons_001(client):
    start_date = get_date(months=-6, day=1)
    end_date = ""
    initial_wage_period_end_date = get_date(months=2, day=31)
    wage_period_end_date = get_date(months=-4, day=31)

    factory = BuilderFactory(
        client=client,
        global_start_date=start_date,
        global_end_date=end_date,
        finalization_group="FG_1",
        skip_if_exists=True,
    )

    random_hash = secrets.token_hex(2)
    setup = await factory.create_full_setup(
        company_ess_reference=f"wech25{random_hash}",
        person_ess_reference=f"bwech25{random_hash}",
        agreement_type="employee",
        nature_of_work="BLUE_COLLAR",
        wage_validation_end_date=initial_wage_period_end_date,
    )

    company_ess_ref = setup["company"]["company_ess_reference"]
    person_ssin = setup["person"]["ssin"]
    agreement_ess_ref = setup["agreement"]["agreement_ess_reference"]
    ess_agreement = setup["agreement"]["ess_agreement"]

    triggered_at = convert_to_datetime(setup["wage_validation"]["results"][0]["creationTime"])

    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]

    perf_builder = factory.create_performances(
        agreement_ess_reference=agreement_ess_ref,
        agreement_type="employee",
    )

    perf_builder.add_performance(
        start_date=get_date(months=-4, day=1),
        end_date=get_date(months=-4, day=7),
        code="0371",
    )

    await perf_builder.build()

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

    workdays = get_workdays(start_date=get_date(months=-4, day=1), end_date=get_date(months=-3, day=1))
    workhours = workdays * 8
    worked_hours = workhours - 40

    for result in new_results:
        calc_id = result.get("wageCalculationId")
        wage_details = await wage_workflow.get_wage_calculation_details(calc_id)
        wage_element_id = find_object_by_key_value(wage_details, "wageCode", "0100").get("wageResultElementId")
        wage_element_details = await wage_workflow.get_wage_calculation_element_details(
            calc_id, wage_element_id
        )
        performance_units = find_object_by_key_value(wage_element_details, "identifier", "performanceUnits")
        assert performance_units["value"] == str(worked_hours)
        excluded_performances = find_object_by_key_value(wage_element_details, "identifier", "UNEMPLOYMENT_ECONOMIC_REASONS")
        assert excluded_performances["value"] == "40"

    finalization_result = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
    )
    assert finalization_result["success"]
        
    declarations_result = await SocialRiskDeclarationService.v1.declaration_overviews.get(
        client, 
        ssin=person_ssin, 
        company_ess_reference=company_ess_ref,
        scenario_subrisks=["WECH002/001","WECH005/001"],
    )
    assert declarations_result.body.get("totalElements") == 2
    declarations = declarations_result.body.get("content")
    wech002 = find_object_by_key_value(declarations, "scenario", "WECH002")
    wech005 = find_object_by_key_value(declarations, "scenario", "WECH005")
    assert wech002 is not None
    assert wech002.get("subRisks")[0] == "SUB_RISK_001"
    assert wech005 is not None
    assert wech005.get("subRisks")[0] == "SUB_RISK_001"