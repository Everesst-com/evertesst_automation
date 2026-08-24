import asyncio
import secrets
import logging
from typing import Dict, List, Literal, Optional
from datetime import timedelta
from libraries.factory import BuilderFactory

from resources.services.social_risk_declaration_service import service as SocialRiskDeclarationService
from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.utils.date_helpers import get_date, convert_to_datetime, get_workdays, get_weekdays, get_end_of_month, get_performance_period
from resources.test_helpers import post_agreement_data

logger = logging.getLogger(__name__)

def get_workdays_in_period(start_date: str, end_date: str) -> dict:
    """
    This function calculates the number of work days and work hours in a given period, as well as the worked hours after subtracting 40 hours.
    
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

async def create_asr_base_setup(
    client,
    start_date:str,
    end_date:str,
    initial_wage_period_end_date:str,
    nature_of_work:str="WHITE_COLLAR",
    age_category:Literal['youth', 'senior'] | None = None,
    **kwargs
) -> tuple[BuilderFactory, Dict]:
    """ 
    This function creates a base setup for ASR testing,
    including a company, person, and agreement with specified parameters.
    """
    factory = BuilderFactory(
        client=client,
        global_start_date=start_date,
        global_end_date=end_date,
        finalization_group="FG_1",
        skip_if_exists=True,
    )
    company_start_date = kwargs.pop("company_start_date", None)
    agreement_start_date = kwargs.pop("agreement_start_date", None)

    random_hash = secrets.token_hex(2)
    setup = await factory.create_full_setup(
        company_ess_reference=f"astst{random_hash}",
        person_ess_reference=f"watst{random_hash}",
        agreement_type="employee",
        nature_of_work=nature_of_work,
        wage_validation_end_date=initial_wage_period_end_date,
        age_category=age_category,
        company_start_date=company_start_date,
        agreement_start_date=agreement_start_date
    )
    return factory, setup

async def add_performance_for_agreement(
    factory: BuilderFactory,
    agreement_id: str,
    code: str,
    start_date:str,
    end_date:str,
    hours: float | None = None
):
    """ This function adds a performance with the specified code and period to the given agreement. """
    perf_builder = factory.create_performances(
        agreement_id=agreement_id,
        agreement_type="employee",
    )

    perf_builder.add_performance(
        start_date=start_date,
        end_date=end_date,
        code=code,
        hours=hours
    )

    return await perf_builder.build()

async def add_guaranteed_income_with_period(
    factory: BuilderFactory,
    person_ess_ref: str,
    start_date:str,
    end_date:str|None = None
) -> Dict:
    """
    helper for adding IPT
    """
    return await factory.update_person_involuntary_part_times(
            person_ess_reference=person_ess_ref,
            involuntary_part_times=[
                {
                    "code": "WITH_GUARANTEED_INCOME_BENEFIT",
                    "period": {
                        "startDate": start_date,
                        "endDate": end_date
                    }
                }
            ],
        )

async def create_working_time(
    factory: BuilderFactory,
    agreement_id: str,
    start_agreement:str,
    fraction_change_start:str,
    fraction_change_stop:str
) -> Dict:
    """
    Helper to build working time based on parameters
    """
    current_date = convert_to_datetime(fraction_change_start)
    stop_date = current_date + timedelta(-1)
    date_fraction = convert_to_datetime(fraction_change_stop)
    new_period =  date_fraction + timedelta(1)

    wt_builder = factory.create_working_times(agreement_id=agreement_id)

    wt_builder.add_simple_weekly_schedule(
        start_date=start_agreement,
        end_date=stop_date.strftime("%Y-%m-%d"),
        hours_per_day={1: 8.0, 2: 8.0, 3: 8.0, 4: 8.0, 5: 8.0, 6: None, 7: None},
        denominator=40.0,
    )

    wt_builder.add_simple_weekly_schedule(
        start_date=fraction_change_start,
        end_date=fraction_change_stop,
        hours_per_day={1: None, 2: 8.0, 3: 8.0, 4: 8.0, 5: None, 6: None, 7: None},
        denominator=40.0,
    )

    wt_builder.add_simple_weekly_schedule(
        start_date=new_period.strftime("%Y-%m-%d"),
        end_date="",
        hours_per_day={1: 8.0, 2: 8.0, 3: 8.0, 4: 8.0, 5: 8.0, 6: None, 7: None},
        denominator=40.0,
    )

    result = await wt_builder.build()
    return result

async def update_working_time_add_guaranteed_income(
    factory: BuilderFactory,
    person_ess_ref: str,
    agreement_id: str
) -> Dict:
    """ 
    This function updates the working time of an agreement
    to include a period with guaranteed income benefit, and returns the result of the update.
    """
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
    wt_builder = factory.create_working_times(agreement_id=agreement_id)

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

async def get_declaration_result(
    client,
    person_ssin: str,
    company_ess_ref: str,
    scenario_subrisks: List[str]|None = None
) -> Dict:
    """
    This function retrieves the social risk declaration results for a given person and company,
    filtered by scenario and subrisks if provided.
    
    :param client: The API client to use for making the request
    :param person_ssin: The SSIN of the person for whom to retrieve the declaration results
    :type person_ssin: str
    :param company_ess_ref: The ESS reference of the company for which to retrieve the declaration results
    :type company_ess_ref: str
    :param scenario_subrisks: The list of scenario subrisks to filter the declaration results by,
        or None if no filtering is required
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

