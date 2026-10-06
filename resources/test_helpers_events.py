import logging
from typing import Optional, Dict, List
from resources.actions.events import EventsWorkflow
from resources.services.todo_service import service as TodoService
from resources.actions.wages import WageProcessWorkflow

logger = logging.getLogger(__name__)

def find_in_todo_event(todo_events: List[Dict], ess_ref:str, validation_err:str) -> Dict:
    """
    This function will return the event containing the ess_ref and validation error
    """
    from resources.utils.json_helpers import find_in_dictionary
    for event in todo_events:
        if len(find_in_dictionary(event, ess_ref)) > 0:
            if len(find_in_dictionary(event, validation_err)) >0:
                return event

    return {}

def filter_in_pulsar_event(pulsar_event: List[Dict], ess_ref:str, filtered_event_type:str) -> Dict:
    """
    Will return the pulsar event that is matching the ess_ref and event_type
    """
    from resources.utils.json_helpers import find_in_dictionary
    for event in pulsar_event:
        if find_in_dictionary(event, ess_ref):
            if find_in_dictionary(event, filtered_event_type):
                return event

    return {}

def find_event_in_payloads(event_payloads: List[Dict], event_type: str, entity_id: str, id_field: Optional[str] = None) -> Dict:
    """
    Find a specific event in a list of events.
    
    Args:
        event_payloads: List of event payloads
        event_type: Type of event to find
        entity_id: ID of the entity
        id_field: Optional field name for the entity ID
        
    Returns:
        The found event or None
    """
    logger.info(f'Searching for event_type: {event_type}, entity_id: {entity_id}, id_field: {id_field}')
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

    return next((e for e in event_payloads
                if e["@type"] == event_type
                and e.get(id_field) == entity_id), None)

async def get_wage_calculation_event(
        client,
        wage_calculation_id:str|None = None,
        event_type:str|None = None,
        event_name:str|None = None,
        max_results:int = 500
    ) -> Dict|List[Dict]:
    """
    This will check the events for a wage calculation and return the triggered event.
    :param client: The API Client
    :param wage_calculation_id: The wage calculation id to filter events by
    :type wage_calculation_id: str | None
    :param event_type: The event type to filter by (e.g., "WageCalculationFinalizedPublicEvent")
    :type event_type: str | None
    :param event_name: The event name to filter by (e.g., "WageCalculationFinalized")
    :type event_name: str | None
    :param max_results: The maximum number of events to retrieve for filtering
    :type max_results: int
    :return: The found event matching the criteria
    """
    workflow =  EventsWorkflow(client=client)
    events =  await workflow.get_wage_calculation_public_events(
        wage_calculation_id=wage_calculation_id,
        event_type=event_type,
        max_results=max_results
    )
    logger.debug(f"Retrieved events: {events} from wage calculation events")
    assert len(events) > 0, f"No events found for wage calculation id {wage_calculation_id} and event type {event_type}"
    logger.debug(f"Events for wage calculation id {wage_calculation_id}: {events}")
    if event_name is None:
        return events
    if event_type:
        test_event = next((e for e in events if e["topic"] == event_name), {})
        logger.info(f"Triggered wage calculation event: {test_event}")
        return test_event

async def get_wage_document_public_events(client, topic_name:str, max_results:int = 200)-> List[Dict]:
    """
    This will check the events for a wage document and return the triggered event.
    :param client: The API Client
    :param topic_name: The topic name to filter by (e.g., "WageDocumentFinalized")
    :type topic_name: str
    :param max_results: The maximum number of events to retrieve for filtering
    :type max_results: int
    :return: The found event matching the criteria
    :rtype: List[Dict]
    """
    workflow =  EventsWorkflow(client=client)
    return await workflow.get_wage_document_public_events(topic_name=topic_name, max_results=max_results)

async def get_fiscal_declaration_events(client) -> List[Dict]:
    """
    This will check the events for a fiscal declaration and return the triggered event.
    :param client: The API Client
    :return: The found event matching the criteria
    :rtype: List[Dict]
    """
    workflow =  EventsWorkflow(client=client)
    return await workflow.get_fiscal_declaration_public_events()

async def get_settlement_events(client) -> List[Dict]:
    """
    This will check the events for a settlement and return the triggered event.
    :param client: The API Client
    :return: The found event matching the criteria
    :rtype: List[Dict]
    """
    workflow =  EventsWorkflow(client=client)
    return await workflow.get_settlement_public_events()

