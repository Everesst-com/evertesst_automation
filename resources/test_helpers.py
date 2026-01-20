"""Shared test helper functions to reduce duplication across test files."""
import secrets
import logging

from typing import Optional, Dict, Any, List

from resources.actions.events import EventsWorkflow
from resources.actions.wages import WageProcessWorkflow
from resources.utils.date_helpers import get_date, convert_to_datetime
from resources.wage_codes import Reimbursements

from services.todo_service import service as TodoService
from services.employer_employee_service import service as EmployerEmployeeService

from libraries.factory import BuilderFactory
from libraries.reimbursements import RegisterReimbursementsBuilder

logger = logging.getLogger(__name__)

# Constants
FULL_TIME_WAGE = 2500.0
DEFAULT_FINALIZATION_GROUP = "FG_1"
DEFAULT_WAIT_TIMEOUT = 60
DEFAULT_SLEEP_TIME = 2

def random_car_reference() -> str:
    return f"wtst{secrets.token_hex(2)}-car1"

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
    
    setup = await factory.create_full_setup(**setup_kwargs)
    
    return factory, setup, start_date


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
    """Create a reimbursement for a structural employee agreement."""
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

async def create_managing_director_reimbursement(client,managing_director_employee_agreement:str, reimbursement_code:int, amount:int, start_date:str, end_date:str | None = None) -> Dict:
    """Create a reimbursement for a managing director agreement."""
    builder = RegisterReimbursementsBuilder(client)
    result = await builder.get_managing_director_employee_agreement_reimbursement(managing_director_employee_agreement)
    logger.info(f"Existing reimbursements: {result}")

    result = await builder.set_managing_director_employee_agreement_reimbursement(
        agreement_id=managing_director_employee_agreement,
        start_date=start_date,
        end_date=end_date,
        amount=amount,
        code=Reimbursements(reimbursement_code)
    )

    return result

async def trigger_wage_calculation(client, wage_calculation_id:str) -> EventsWorkflow:
    """Placeholder for triggering wage calculation."""
    workflow =  EventsWorkflow(client=client)
    events =  workflow.get_wage_calculation_public_events(wage_calculation_id=wage_calculation_id)
    test_event = next((e for e in events if e["topic"] == "wage-calculation-v3"), {})
    return test_event