async def update_agreement_activation_allowance(
    factory: BuilderFactory,
    type_code:str,
    agreement_ess_ref:str,
    start_date:str|None = None
):
    """This function updates the agreement activation allowance for a given agreement and type code."""
    return await factory.update_agreement_activation_allowance(
        agreement_ess_reference=agreement_ess_ref,
        start_date=get_date(months=-5, day=1) if not start_date else start_date,
        type_code=type_code,
    )

async def add_progressive_work_resumption(
    factory: BuilderFactory,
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
        agreement_id=agreement_ess_ref,
        code="0050",
        start_date=get_date(month=2, day=15),
        end_date=get_date(month=2, day=28)
    )

    # Add progressive work resumption permissions
    await factory.update_person_progressive_work_resumption_permissions(
        person_ess_reference=person_ess_ref,
        progressive_work_resumption_permissions=[
            {
                #"initialMedicalAbsenceDate": f"{get_date(month=2, day=15)}",
                "period": {
                    "startDate": f"{get_date(month=3, day=1)}",
                    "endDate": f"{get_date(month=3, day=31)}"
                },
                "initialMedicalAbsenceOrigin": "PRIVATE",
                "initialMedicalAbsenceReason": "ILLNESS"
            }
        ],
    )

    # Add working time with progressive illness
    wt_builder = factory.create_working_times(agreement_id=agreement_ess_ref)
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
    wage_period_end_date: str | None = None,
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

async def set_region_for_employee(factory: BuilderFactory, person_id:str, region:str, start_date:str):
    """ Set the region for an employee.
        Args:
            factory: The BuilderFactory instance used to create the setup
            person_id: The ID of the person for whom to set the region
            region: The region to set for the employee (e.g., "FLEMISH_REGION", "WALLON_REGION", "BRUSSELS_REGION")
            start_date: The start date from which the region should be applicable
    """
    ee_service = EmployerEmployeeService()
    region_data = {
        "impactedPeriod": {
            "startDate": start_date,
            "endDate": ""
        },
        "belgianRegions": [
            {
            "region": region,
            "period": {
                    "startDate": start_date,
                    "endDate": ""
                }
            }
        ]
    }
    return await ee_service.v2.persons.by_id.belgian_regions.put(factory.client,person_id, region_data)

async def set_previous_social_risk_dates(client,
    setup:dict,
    wech002_start_date:str|None = None,
    wech009_start_date:str|None = None
)-> Dict:
    """
    Helper to transfer social risk dates
    """
    transferred_date = {
        "lastWech002RiskStartDate": wech002_start_date,
        "lastWech009RiskStartDate": wech009_start_date
    }
    response = await post_agreement_data(client=client,
        setup=setup,
        data=transferred_date,
        endpoint_path="transferred_social_risk_declarations"
    )
    return response

