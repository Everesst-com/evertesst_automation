"""Shared test helper functions to reduce duplication across test files."""
import secrets
import logging
import asyncio

from typing import Optional, Dict, List, Literal

from resources.actions.wages import WageProcessWorkflow
from resources.utils.date_helpers import get_date, convert_to_datetime, get_now, subtract_days
from resources.wage_codes import Reimbursements

from services.todo_service import service as TodoService
from services.employer_employee_service import service as EmployerEmployeeService
from services.wage_document_component import service as WageDocumentComponentService

from libraries.factory import BuilderFactory
from libraries.debt import DebtBuilder
from libraries.reimbursements import RegisterReimbursementsBuilder

logger = logging.getLogger(__name__)

# Constants
FULL_TIME_WAGE = 2500.0
DEFAULT_FINALIZATION_GROUP = "FG_1"
DEFAULT_WAIT_TIMEOUT = 60
DEFAULT_SLEEP_TIME = 2

def random_car_reference() -> str:
    """Generate a random car reference string."""
    return f"ev{secrets.token_hex(2)}-car1"

def random_reference(prefix: str) -> str:
    """Generate a random reference string with the given prefix."""
    return f"{prefix}{secrets.token_hex(2)}"

def create_allocation(allocation_key: str, cost_center: str, fraction: float) -> Dict:
    return {
        allocation_key: {
            cost_center: fraction
        }
    }

def create_multiple_allocation(allocation_key: str, cost_center: str, fraction: float, cost_centers1:str, fraction1:float) -> Dict:
    return {
        allocation_key: {
            cost_center: fraction,
            cost_centers1: fraction1
        }
    }

def create_costCenter(cost_center:str, fraction:float) -> Dict:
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
    
    random_hash = secrets.token_hex(2)
    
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
    setup = await factory.create_full_setup(**setup_kwargs)
    
    return factory, setup, start_date

async def create_secondary_person_and_agreement(factory: BuilderFactory, company_ess_reference: str, wage_validation_end_date: str,
        person_ess_reference: str | None, 
        agreement_type: str = "employee",
        nature_of_work: str = "WHITE_COLLAR") -> Dict:
    """Create a secondary person and agreement under the given company."""
    setup = await factory.create_full_setup(
        company_ess_reference=company_ess_reference,
        person_ess_reference=f"{person_ess_reference}b",
        agreement_type=agreement_type,
        nature_of_work=nature_of_work,
        wage_validation_end_date=wage_validation_end_date,
    )
    return setup

async def wait_for_calculation_and_validate(
    wage_workflow: WageProcessWorkflow,
    wage_period_end_date: str,
    triggered_at,
    timeout_seconds: int = DEFAULT_WAIT_TIMEOUT,
) -> tuple[List[Dict], Dict]:
    """
    Wait for new wage calculation and validate results.
    
    Returns:
        Tuple of (new_results, validation)
    """
    new_results = await wage_workflow.wait_for_new_calculation(
        wage_period_end_date=wage_period_end_date,
        triggered_at=triggered_at,
        timeout_seconds=timeout_seconds,
        poll_interval_seconds=2,
    )

    validation = await wage_workflow.validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )
    
    return new_results, validation

async def finalize_wages(
    wage_workflow: WageProcessWorkflow,
    wage_period_end_date: str,
    start_date: str,
    finalization_type: Optional[str] = None,
    cancel: bool = False
) -> Dict:
    """Finalize wages and return result."""
    finalization_result = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
        finalization_type=finalization_type,
        cancel=cancel,
    )
    return finalization_result

async def verify_events(events_workflow, **kwargs) -> List[Dict]:
    """Get events - caller should verify them."""
    if 'wage_calculation_id' in kwargs:
        events = await events_workflow.get_wage_calculation_public_events(**kwargs)
    else:
        events = await events_workflow.get_employer_social_security_public_events(**kwargs)
    
    return events

def get_triggered_at(setup: Dict):
    """Extract triggered_at timestamp from setup."""
    return convert_to_datetime(setup["wage_validation"]["results"][0]["creationTime"])

