import asyncio
#import secrets
import logging
from typing import Dict, List
from datetime import timedelta
from libraries.factory import BuilderFactory

from resources.services.social_risk_declaration_service import service as SocialRiskDeclarationService
from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.utils.date_helpers import convert_to_datetime, get_date, get_performance_period, get_end_of_month
from resources.wage_codes import PerformanceCode
from resources.test_helpers import post_agreement_data
from resources.utils.json_helpers import find_object_by_key_value

logger = logging.getLogger(__name__)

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
    try:
        perfcode = PerformanceCode()
        performance = perfcode.get_performance_code_by_value(code)
    except ValueError as e:
        logger.info(f"Error occurred while fetching performance code: {e}")
        performance = code  # Use the provided code directly if not found in PerformanceCode
    logger.info(f"Adding performance with code: {performance}, start_date: {start_date}, end_date: {end_date}, hours: {hours}")
    perf_builder.add_performance(
        start_date=start_date,
        end_date=end_date,
        code=performance,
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

async def create_working_time_without_career_break(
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
        error_filter="",  # required by the spec, empty means no error filtering
        ssin=person_ssin,
        company_ess_reference=company_ess_ref,
        scenario_subrisks=scenario_subrisks,
    )
    if declarations.body.get("content", None) is None:
        return declarations.body
    return declarations.body.get("content", [])

def get_declaration_id_by_scenario(declarations: List[Dict], scenario: str) -> str:
    """Return the declaration ID for the requested scenario."""
    for declaration in declarations:
        declaration_detail = declaration.get("declarationDetail")
        if declaration_detail and declaration_detail.get("scenario") == scenario:
            declaration_id = declaration.get("declarationId")
            if declaration_id:
                return declaration_id
            raise ValueError(f"Declaration for scenario {scenario} has no declarationId")
    raise ValueError(f"No declaration found for scenario {scenario}")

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
        error_filter="",# This means no filter is applied
        company_ess_reference=company_ess_ref,
        scenario_subrisks=scenario_subrisks,
    )

    assert declarations_result.body.get("totalElements") == len(expected_scenarios)
    declarations = declarations_result.body.get("content")

    for scenario, expected_subrisk in expected_scenarios.items():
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

async def wech_details(client, scenario:str, asr_id:str) -> Dict:
    """
    Helper to get the details of a specific ASR scenario
    """
    response = await SocialRiskDeclarationService.v1.wech.by_scenario.by_id.get(client, scenario=scenario, id=asr_id)
    return response.body