async def register_transferred_social_risk_wr(
    client,
    setup:dict,
    start_date:str,
    end_date:str
) -> Dict:
    """
    helper to transfer social risk worker record
    """
    transferred_social_risk_data = {
        "transferSocialRiskWorkerRecords":[
            {
                "nssoEmployerClassCode": "495",
                "nssoWorkerCode": "010",
                "period": {
                    "startDate": start_date,
                    "endDate": end_date
                },
                "transferSocialRiskOccupationRecord": {
                    "period": {
                        "startDate": start_date,
                        "endDate": end_date
                    },
                    "jointCommittee": "200",
                    "workingDaysSystem": 5,
                    "employmentFraction": {
                        "numerator": 40,
                        "denominator": 40
                    },
                    "contractType": "FULL_TIME",
                    "retired": False,
                    "apprenticeship": False,
                    "establishmentUnitNumber": "2123456789",
                    "contractEmploymentFraction": {
                        "numerator": 40,
                        "denominator": 40
                    }
                }
            }
        ]
    }
    response = await post_agreement_data(client=client,
            setup=setup,
            data=transferred_social_risk_data,
            endpoint_path="transferred_social_risk_worker_records"
        )
    return response

async def register_transferred_wages(
    client,
    setup,
    basic_wage:float,
    start_date:str,
    end_date:str
) -> Dict:
    """
    Helper to transfer old wages and performances
    """
    day_entry = {
        "entries" : [ 
            {
                "workTimeElementCode" : "0100",
                "numberOfHours" : 8
            }
        ],
        "medicalAbsenceEntries" : []
    }

    calculated_performances_by_day = {}
    current_date = convert_to_datetime(start_date)
    end_date_dt = convert_to_datetime(end_date)
    while current_date <= end_date_dt:
        if current_date.weekday() < 5:  # Monday=0 ... Sunday=6, skip Sat/Sun
            calculated_performances_by_day[current_date.strftime("%Y-%m-%d")] = day_entry
        current_date += timedelta(days=1)

    transferred_wage_data = {
        "baremicTaxableWagesByPeriods" : None,
        "basicWagePartsByPeriod" : [ 
        {
            "basicWagePart" : {
                "fullTimeBasicWage" : basic_wage,
                "wageType" : "MONTHLY_WAGE"
            },
            "period" : {
                "endDate" : end_date,
                "startDate" : start_date
            }
        }],
        "calculatedPerformancesByDay" : calculated_performances_by_day
    }
    logger.info(f'Will transfer wages with this payload: {transferred_wage_data}')
    response = await post_agreement_data(client=client,
                setup=setup,
                data=transferred_wage_data,
                endpoint_path="transferred_wages_and_performances"
    )
    return response

def create_day(
    day_number:int,
    employmentHour: Optional[float]=None,
    careerBreaks: Optional[Dict]=None,
    workSuspensions: Optional[Dict]=None
)-> Dict:
    """Will returns a Dict with the day info"""
    working_time = {
        "dayNumber": day_number,
        "employmentHours": employmentHour,
    }
    if careerBreaks:
        working_time["careerBreaks"] = [careerBreaks]
    if workSuspensions:
        working_time["workSuspensions"] = [workSuspensions]
    return working_time

def create_work_time(
    start_date:str,
    days:List[Dict],
    denominator:float,
    end_date:Optional[str]=None,
)-> Dict:
    """This will return a Dic with the working time"""
    return{
        "start_date": start_date, 
        "end_date": end_date,
        "referenceDate": "1990-01-01",
        "denominator": denominator,
        "days": days
    }

async def add_working_times_with_schedule(
    factory:BuilderFactory,
    agreement_id:str,
    working_schedule:List[Dict]
)->Dict:
    """This will add a list of working times to a contract"""
    wt_builder = factory.create_working_times(agreement_id=agreement_id)
    wt_builder.add_working_times(working_schedule)
    result = await wt_builder.build()
    return result