async def get_todo_event_for_company(client, company_id: str) -> List[Dict]:
    """
    This will check the events for a TODO validation for a company and return the triggered event.
    :param client: The API Client
    :param company_id: The ID of the company to filter by
    :type company_id: str
    :return: The found event matching the criteria
    :rtype: List[Dict]
    """
    events_workflow = EventsWorkflow(client=client)
    todo_events = await events_workflow.get_all_todo_events(company_id)
    logger.info(f'The todo events payloads are: {todo_events}')
    return todo_events

def find_todo_event_for_company(todo_events: List[Dict], company_ess_reference: str) -> Dict:
    """
    Find a specific TODO event in a list
    Args:
        - todo_events: List of TODO events
        - company_ess_reference: The company ESS reference to filter by
    Returns:
        - The found event or None
    """
    for event in todo_events:
        if event.get('companyEssReference') == company_ess_reference:
            return event
    return None

def find_todo_event(todo_events: List[Dict], event_type: str, entity_id: str, id_field: Optional[str] = None) -> Dict:
    """
    Find a specific TODO event in a list of events.
    
    :param todo_events: List of TODO events
    :param event_type: Type of event to find
    :param entity_id: ID of the entity
    :param id_field: The field name for the entity ID (optional)
    :return: The found event or None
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

async def verify_todo_event(client, event_type: str, entity_id: str, expected_field: str) -> Dict:
    """
    Find and verify a TODO validation event.
    
    :param client: Test client
    :type client: APIClient
    :param event_type: Type of event (e.g., "PersonValidatedPublicEvent")
    :type event_type: str
    :param entity_id: ID of the entity (person_id, company_id, agreement_ess_reference, etc.)
    :type entity_id: str
    :param expected_field: Expected valueByKey in validation error
    :type expected_field: str
    :return: The found event matching the criteria
    :rtype: Dict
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

async def get_settlement_events_for_person(client, person_ess_ref: str, max_results: int = 15) -> List[Dict]:
    """
    Retrieve settlement events for a specific person ESS reference.
    """
    events_workflow = EventsWorkflow(client=client)
    events =  await events_workflow.get_settlement_public_events(max_results=max_results)
    events_for_person: List[Dict] = []
    for event in events:
        if event["payload"].get("personEssReference") == person_ess_ref:
            events_for_person.append(event["payload"])
    return events_for_person

def check_event_contains_flag(settlement_events: List[Dict], flag_value: bool) -> bool:
    """
    Check whether any settlement event contains a debt (or agreement) with
    an `onHold` flag equal to `flag_value`.
    """
    for event in settlement_events:
        sba = event.get("settlementByAgreement")
        logger.info(f'Checking event: {sba}')
        if not isinstance(sba, dict):
            continue
        for agreement_value in sba.values():
            if not isinstance(agreement_value, dict):
                continue
            # Agreement-level onHold (if present)
            if agreement_value.get("onHold") == flag_value:
                logger.info(f'Found matching onHold at agreement level: {agreement_value}')
                return True
            # Check debts under this agreement (dynamic debt keys)
            sbd = agreement_value.get("settlementByDebt")
            if not isinstance(sbd, dict):
                continue
            for debt_value in sbd.values():
                if not isinstance(debt_value, dict):
                    continue
                if debt_value.get("onHold") == flag_value:
                    logger.info(f'Found matching onHold at debt level: {debt_value}')
                    return True
    return False

def check_wages_calculation_event_for_agreement_type(events: List[Dict], agreement_type: str) -> bool:
    """
    Check whether any wage calculation event contains an agreement of the specified type.
    """
    for event in events:
        logger.info(f'Checking event for agreement type: {event}')
        if event.get('payload', None):
            if event['payload'].get('agreementType') == agreement_type:
                return True

        elif event.get('agreementType') == agreement_type:
            return True
    return False

async def get_public_events_for_company(client, company_ess_reference: str, agreement_ess_reference: str|None = None):
    """
    This will retrieve public events for a given company and optionally filter by agreement ESS reference.
    :param client: The API client to use for making requests
    :type client: Any
    :param company_ess_reference: The ESS reference of the company to retrieve events for
    :type company_ess_reference: str
    :param agreement_ess_reference: The ESS reference of the agreement to filter events by (default: None)
    :type agreement_ess_reference: str | None
    :return: A list of public events for the company that match the given criteria
    :rtype: List[Dict]
    """
    wagesV2 = WageProcessWorkflow(client, ess_agreement=agreement_ess_reference, company_ess_reference=company_ess_reference)
    events = await wagesV2.get_wage_determination_events(company_ess_reference=company_ess_reference)
    return events