async def verify_todo_event(client, event_type: str, entity_id: str, expected_field: str) -> Dict:
    """
    Find and verify a TODO validation event.
    
    Args:
        client: Test client
        event_type: Type of event (e.g., "PersonValidatedPublicEvent")
        entity_id: ID of the entity (person_id, company_id, agreement_ess_reference, etc.)
        expected_field: Expected valueByKey in validation error
        
    Returns:
        The found event
        
    Raises:
        AssertionError if event not found or field doesn't match
    """
    todo_events = await TodoService.test_support.public_events.get(client)
    
    # Determine the ID field name based on event type
    if "Person" in event_type:
        id_field = "personId"
    elif "Company" in event_type and "CompanyCar" not in event_type:
        id_field = "companyId"
    elif "CompanyCar" in event_type:
        id_field = "companyCarId"
    else:
        # Most agreement-related events use agreementEssReference
        id_field = "agreementEssReference"
    
    test_event = next((e for e in todo_events 
            if e["@type"] == event_type 
            and e.get(id_field) == entity_id), None)
    
    assert test_event, f"Event {event_type} not found for {id_field}={entity_id}"
    assert test_event["validationErrors"], "No validation errors in event"
    assert expected_field in test_event["validationErrors"][0]["valueByKey"], \
        f"Expected field {expected_field}, got {test_event['validationErrors'][0]['valueByKey'][0]}"

    return test_event

async def get_todo_events(client) -> List[Dict]:
    """Get all TODO events from the service."""
    response = await EmployerEmployeeService.test_support.public_events.payload.get(client)
    return response.body

def find_todo_event(todo_events: List[Dict], event_type: str, entity_id: str, id_field: Optional[str] = None) -> Dict:
    """
    Find a specific TODO event in a list of events.
    
    Args:
        todo_events: List of TODO events
        event_type: Type of event to find
        entity_id: ID of the entity
        
    Returns:
        The found event or None
    """
    # Determine the ID field name based on event type
    if id_field is None:
        if "Person" in event_type:
            id_field = "personId"
        elif "Company" in event_type and "CompanyCar" not in event_type:
            id_field = "companyId"
        elif "CompanyCar" in event_type:
            id_field = "companyCarId"
        elif "Agreement" in event_type or "agreement" in event_type.lower():
            id_field = "agreementEssReference"
        else:
            raise ValueError(f"Cannot deduce id_field for event_type '{event_type}'. Please provide id_field parameter.")
    
    return next((e for e in todo_events 
                if e["@type"] == event_type 
                and e.get(id_field) == entity_id), None)

async def create_structural_agreement_reimbursement(client,structural_employee_agreement:str, reimbursement_code:int, amount:int, start_date:str, end_date:str | None = None) -> Dict:
    """
    This will create a reimbursement for a structural employee agreement.
    
    :param client: The API Client
    :param structural_employee_agreement: The structural employee agreement identifier
    :type structural_employee_agreement: str
    :param reimbursement_code: The reimbursement code.
    :type reimbursement_code: int
    :param amount: The amount to be reimbursed.
    :type amount: int
    :param start_date: The start date of the reimbursement period.
    :type start_date: str
    :param end_date: The end date of the reimbursement period.
    :type end_date: str | None
    :return: The response from the reimbursement service.
    :rtype: Dict
    """
    builder = RegisterReimbursementsBuilder(client)
    result = await builder.get_structural_employee_agreements_reimbursement(structural_employee_agreement)
    logger.info(f"Existing reimbursements: {result}")
    
    result = await builder.set_structural_employee_agreements_reimbursement(
        agreement_id=structural_employee_agreement,
        start_date=start_date,
        end_date=end_date,
        amount=amount,
        code=Reimbursements(reimbursement_code)
    )

    return result

async def create_managing_director_reimbursement(
    client, 
    employee_agreement:str, 
    reimbursement_code:int, 
    amount:int, 
    start_date:str, 
    end_date:str | None = None
) -> Dict:
    """
    This will create a reimbursement for a managing director agreement.
    
    :param client: The API Client
    :param employee_agreement: The managing director agreement identifier
    :type employee_agreement: str
    :param reimbursement_code: The reimbursement code.
    :type reimbursement_code: int
    :param amount: The amount to be reimbursed.
    :type amount: int
    :param start_date: The start date of the reimbursement period.
    :type start_date: str
    :param end_date: The end date of the reimbursement period.
    :type end_date: str | None
    :return: The response from the reimbursement service.
    :rtype: Dict
    """
    builder = RegisterReimbursementsBuilder(client)
    result = await builder.get_managing_director_agreements_reimbursement(employee_agreement)
    logger.info(f"Existing reimbursements: {result}")

    result = await builder.set_managing_director_agreements_reimbursement(
        agreement_id=employee_agreement,
        start_date=start_date,
        end_date=end_date,
        amount=amount,
        code=Reimbursements(reimbursement_code)
    )

    return result

