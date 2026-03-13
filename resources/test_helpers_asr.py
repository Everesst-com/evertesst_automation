import asyncio
import secrets
from typing import Dict, Any, List, Literal

from utils.date_helpers import get_date, convert_to_datetime, get_workdays, get_weekdays, get_end_of_month
from libraries.factory import BuilderFactory
from services.social_risk_declaration_service import service as SocialRiskDeclarationService

import logging
logger = logging.getLogger(__name__)

def get_workdays_in_period(start_date: str, end_date: str) -> dict:
    """
    Docstring for get_workdays_in_period
    
    :param start_date: Description
    :type start_date: str
    :param end_date: Description
    :type end_date: str
    :return: Description
    :rtype: dict
    """
    work_days = get_workdays(start_date=start_date, end_date=end_date)
    work_hours = work_days * 8
    worked_hours = work_hours - 40
    return {
        "work_days": work_days,
        "work_hours": work_hours,
        "worked_hours": worked_hours
    }

def get_weekdays_in_period(start_date: str, end_date: str, excluded_days: list[str] = None) -> dict:
    """
    Calculate the number of work days and work hours in a period, excluding specified days.
    
    :param start_date: the start date of the period
    :type start_date: str
    :param end_date: The end date of the period
    :type end_date: str
    :param excluded_days: The list of days to exclude (e.g., ["Mon", "Fri"])
    :rtype: dict
    """
    all_workdays = get_workdays(start_date=start_date, end_date=end_date)
    workdays = all_workdays
    for day in excluded_days:
        excluded_day = get_weekdays(start_date=start_date, end_date=end_date, day=day)
        logger.info(f"Excluding for {day}, number:{excluded_day} from total workdays")
        workdays = workdays - excluded_day
    logger.info(f"Total workdays between {start_date} and {end_date}: {workdays}")
    #mondays = get_weekdays(start_date=start_date, end_date=end_date, day="Mon")
    #fridays = get_weekdays(start_date=start_date, end_date=end_date, day="Fri")
    #workdays = all_workdays - mondays - fridays
    work_hours = workdays * 8
    return {
        "work_days": workdays,
        "work_hours": work_hours
    }

async def create_asr_base_setup(client, 
        start_date:str, 
        end_date:str, 
        initial_wage_period_end_date:str, 
        nature_of_work:str="WHITE_COLLAR",
        age_category:Literal['youth', 'senior'] | None = None
    ) -> tuple[BuilderFactory, Dict]:
    factory = BuilderFactory(
        client=client,
        global_start_date=start_date,
        global_end_date=end_date,
        finalization_group="FG_1",
        skip_if_exists=True,
    )

    random_hash = secrets.token_hex(2)
    setup = await factory.create_full_setup(
        company_ess_reference=f"astest{random_hash}",
        person_ess_reference=f"watest{random_hash}",
        agreement_type="employee",
        nature_of_work=nature_of_work,
        wage_validation_end_date=initial_wage_period_end_date,
        age_category=age_category
    )
    return factory, setup

async def add_performance_for_agreement(factory: BuilderFactory, agreement_ess_ref: str, code: str, start_date:str, end_date:str):
    perf_builder = factory.create_performances(
        agreement_ess_reference=agreement_ess_ref,
        agreement_type="employee",
    )

    perf_builder.add_performance(
        start_date=start_date,
        end_date=end_date,
        code=code,
    )

    return await perf_builder.build()

async def update_working_time_add_guaranteed_income(factory: BuilderFactory, person_ess_ref: str, agreement_ess_ref: str) -> Dict:
    await factory.update_person_involuntary_part_times(
        person_ess_reference=person_ess_ref,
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
    wt_builder = factory.create_working_times(agreement_ess_ref)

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
    assert result["total_periods"] == 3, f"Expected 3 working time periods, got {result['total_periods']}"
    return result

async def recalculate_wage(factory: BuilderFactory, triggered_at:str, wage_period_end_date:str):
    wage_workflow = factory.get_wage_workflow()
    triggered_at_dt = convert_to_datetime(triggered_at)
    new_results = await wage_workflow.wait_for_new_calculation(
        wage_period_end_date=wage_period_end_date,
        triggered_at=triggered_at_dt,
        timeout_seconds=60,
        poll_interval_seconds=2,
    )
    assert len(new_results) > 0, "No new wage calculation results found after performance update"
    new_validation = await wage_workflow.validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )
    assert new_validation["valid"], "Wage validation failed after performance update"
    return new_results, new_validation

async def get_wage_calculation_details(factory: BuilderFactory, calculation_id: str):
    wage_workflow = factory.get_wage_workflow()
    return await wage_workflow.get_wage_calculation_details(calculation_id)

async def get_wage_element_details(factory: BuilderFactory, calculation_id: str, element_id: str):
    wage_workflow = factory.get_wage_workflow()
    return await wage_workflow.get_wage_calculation_element_details(calculation_id, element_id)

