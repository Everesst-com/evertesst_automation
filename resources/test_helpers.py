"""Shared test helper functions to reduce duplication across test files."""
import secrets
import logging
import asyncio
from typing import Optional, Dict, List, Literal

#from resources.services.todo_service import service as TodoService
from resources.services.employer_employee_service import service as EmployerEmployeeService
from resources.services.settlement_service import service as SettlementService
from resources.services.contributions_deductions_component import service as DeductionService
from resources.utils.date_helpers import get_date, convert_to_datetime, get_now, subtract_days, get_workdays_in_period, get_weekdays_in_period, determine_quarter
from resources.wage_codes import Reimbursements

from libraries.execution_exception import ExecutionException
from libraries.factory import BuilderFactory
from libraries.debt import DebtBuilder
from libraries.reimbursements import RegisterReimbursementsBuilder
from libraries.vacation_certificates import VacationCertificateBuilder, TakenVacation, EmploymentPeriod

logger = logging.getLogger(__name__)

# Constants
FULL_TIME_WAGE = 2500.0
DEFAULT_FINALIZATION_GROUP = "FG_1"
DEFAULT_WAIT_TIMEOUT = 60
DEFAULT_SLEEP_TIME = 2

def random_car_reference() -> str:
    """Generate a random car reference string."""
    return f"ev{secrets.token_hex(3)}-car1"

def random_reference(prefix: str) -> str:
    """Generate a random reference string with the given prefix."""
    return f"{prefix}{secrets.token_hex(3)}"

def create_allocation(allocation_key: str, cost_center: str, fraction: float) -> Dict:
    """This will create an allocation"""
    return {
        allocation_key: {
            cost_center: fraction
        }
    }

def create_multiple_allocation(
    allocation_key: str,
    cost_center: str,
    fraction: float,
    cost_center1:str,
    fraction1:float
) -> Dict:
    """This will create multiple allocation"""
    return {
        allocation_key: {
            cost_center: fraction,
            cost_center1: fraction1
        }
    }

def create_costCenter(cost_center:str, fraction:float) -> Dict:
    """This will create a cost center"""
    return {
        "value": cost_center,
        "decimalFraction": fraction
    }

def is_wage_code_present(wage_results: list[Dict], wage_code: str) -> bool:
    """Check if a wage code is present in the wage results."""
    for element in wage_results:
        if element.get("wageCode") == wage_code:
            return True
    return False

async def create_base_setup_onbarding(
    client,
        prefix: str,
        start_date: Optional[str] = None,
        end_date: str = "",
        wage_validation_end_date: Optional[str] = None,
        company_start_date: Optional[str] = None,
        company_end_date: Optional[str] = None,
        **kwargs
    ) -> tuple[BuilderFactory, Dict, str]:
    """
    Create a base setup with company, person, and agreement with person onboarding.

    Returns:
        Tuple of (factory, setup dict, start_date)
    """
    start_date = start_date or get_date(month=1, day=1)
    wage_validation_end_date = wage_validation_end_date or get_date(months=2, day=31)

    factory = BuilderFactory(
        client=client,
        finalization_group=kwargs.pop('finalization_group', DEFAULT_FINALIZATION_GROUP),
        global_start_date=start_date,
        global_end_date=end_date,
        skip_if_exists=True,
    )

    random_hash = secrets.token_hex(3)

    setup_kwargs = {
        'company_ess_reference': f"{prefix}{random_hash}",
        'person_ess_reference': f"w{prefix}{random_hash}",
        'agreement_type': 'employee',
        'nature_of_work': 'WHITE_COLLAR',
        'wage_validation_end_date': wage_validation_end_date,
        **kwargs
    }

    # Add company date overrides if provided
    if company_start_date is not None:
        setup_kwargs['company_start_date'] = company_start_date
    if company_end_date is not None:
        setup_kwargs['company_end_date'] = company_end_date
    logging.info(f"Creating base setup with arguments: {setup_kwargs}")

    setup = await factory.create_full_setup_with_onboarding(**setup_kwargs)
    return factory, setup, start_date