async def create_student_reimbursement(client, 
    employee_agreement:str, 
    reimbursement_code:int, 
    amount:int, 
    start_date:str, 
    end_date:str | None = None) -> Dict:
    """
    This will create a reimbursement for a student agreement.
    
    :param client: The API Client
    :param employee_agreement: The student agreement identifier
    :type employee_agreement: str
    :param reimbursement_code: The reimbursement code.
    :type reimbursement_code: int
    :param amount: The amount to be reimbursed.
    :type amount: int
    :param start_date: The start date of the reimbursement period.
    :type start_date: str
    :param end_date: The end date of the reimbursement period.
    :type end_date: str | None
    :return: The response from the reimbursement service.
    :rtype: Dict
    """
    builder = RegisterReimbursementsBuilder(client)
    result = await builder.get_occasional_employee_agreements_reimbursement(employee_agreement)
    logger.info(f"Existing reimbursements: {result}")

    result = await builder.set_reimbursement_for_occasional_employee_agreements(
        agreement_id=employee_agreement,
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
    mannerOfCalculation: Literal['mannerOfCalculationWithScales', 'mannerOfCalculationWithFixedAmount', 'mannerOfCalculationWithFullSubjectToDebt'],
    juridicalProcedure: Literal['wageConfiscation', 'activeWageDelegation', 'overdueWageDelegation', 'authenticWageTransfer', 'privateDeedWageTransfer'],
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

async def complete_wage_calculation(factory:BuilderFactory, end_date:str, start_date:str, cancel:bool = False, finalization_type:str = 'CURRENT_WAGE_PERIOD_AND_CORRECTIONS') -> Dict:
    """Finalize wage calculation using the factory's wage workflow."""
    wage_workflow = factory.get_wage_workflow()
    finalization_result = await finalize_wages(wage_workflow,wage_period_end_date=end_date,start_date=start_date, cancel=cancel, finalization_type=finalization_type)
    await asyncio.sleep(5)
    return finalization_result

async def wait_for_wage_calculation(factory:BuilderFactory, setup:Dict, wage_period_end_date:str) -> tuple[List[Dict], Dict]:
    """Wait for wage finalization using the factory's wage workflow."""
    triggered_at = get_triggered_at(setup)
    wage_workflow = factory.get_wage_workflow()
    return await wait_for_calculation_and_validate(
        wage_workflow, wage_period_end_date, triggered_at
    )

async def create_invalid_setup(client, start_date:str, company_ess_ref: str, person_ess_ref: str) -> tuple[BuilderFactory, Dict, str]:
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
        company_ess_reference=company["company_ess_reference"],
        person_ess_reference=person_ess_ref,
        skip_if_exists=True,
    )
    agreement = await factory.build_and_track_agreement(
        person_ess_reference=person["person_ess_reference"],
        company_ess_reference=company["company_ess_reference"],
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

async def validate_wage_results(factory:BuilderFactory, agreement_ess_reference:str | None, company_ess_reference:str | None, wage_validation_end_date:str) -> Dict:
    """
    This will validate wage results using the factory's validation method.
    
    :param factory: The BuilderFactory instance
    :type factory: BuilderFactory
    :param agreement_ess_reference: The agreement ESS reference
    :type agreement_ess_reference: str
    :param company_ess_reference: The company ESS reference
    :type company_ess_reference: str
    :param wage_validation_end_date: The wage validation end date
    :type wage_validation_end_date: str
    :return: The validation result
    :rtype: Dict
    """
    initial_validation = await factory.validate_wage_results(
        agreement_ess_reference=agreement_ess_reference,
        company_ess_reference=company_ess_reference,
        wage_validation_end_date=wage_validation_end_date
    )
    return initial_validation

async def add_career_break(factory:BuilderFactory, agreement_ess_ref:str) -> Dict:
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
    return result

async def add_involuntary_part_times(factory:BuilderFactory, person_ess_reference:str, agreement_ess_ref:str) -> Dict:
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
    return result

async def add_progressive_work_resumption(factory:BuilderFactory, agreement_ess_ref:str, person_ess_ref:str) -> Dict:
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
    return result

async def add_performance(factory:BuilderFactory, agreement_ess_ref:str) -> Dict:
    perf_builder = factory.create_performances(
        agreement_ess_reference=agreement_ess_ref,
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
    # Add working time schedules
    wt_builder = factory.create_working_times(agreement_ess_reference=agreement_ess_ref)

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

async def add_wage_elements(factory:BuilderFactory, agreement_ess_ref:str, wage_element_code:str, amount:float) -> Dict:
    return await factory.update_agreement_imposed_gross_wage_elements(
        agreement_ess_reference=agreement_ess_ref, 
        wage_elements=[{"code": wage_element_code, "amount": amount}]
        )

async def change_basic_wage_for_agreement(factory:BuilderFactory, agreement_ess_ref:str, new_wage:float) -> Dict:
    return await factory.update_agreement_basic_wages(
        agreement_ess_reference=agreement_ess_ref,
        full_time_basic_wage=new_wage
    )

async def change_imposed_wage_advances(factory:BuilderFactory, agreement_ess_ref:str, value:float) -> Dict:
    
    result = await factory.update_agreement_imposed_gross_wage_elements()
    return{}

async def get_wage_calculation_details(factory:BuilderFactory, wage_calculation_id:str) -> Dict:
    wage_workflow = factory.get_wage_workflow()
    wage_details = await wage_workflow.get_wage_calculation_details(wage_calculation_id)
    return wage_details

async def get_wage_calculation_element_details(factory:BuilderFactory, wage_calculation_id:str, wage_element_id:str) -> Dict:
    wage_workflow = factory.get_wage_workflow()
    element_detail = await wage_workflow.get_wage_calculation_element_details(wage_calculation_id,wage_element_id)
    return element_detail

async def finalize_wage_calculation_group(factory: BuilderFactory, company_ess_reference: str, wage_period_end_date: str, start_date: str, excluded_ess_contract:str|None) -> Dict:
    """Finalize wage calculation for a company using the factory's wage workflow."""
    wage_workflow = factory.get_wage_workflow(company_ess_reference=company_ess_reference)
    if excluded_ess_contract:
        finalization_result = await wage_workflow.finalize_group_wages(
            wage_period_end_date=wage_period_end_date,
            start_date=start_date,
            excluded_ess_agreements=[excluded_ess_contract]
        )
    else:
        finalization_result = await wage_workflow.finalize_group_wages(
            wage_period_end_date=wage_period_end_date,
            start_date=start_date,
        )
    return finalization_result

async def trigger_individual_account(client, calendar_year:str|None = None) -> Dict:
    """Trigger individual account for a calendar year."""
    if calendar_year is None:
        calendar_year = get_now().year
    response = await WageDocumentComponentService.individual_account.post(client, calendar_year=calendar_year)
    assert response.status == 200, f"Failed to trigger individual account for calendar year {calendar_year}: {response.body}"
    await asyncio.sleep(5)
    return response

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

async def get_company_endpoint(endpoint_path: str):
    """
    Get the correct company endpoint.

    :param endpoint_path: Path to endpoint (e.g., "basic_wages", "working_times")
    """
    service_path = EmployerEmployeeService.v1.companies
    # Handle nested paths like "financial_products.stock_options"
    endpoint_parts = endpoint_path.split('.')
    endpoint = service_path.by_ess_reference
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
    company_reference = setup["company"]["company_ess_reference"]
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
        service_path = EmployerEmployeeService.v1.occasional_employee_agreements
    elif agreement_type.upper() == "MANAGING_DIRECTOR":
        service_path = EmployerEmployeeService.v1.managing_director_agreements
    else:
        service_path = EmployerEmployeeService.v1.structural_employee_agreements
    logger.info(f"Using service path: {service_path}")
    # Handle nested paths like "financial_products.stock_options"
    endpoint_parts = endpoint_path.split('.')
    endpoint = service_path.by_ess_reference
    for part in endpoint_parts:
        endpoint = getattr(endpoint, part)
    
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
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
    endpoint = await get_agreement_endpoint(setup, endpoint_path)
    logger.info(f"Putting data to endpoint {endpoint_path} with data: {data}")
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
    agreement_reference = setup["agreement"]["agreement_ess_reference"]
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
        "impactedPeriod": {"startDate": get_date(month=1, day=1), "endDate": ""},
        "stockOptions": [{
            "calculationDate": calculationDate, "value": value,
            "taxWithholdingAtSource": taxWithholdingAtSource, "valuatedPercentage": valuatedPercentage
        }]
    })
    return response 