async def get_declaration_result(client, person_ssin: str, company_ess_ref: str, scenario_subrisks: List[str]|None = None) -> Dict:
    """
    This function retrieves the social risk declaration results for a given person and company, filtered by scenario and subrisks if provided.
    
    :param client: The API client to use for making the request
    :param person_ssin: The SSIN of the person for whom to retrieve the declaration results
    :type person_ssin: str
    :param company_ess_ref: The ESS reference of the company for which to retrieve the declaration results
    :type company_ess_ref: str
    :param scenario_subrisks: The list of scenario subrisks to filter the declaration results by, or None if no filtering is required
    :type scenario_subrisks: List[str] | None
    :return: Description
    :rtype: Dict
    """
    declarations = await SocialRiskDeclarationService.v1.declaration_overviews.get(
        client,
        ssin=person_ssin,
        company_ess_reference=company_ess_ref,
        scenario_subrisks=scenario_subrisks,
    )
    return declarations.body

async def finalize_employee_wages(factory: BuilderFactory, wage_period_end_date: str, start_date: str):
    """
    Will finalize the wages for the employee agreement in the setup.
    
    :param factory: The BuilderFactory instance used to create the setup
    :type factory: BuilderFactory
    :param wage_period_end_date: The end date of the wage period to finalize
    :type wage_period_end_date: str
    :param start_date: The start date of the wage period to finalize
    :type start_date: str
    """
    wage_workflow = factory.get_wage_workflow()
    finalization_result = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
    )
    assert finalization_result["success"]
    return finalization_result

async def update_agreement_activation_allowance(factory: BuilderFactory, type_code:str, agreement_ess_ref:str):
    return await factory.update_agreement_activation_allowance(
        agreement_ess_reference=agreement_ess_ref,
        start_date=get_date(months=-5, day=1),
        type_code=type_code,
    )

async def add_progressive_work_resumption(factory: BuilderFactory, 
        agreement_ess_ref:str, 
        person_ess_ref:str
    ):
    """
    This function adds progressive work resumption permissions
    
    :param factory: The BuilderFactory instance used to create the setup
    :type factory: BuilderFactory
    :param agreement_ess_ref: The ESS reference of the agreement to which the permissions will be added
    :type agreement_ess_ref: str
    :param person_ess_ref: The ESS reference of the person for whom the permissions will be added
    :type person_ess_ref: str
    :param start_date: The start date of the period for which the illness will start
    :type start_date: str
    :param end_date: The end date of the period for which the illness will end
    :type end_date: str
    """
    await add_performance_for_agreement(factory=factory,
        agreement_ess_ref=agreement_ess_ref,
        code="0050",
        start_date=get_date(month=2, day=15),
        end_date=get_date(month=2, day=28)
    )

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
    return result

async def create_asr_setup(
    client,
    prefix: str,
    start_date: str,
    wage_period_end_date: str,
    **kwargs
) -> tuple[BuilderFactory, Dict, str]:
    """
    Create setup for ASR testing.
    
    Args:
        client: Test client
        prefix: Prefix for ESS references
        start_date: Global start date
        wage_period_end_date: Wage validation end date
        **kwargs: Additional setup parameters
        
    Returns:
        Tuple of (factory, setup, triggered_at)
    """
    initial_wage_period_end_date = get_date(months=2, day=31)
    
    factory = BuilderFactory(
        client=client,
        global_start_date=start_date,
        global_end_date="",
        finalization_group="FG_1",
        skip_if_exists=True,
    )

    random_hash = secrets.token_hex(2)
    setup = await factory.create_full_setup(
        company_ess_reference=f"{prefix}{random_hash}",
        person_ess_reference=f"w{prefix}{random_hash}",
        agreement_type="employee",
        nature_of_work=kwargs.pop("nature_of_work", "WHITE_COLLAR"),
        wage_validation_end_date=initial_wage_period_end_date,
        **kwargs
    )

    triggered_at = convert_to_datetime(setup["wage_validation"]["results"][0]["creationTime"])

    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]

    return factory, setup, triggered_at


async def finalize_and_verify_declarations(
    client,
    wage_workflow,
    wage_period_end_date: str,
    start_date: str,
    person_ssin: str,
    company_ess_ref: str,
    scenario_subrisks: List[str],
    expected_scenarios: Dict
):
    """
    Finalize wages and verify social risk declarations.
    
    Args:
        client: Test client
        wage_workflow: Wage workflow instance
        wage_period_end_date: Period end date
        start_date: Start date
        person_ssin: Person SSIN
        company_ess_ref: Company ESS reference
        scenario_subrisks: List of scenario/subrisk combinations
        expected_scenarios: Dict mapping scenario names to expected subrisk codes
    """
    finalization_result = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
    )
    assert finalization_result["success"]

    await asyncio.sleep(2)

    declarations_result = await SocialRiskDeclarationService.v1.declaration_overviews.get(
        client,
        ssin=person_ssin,
        company_ess_reference=company_ess_ref,
        scenario_subrisks=scenario_subrisks,
    )
    
    assert declarations_result.body.get("totalElements") == len(expected_scenarios)
    declarations = declarations_result.body.get("content")
    
    for scenario, expected_subrisk in expected_scenarios.items():
        from utils.json_helpers import find_object_by_key_value
        declaration = find_object_by_key_value(declarations, "scenario", scenario)
        assert declaration is not None, f"Declaration for {scenario} not found"
        assert declaration.get("subRisks")[0] == expected_subrisk