async def create_base_setup(
    client,
    prefix: str,
    start_date: Optional[str] = None,
    end_date: str = "",
    wage_validation_end_date: Optional[str] = None,
    company_start_date: Optional[str] = None,
    company_end_date: Optional[str] = None,
    **kwargs
) -> tuple[BuilderFactory, Dict, str]:
    """
    Create a base setup with company, person, and agreement.
    
    Returns:
        Tuple of (factory, setup dict, start_date)
    """
    start_date = start_date or get_date(month=1, day=1)
    wage_validation_end_date = wage_validation_end_date or get_date(months=2, day=31)

    factory = BuilderFactory(
        client=client,
        finalization_group=kwargs.pop('finalization_group', DEFAULT_FINALIZATION_GROUP),
        global_start_date=start_date,
        global_end_date=end_date,
        skip_if_exists=True,
    )
    setup_kwargs = {
        'company_ess_reference': prefix + secrets.token_urlsafe(8)[:11 - len(prefix)],
        'person_ess_reference': f"w{prefix}{secrets.token_urlsafe(8)}",
        'agreement_type': 'employee',
        'nature_of_work': 'WHITE_COLLAR',
        'wage_validation_end_date': wage_validation_end_date,
        **kwargs
    }

    # Add company date overrides if provided
    if company_start_date is not None:
        setup_kwargs['company_start_date'] = company_start_date
    if company_end_date is not None:
        setup_kwargs['company_end_date'] = company_end_date
    logging.info(f"Creating base setup with arguments: {setup_kwargs}")
    setup = await factory.create_full_setup(**setup_kwargs)

    return factory, setup, start_date

async def create_secondary_person_and_agreement(
        factory: BuilderFactory,
        company_ess_reference: str,
        wage_validation_end_date: str,
        person_ess_reference: str | None,
        agreement_type: str = "employee",
        nature_of_work: str = "WHITE_COLLAR"
) -> Dict:
    """Create a secondary person and agreement under the given company."""
    setup = await factory.create_full_setup(
        company_ess_reference=company_ess_reference,
        person_ess_reference=f"{person_ess_reference}b",
        agreement_type=agreement_type,
        nature_of_work=nature_of_work,
        wage_validation_end_date=wage_validation_end_date,
    )
    return setup

def get_triggered_at(setup: Dict):
    """Extract triggered_at timestamp from setup."""
    return convert_to_datetime(setup["wage_validation"]["results"][0]["creationTime"])

async def create_reimbursement_for_agreement(
    client,
    setup: Dict,
    reimbursement_code:int,
    amount:int,
    start_date:str,
    end_date:str | None = None
) -> Dict:
    """
    This will create a reimbursement for an agreement.
    
    :param client: The API Client
    :param setup: The agreement setup dict
    :param reimbursement_code: The reimbursement code.
    :param amount: The amount to be reimbursed.
    :param start_date: The start date of the reimbursement period.
    :param end_date: The end date of the reimbursement period.
    :return: The response from the reimbursement service.
    """
    builder = RegisterReimbursementsBuilder(client)
    result = await builder.set_reimbursement_for_agreement(
        setup=setup,
        start_date=start_date,
        end_date=end_date,
        amount=amount,
        code=Reimbursements(reimbursement_code)
    )
    return result

async def create_debt_for_person(
    client,
    person_ess_reference: str,
    debt_ess_reference: str,
    mannerOfCalculation: Literal[
        'mannerOfCalculationWithScales',
        'mannerOfCalculationWithFixedAmount',
        'mannerOfCalculationWithFullSubjectToDebt'
    ],
    juridicalProcedure: Literal[
        'wageConfiscation',
        'activeWageDelegation',
        'overdueWageDelegation',
        'authenticWageTransfer',
        'privateDeedWageTransfer'
    ],
    startDate: str,
    wageConfiscationState:Literal["retaining","executive"]|None = None,
    startAmount: int = 1500,
    numberOfDependentChildren: int = 0,
    objected: bool = False,
    collective_debt: bool = False,
    significationDate: Optional[str] = None
) -> Dict:
    """
    Create a debt for the person using the DebtBuilder.
    
    :param client: The API Client
    :param person_ess_reference: The ESS reference of the person
    :param debt_ess_reference: The ESS reference for the debt
    :param mannerOfCalculation: The manner of calculation for the debt
    :param juridicalProcedure: The juridical procedure for the debt
    :param startDate: The start date of the debt
    :param startAmount: The start amount of the debt
    :param numberOfDependentChildren: The number of dependent children for the debt
    :param objected: Whether the debt is objected or not
    :param collective_debt: Whether the debt is a collective debt settlement or not
    :param significationDate: The date when the debt was signified
    :return: The response from the debt creation
    """
    builder = DebtBuilder(client, person_ess_reference, debt_ess_reference)
    result = await builder.create_debt(
        mannerOfCalculation=mannerOfCalculation,
        juridicalProcedure=juridicalProcedure,
        startDate=startDate,
        startAmount=startAmount,
        numberOfDependentChildren=numberOfDependentChildren,
        objected=objected,
        collective_debt=collective_debt,
        wageConfiscationState=wageConfiscationState,
        significationDate=significationDate
    )
    return result