async def set_cost_allocation(client,
    setup:Dict, 
    allocation:Dict
) -> Dict:
    """
    Helper to set cost allocation for an agreement.

    :param client: Test client
    :param setup: Agreement setup dict
    :param allocation: allocation dict containing cost center and fraction, e.g. {"BlueColor":{"costCenter1": 0.5, "costCenter2": 0.5}}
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

async def recalculate_wage(factory: BuilderFactory, triggered_at:str, wage_period_end_date:str):
    wage_workflow = factory.get_wage_workflow()
    triggered_at_dt = convert_to_datetime(triggered_at)
    new_results = await wage_workflow.wait_for_new_calculation(
        wage_period_end_date=wage_period_end_date,
        triggered_at=triggered_at_dt,
        timeout_seconds=60,
        poll_interval_seconds=2,
    )
    assert len(new_results) > 0, "No new wage calculation results found"
    new_validation = await wage_workflow.validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )
    assert new_validation["valid"], "Wage validation failed"
    return new_results, new_validation

async def enable_IPA_for_company(client, setup: Dict, start_date: str, end_date: Optional[str] = None) -> Dict:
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
    response = await put_company_data(client, setup, "fiscal_information.fiscal_exemption_rights.fiscal_exemption_rights_kmo_ipa",ipa_data)
    return response