async def create_invalid_setup(
    client,
    start_date:str,
    company_ess_ref: str,
    person_ess_ref: str
) -> tuple[BuilderFactory, Dict, str]:
    """
    This will create a base setup with an invalid imposed wage element.
    
    :param client: The API client
    :param start_date: The start date for the setup
    :type start_date: str
    :param company_ess_ref: The company ESS reference
    :type company_ess_ref: str
    :param person_ess_ref: The person ESS reference
    :type person_ess_ref: str
    :return: The factory, setup dict, and start date
    :rtype: tuple[BuilderFactory, Dict, str]
    """
    factory = BuilderFactory(
        client=client,
        finalization_group="FG_1",
        global_start_date=start_date,
        global_end_date="",
        skip_if_exists=True,
    )

    # Build setup with invalid imposed wage element
    company = await factory.build_and_track_company(
        company_ess_reference=company_ess_ref,
        skip_if_exists=True,
    )
    person = await factory.build_and_track_person(
        company_id=company["company_id"],
        person_ess_reference=person_ess_ref,
        skip_if_exists=True,
    )
    agreement = await factory.build_and_track_agreement(
        person_id=person["person_id"],
        company_id=company["company_id"],
        service_group_id=company["contract_data"]["serviceGroups"][0]["serviceGroupId"],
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
    result = {
        "company": company,
        "person": person,
        "agreement": agreement,
    }
    return factory, result, start_date

async def add_career_break(
    factory:BuilderFactory,
    agreement_id:str,
    start_date:str,
    end_date:str
) -> Dict:
    """This will add a career break"""
    wt_builder = factory.create_working_times(agreement_id=agreement_id)
    wt_builder.add_working_time(
        start_date=start_date,
        end_date=end_date,
        days=[
            {"dayNumber": i, "employmentHours": 8,
             **({"careerBreaks": [{"type": "PART_TIME_PARENTAL_LEAVE", "hours": 8}]} if i == 3 else {})}
            if i < 6 else {"dayNumber": i}
            for i in range(1, 8)
        ],
        denominator=40.0,
    )
    result = await wt_builder.build()
    return result

async def add_involuntary_part_times(
    factory:BuilderFactory,
    person_ess_reference:str,
    agreement_id:str
) -> Dict:
    """This will add involuntary part time"""
    await factory.update_person_involuntary_part_times(
        person_ess_reference=person_ess_reference,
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
    wt_builder = factory.create_working_times(agreement_id)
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
    return result

async def add_progressive_work_resumption(
    factory:BuilderFactory,
    agreement_id:str,
    person_ess_ref:str,
    add_initial_period:bool = False,
    start_agreement_date:str | None = None,
    start_ill_date:str | None = None,
    end_ill_date:str | None = None,
    start_pwr_date:str | None = None,
    end_pwr_date:str | None = None
) -> Dict:
    """ this will add progressive work resumption"""
    if not start_ill_date:
        start_ill_date = get_date(months=-4, day=15)
    if not end_ill_date:
        end_ill_date = get_date(months=-4, day=15)
    if not start_pwr_date:
        start_pwr_date = get_date(months=-4, day=1)
    if not end_pwr_date:
        end_pwr_date = get_date(months=-4, day=31)

    start_resume_date = subtract_days(start_ill_date, -1)
    start_new_wt_date = subtract_days(start_pwr_date, 1)
    # Add illness performance
    perf_builder = factory.create_performances(
        agreement_id=agreement_id,
        agreement_type="employee",
    )
    perf_builder.add_performance(
        start_date=start_ill_date,
        end_date=end_ill_date,
        code="0050",
    )
    await perf_builder.build()

    # Add progressive work resumption permissions
    await factory.update_person_progressive_work_resumption_permissions(
        person_ess_reference=person_ess_ref,
        progressive_work_resumption_permissions=[
            {
                "initialMedicalAbsenceDate": start_ill_date,
                "period": {
                    "startDate": start_resume_date,
                    "endDate": start_resume_date
                },
                "initialMedicalAbsenceOrigin": "PRIVATE",
                "initialMedicalAbsenceReason": "ILLNESS"
            }
        ],
    )

    # Add working time with progressive illness
    wt_builder = factory.create_working_times(agreement_id=agreement_id)
    if add_initial_period and start_agreement_date:
        wt_builder.add_working_time(
            start_date=start_agreement_date,
            end_date=start_new_wt_date,
            days=[{"dayNumber": i, "employmentHours": 8} if i < 6 else {"dayNumber": i} for i in range(1, 8)],
            denominator=40.0,
        )
    wt_builder.add_working_time(
        start_date=start_pwr_date,
        end_date=end_pwr_date,
        days=[
            {
                "dayNumber": i,
                "employmentHours": 8,
                **({"medicalAbsenceOfProgressiveWorkResumption": {
                    "type": "PROGRESSIVE_PRIVATE_ILLNESS",
                    "hours": 8
                }} if i in [1, 3, 5] else {})
            } if i < 6 else {"dayNumber": i}
            for i in range(1, 8)
        ],
        denominator=40.0,
    )
    result = await wt_builder.build()
    return result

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

def create_working_time(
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

async def add_performance(
    factory:BuilderFactory,
    agreement_ess_ref:str
) -> Dict:
    """This will add the performance code 0050"""
    perf_builder = factory.create_performances(
        agreement_id=agreement_ess_ref,
        agreement_type="employee",
    )
    perf_builder.add_performance(
        start_date=get_date(month=4, day=1),
        end_date=get_date(month=4, day=30),
        code="0050",
    )
    result = await perf_builder.build()
    await asyncio.sleep(1)
    return result

async def add_working_times(factory:BuilderFactory, agreement_ess_ref:str) -> Dict:
    """This will add working times"""
    # Add working time schedules
    wt_builder = factory.create_working_times(agreement_id=agreement_ess_ref)

    wt_builder.add_simple_weekly_schedule(
        start_date=get_date(month=1, day=1, years=-1),
        end_date=get_date(month=6, day=30, years=-1),
        hours_per_day={1: 8.0, 2: 8.0, 3: 8.0, 4: 8.0, 5: 8.0, 6: None, 7: None},
        denominator=40.0,
    )
    wt_builder.add_simple_weekly_schedule(
        start_date=get_date(month=7, day=1, years=-1),
        end_date=get_date(month=8, day=31, years=-1),
        hours_per_day={1: 4.0, 2: 4.0, 3: None, 4: 4.0, 5: 4.0, 6: None, 7: None},
        denominator=40.0,
    )
    result = await wt_builder.build()
    return result

async def add_wage_elements(
    factory:BuilderFactory,
    agreement_ess_ref:str,
    wage_element_code:str,
    base_amount:float | None = None,
    result:float| None = None,
    unitAmount:float| None = None,
    units:float| None = None
) -> Dict:
    """this will add an wage element"""
    return await factory.update_agreement_imposed_gross_wage_elements(
        agreement_ess_reference=agreement_ess_ref,
        wage_elements=[{
            "code": wage_element_code, 
            "baseAmount": base_amount,
            "imposedResult": result,
            "unitAmount": unitAmount,
            "units":units
        }]
    )

async def change_basic_wage_for_agreement(
    factory:BuilderFactory,
    agreement_ess_ref:str, new_wage:float
) -> Dict:
    """This will change wage"""
    return await factory.update_agreement_basic_wages(
        agreement_ess_reference=agreement_ess_ref,
        full_time_basic_wage=new_wage
    )

async def get_company_endpoint(endpoint_path: str):
    """
    Get the correct company endpoint.

    :param endpoint_path: Path to endpoint (e.g., "basic_wages", "working_times")
    """
    service_path = EmployerEmployeeService.v2.companies
    # Handle nested paths like "financial_products.stock_options"
    endpoint_parts = endpoint_path.split('.')
    endpoint = service_path.by_id
    for part in endpoint_parts:
        endpoint = getattr(endpoint, part)
    logger.info(f"Using company endpoint: {endpoint}")
    return endpoint

async def put_company_data(client, setup: Dict, endpoint_path: str, data: Dict):
    """
    Helper to PUT data to a company endpoint.
    :param client: Test client
    :type client: APIClient
    :param setup: Setup dict containing company reference
    :type setup: Dict
    :param endpoint_path: Path to endpoint (e.g., "basic_wages")
    :type endpoint_path: str
    :param data: Data to send
    :type data: Dict
    :return: Response object
    :rtype: Dict
    """
    company_reference = setup["company"]["company_id"]
    endpoint = await get_company_endpoint(endpoint_path)
    return await endpoint.put(client, company_reference, data=data)

async def get_agreement_endpoint(setup: Dict, endpoint_path: str):
    """
    Get the correct service endpoint based on agreement type.
    
    Args:
        setup: Agreement setup dict
        endpoint_path: Path to endpoint (e.g., "basic_wages", "working_times")
        
    Returns:
        Endpoint object
    """
    is_flexi = setup["agreement"].get("is_flexi", False)
    agreement_type = setup["agreement"].get("agreement_type", "employee")
    logger.info(f'Agreement Type: {agreement_type}, Is Flexi: {is_flexi}')
    if is_flexi:
        service_path = EmployerEmployeeService.v2.occasional_employee_agreements
    elif agreement_type.upper() == "MANAGING_DIRECTOR":
        service_path = EmployerEmployeeService.v2.managing_director_agreements
    elif agreement_type == "IBO":
        service_path = EmployerEmployeeService.v2.individual_vocational_training_agreements
    else:
        service_path = EmployerEmployeeService.v2.structural_employee_agreements
    logger.info(f"Using service path: {service_path}")
    # Handle nested paths like "financial_products.stock_options"
    endpoint_parts = endpoint_path.split('.')
    endpoint = service_path.by_id
    for part in endpoint_parts:
        endpoint = getattr(endpoint, part)
    logger.info(f'using endpoint: {endpoint}')
    return endpoint

async def put_agreement_data(client, setup: Dict, endpoint_path: str, data: Dict):
    """
    Helper to PUT data to an agreement endpoint.
    
    Args:
        client: Test client
        setup: Agreement setup dict
        endpoint_path: Path to endpoint (e.g., "basic_wages")
        data: Data to send
        
    Returns:
        Response object
    """
    agreement_reference = setup["agreement"]["agreement_id"]
    endpoint = await get_agreement_endpoint(setup, endpoint_path)
    return await endpoint.put(client, agreement_reference, data=data)

async def post_agreement_data(client, setup: Dict, endpoint_path: str, data: Dict):
    """
    Helper to POST data to an agreement endpoint.

    Args:
        client: Test client
        setup: Agreement setup dict
        endpoint_path: Path to endpoint (e.g., "basic_wages")
        data: Data to send
        
    Returns:
        Response object
    """
    agreement_reference = setup["agreement"]["agreement_id"]
    endpoint = await get_agreement_endpoint(setup, endpoint_path)
    return await endpoint.post(client, agreement_reference, data=data)

async def set_stock_options(client,
    setup:Dict,
    calculationDate:str,
    value:int,
    taxWithholdingAtSource:int,
    valuatedPercentage:int
) -> Dict:
    """
    Helper to set stock options for an agreement.

    :param client: Test client
    :param setup: Agreement setup dict
    :param calculationDate: The date for stock option calculation
    :param value: The value of the stock options
    :param taxWithholdingAtSource: The tax withholding at source percentage
    :param valuatedPercentage: The valuated percentage of the stock options
    :return: Response object from the PUT request
    """
    response = await put_agreement_data(client, setup, "financial_products.stock_options", {
        "stockOptionsByPeriod": [
        {
            "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
            "stockOptions": [{
                "calculationDate": calculationDate, "value": value,
                "taxWithholdingAtSource": taxWithholdingAtSource, "valuatedPercentage": valuatedPercentage,
                "definition": "STOCK_OPTION_OUTSIDE_STOCK_OPTION_LAW"
            }]
        }
        ]
    })
    return response

async def set_cost_allocation(
    client,
    setup:Dict,
    allocation:Dict
) -> Dict:
    """
    Helper to set cost allocation for an agreement.

    :param client: Test client
    :param setup: Agreement setup dict
    :param allocation: allocation dict containing 
        cost center and fraction, e.g. {"BlueColor":{"costCenter1": 0.5, "costCenter2": 0.5}}
    :return: Response object from the PUT request
    """
    response = await put_agreement_data(client, setup, "financial_allocation_rules", {
        "impactedPeriod": {"startDate": "", "endDate": ""},
        "financialAllocationRules":[
            {
                "period": {"startDate": get_date(month=1, day=1), "endDate": ""},
                "allocations":allocation
            }
        ]
    })
    return response

async def set_accounting_division(client,
    setup:Dict,
    accountingOrganization:str,
    accountingProfile:str,
    cost_centers:List[Dict]
):
    """
    Helper to set accounting division for an agreement.

    :param client: Test client
    :param setup: Agreement setup dict
    :param accountingOrganization: The accounting organization identifier
    :param accountingProfile: The accounting profile identifier
    :param cost_centers: List of cost center identifiers
    :return: Response object from the PUT request
    """
    response = await put_agreement_data(client, setup, "accounting_divisions", {
        "period": {"startDate": "", "endDate": ""},
        "accountingDivisions": [
            {
                "accountingOrganization": accountingOrganization,
                "accountingProfile": accountingProfile,
                "costCenters": cost_centers,
                "period": {"startDate": get_date(month=1, day=1), "endDate": ""}
            }
        ]
    })
    return response

async def enable_IPA_for_company(
    client,
    setup: Dict,
    start_date: str,
    end_date: Optional[str] = None
) -> Dict:
    """
    Helper to enable IPA for a company.

    :param client: Test client
    :param setup: Setup dict containing company reference
    :param start_date: The start date for IPA
    :param end_date: The end date for IPA (optional)
    :return: Response object from the PUT request
    """
    ipa_data = {
        "impactedPeriod": {
            "startDate": start_date,
            "endDate": end_date or "",
        },
        "fiscalExemptionRightsKmoIpa":[
            {
                "period": {
                    "startDate": start_date,
                    "endDate": end_date or "",
                }
            }
        ]
    }

    response = await put_company_data(
        client,
        setup,
        "fiscal_information.fiscal_exemption_rights.fiscal_exemption_rights_kmo_ipa",
        ipa_data
    )
    return response

async def add_commute_to_contract(
    client,
    setup: Dict,
    commute:str,
    start_date: str,
    end_date: Optional[str] = None,
    distance:int= 15
) -> Dict:
    """
    Helper for adding commute to contract
    """
    commute_data={
        "impactedPeriod": {
            "startDate": start_date,
            "endDate": end_date or "",
        },
        "commutes":[
            {
                "distance": distance,
                "payoutRate": 100,
                "frequency": "WORKING_DAYS",
                "period": {
                    "startDate": start_date,
                    "endDate": end_date or ""
                },
                "rateType": "MONTH",
                "calculationMethod": "DAILY_AMOUNT_IN_5_DAY_WEEK",
                "transportType": commute
            }
        ]
    }
    response = await put_agreement_data(client, setup, "commutes", commute_data)
    return response

def create_taken_vacation(start_date:str,
        end_date:str,
        employment_fraction_numerator:int,
        employment_fraction_denominator:int,
        taken_hours:int = 0
) -> TakenVacation:
    """
    Helper to create a TakenVacation object.
    :param start_date: The start date of the taken vacation
    :param end_date: The end date of the taken vacation
    :param employment_fraction_numerator: The numerator of the employment fraction
    :param employment_fraction_denominator: The denominator of the employment fraction
    :param taken_hours: The number of hours taken for the vacation (default is 0)
    :return: A TakenVacation object
    """
    takenVacation = TakenVacation(
        start_date=start_date,
        end_date=end_date,
        employment_fraction_numerator=employment_fraction_numerator,
        employment_fraction_denominator=employment_fraction_denominator,
        taken_vacation_hours=taken_hours
    )
    return takenVacation

def create_employment_period(
    start_date:str,
    end_date:str,
    employment_fraction_numerator: int,
    employment_fraction_denominator: int,
    nonAssimilatedHours: int = 0,
    youthAndSeniorVacationHours: int = 0,
)-> EmploymentPeriod:
    """
    Will create an employment period
    """
    return EmploymentPeriod(
        start_date = start_date,
        end_date = end_date,
        employment_fraction_denominator = employment_fraction_denominator,
        employment_fraction_numerator = employment_fraction_numerator,
        non_assimilated_hours = nonAssimilatedHours,
        youth_and_senior_vacation_hours = youthAndSeniorVacationHours
    )

async def add_vacation_certificate(
    client,
    setup: Dict,
    start_date: str,
    end_date: str,
    vacation_ess_ref: str,
    employment_period: List[EmploymentPeriod],
    is_blue_collar: bool = False,
    blue_collar_information: Dict = None,
    whiteCollarInformation: Dict = None,
    taken_vacations: List[TakenVacation] = None
) -> Dict:
    """
    Helper for adding a vacation certificate to an agreement.
    """
    builder = VacationCertificateBuilder(client)
    result = await builder.build(
        employee_ref = setup["person"]["person_id"],
        start_date = start_date,
        end_date = end_date,
        vacation_ess_ref = vacation_ess_ref,
        employments = employment_period,
        is_blue_collar=is_blue_collar,
        whiteCollarInformation = whiteCollarInformation,
        blue_collar_information = blue_collar_information,
        taken_vacations = taken_vacations
    )
    return result

async def impose_advances(
    client,
    setup: Dict,
    amount: float,
    start_date: str,
    end_date: str|None = None,
) -> Dict:
    """
    Helper for imposing advances on an agreement.
    setup: The agreement setup dict
    amount: The amount to be imposed as advance
    start_date: The start date of the imposed advance
    end_date: The end date of the imposed advance (optional)
    """
    imposed_advances = {
        "period": {
            "startDate": start_date,
            "endDate": end_date
        },
        "imposedWageAdvances": [
            {
                "period": {
                    "startDate": start_date,
                    "endDate": end_date
                },
                "amount": amount,
            }
        ]
    }
    response_imposed_wage = await put_agreement_data(client, setup, "imposed_wage_advances", imposed_advances)
    if response_imposed_wage.status !=  204:
        raise ExecutionException(f"Failed to impose advances: {response_imposed_wage.status} - {response_imposed_wage.text}")

    return response_imposed_wage

async def create_all_possible_wage_advances_settlements(client, start_date: str, wageCalculationIds: List[str]) -> Dict:
    """
    Helper for creating wage advances settlements using the as good as possible way.
    """
    #post settlement
    settlement_data = {
        "paymentExecutionDate":  start_date,
        "wageCalculationIds": wageCalculationIds
    }
    logger.info(f"Creating wage advances settlements with data: {settlement_data}")
    response = await SettlementService.v1.wage_advances_settlements.all_possible_wage_calculations.post(client,settlement_data)
    if response.status !=201:
        raise ExecutionException(f"Failed to post settlement: {response.status} - {response.text}")

    return response

async def create_all_wage_advances_settlements(client, start_date: str, wageCalculationIds: List[str]) -> Dict:
    """
    Helper for creating wage advances settlements using the all or nothing way.
    """
    #post settlement
    settlement_data = {
        "paymentExecutionDate":  start_date,
        "wageCalculationIds": wageCalculationIds
    }
    logger.info(f"Creating wage advances settlements with data: {settlement_data}")
    response = await SettlementService.v1.wage_advances_settlements.all_wage_calculations.post(client,settlement_data)
    if response.status !=201:
        raise ExecutionException(f"Failed to post settlement: {response.status} - {response.text}")

    return response

async def add_commute_to_agreement(
    client,
    setup: Dict,
    start_date:str,
    commute_type:str,
    distance:int,
    rate_type: Literal['MONTH','WEEK','QUARTER','YEAR'],
    calculation_method: Literal['MONTHLY_AMOUNT','DAILY_AMOUNT_IN_6_DAY_WEEK','DAILY_AMOUNT_IN_5_DAY_WEEK'],
    pay_out_rate:float = 100,
    frequency:Literal['WORKING_DAYS'] = 'WORKING_DAYS',
    end_date:Optional[str]=None,
) -> Dict:
    """
    Helper for setting the commute to an agreement
    """
    commute_data={
        "impactedPeriod": {
            "startDate": start_date,
            "endDate": end_date or "",
        },
        "commutes": [
            {
                "distance": distance,
                "payoutRate": pay_out_rate,
                "frequency": frequency,
                "period": {
                    "startDate": start_date,
                    "endDate": end_date or "",
                },
                "rateType": rate_type,
                "calculationMethod": calculation_method,
                "transportType": commute_type
            }
        ]
    }
    result = await put_agreement_data(client=client, setup=setup,endpoint_path="commutes",data=commute_data)
    return result

async def add_bicycle_allowances(
    client,
    setup: Dict,
    start_date:str,
    distance:int,
    end_date:Optional[str]=None
) -> Dict:
    """
    Helper to add bicyle allowance for an agreement

    """
    add_bicyle_data= {
        "period": {
            "startDate": start_date,
            "endDate": end_date or "",
        },
        "bicycleAllowances": [
            {
                "distance": distance,
                "period": {
                    "startDate": start_date,
                    "endDate": end_date or "",
                }
            }
        ]
    }
    response = await put_agreement_data(client=client, setup=setup, endpoint_path="bicycle_allowances", data=add_bicyle_data)
    return response

async def terminate_agreement(
    client,
    setup: Dict,
    start_date: str,
    termination_date: str,
    termination_reason: Literal[
        'NOTICE_BY_EMPLOYER',
        'NOTICE_BY_EMPLOYEE',
        'TERMINATION_BY_EMPLOYEE',
        'MUTUAL_AGREEMENT',
        'TERMINATION_BY_EMPLOYER_URGENT_REASON',
        'TERMINATION_BY_EMPLOYEE_URGENT_REASON',
        'FORCE_MAJEURE_OR_DEATH',
        'RETIREMENT',
        'TERMINATION_BY_EMPLOYER'],
    public_holiday_after_termination: list[str] | None = None,

) -> Dict:
    """
    Helper to terminate an agreement.

    :param client: Test client
    :param setup: Agreement setup dict
    :param termination_date: The date of termination
    :param termination_reason: The reason for termination
    :return: Response object from the PUT request
    """
    termination_data = {
        "structuralEmploymentPeriod":{
            "contractualStartDate": start_date,
            "@type": "undefinedStructuralEmploymentPeriod",
            "contractualEndDate": termination_date,
            "termination":{
                "@type": "structuralEmploymentPeriodTermination",
                "date": termination_date,
                "publicHolidaysAfterTermination": public_holiday_after_termination or [],
                "reason": termination_reason
            }
        }
    }
    response = await put_agreement_data(client, setup, "structural_employment_period", termination_data)
    return response

async def start_new_agreement(
    factory:BuilderFactory,
    agreement_ess_ref:str,
    start_date: str,
    **kwargs
)-> Dict:
    """
    Helper to start a new agreement for the same person and company.
    """
    return await factory.create_second_agreement(agreement_ess_ref, start_date, **kwargs)

async def change_seniority_date(
    client,
    setup: Dict,
    seniority_date:str
) -> Dict:
    """
    helper to change the seniority date on a contract
    """
    change_data = {
        "period": {
            "startdate": None,
            "enddate": None
        },
        "fictitiousSeniorityDates": [
            {
                "period": {
                    "startdate": None,
                    "enddate": None
                },
                "date": seniority_date
            }
        ]
    }
    responce = await put_agreement_data(client, setup, "fictitious_seniority_dates", change_data)
    return responce

async def create_group_insurance(
    client,
    setup: Dict,
    start_date:str,
    amount:float,
    accounting_organisation:str,
):
    """
    Helper to create a group insurance for a company.
    """
    quarter = determine_quarter(start_date)
    request_data = {
        "essReference":setup["company"]["company_ess_reference"],
        "nssoEmployerClassCode":"210",
        "amount": f"{amount:.2f}",
        "quarter": quarter,
        "accountingOrganisation": accounting_organisation
    }
    request = await DeductionService.v1.group_insurance_contributions.post(client, request_data)
    return request
