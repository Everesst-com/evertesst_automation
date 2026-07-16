import math
from typing import Dict, List
from config import static
from resources.actions.events import EventsWorkflow
import logging
logger = logging.getLogger(__name__)

def almost_equal(a: float, b: float, tol: float = 0.01) -> bool:
    """Compare two floats with a symmetric tolerance."""
    return math.isclose(a, b, abs_tol=tol)

def matchingKeys(dictionary, searchString) -> List:
    """
    Recursively search for keys in a dictionary whose values contain the searchString.
    :param dictionary: The dictionary to search.
    :param searchString: The string to search for.
    :return: A list of keys where the searchString is found.
    """
    found_keys = []

    for key, val in dictionary.items():
        if isinstance(val, dict):  # If the value is a dictionary, search recursively
            found_keys.extend(matchingKeys(val, searchString))
        elif isinstance(val, list):  # If the value is a list, check each element
            if any(searchString in str(item) for item in val):
                found_keys.append(key)
        elif isinstance(val, str):  # If the value is a string, check directly
            if searchString in val:
                found_keys.append(key)

    return found_keys

async def get_financial_allocation_event(client, topic_name:str|None=None, filter:str|None=None) -> list[dict]:
    """
    Get financial allocation events from the financial allocation service.
    :param client: The client to use for making the request.
    :param topic_name: The topic name to filter the events by.
    :param filer: The filer to filter the events by.
    :return: A list of financial allocation events.
    """
    events: list[dict] = []
    saved_event_type = topic_name
    event_workflow = EventsWorkflow(client)
    for i in range(1, static.event_versions):
        topic_name = f"{saved_event_type}-v{i}"
        fas_events = await event_workflow.get_financial_allocation_services_events(topic_name=topic_name)
        for fas_event in fas_events:
            logger.info(f'Event: {fas_event}')
            if filter and isinstance(filter, str):
                if len(matchingKeys(fas_event,filter)) >0:
                    events.append(fas_event)
            else:
                events.append(fas_event)
        
        if len(events)>1:
            break

    return events

def check_allocation_event_contains_correct_allocation(
    event:Dict,
    input:Dict,
    cost_allocation:Dict,
    check_wage:bool = True
) -> bool:
    """
    Check that the financial allocation event contains the correct allocation based on the input data and cost allocation data.
    :param event: The financial allocation event to check.
    :param input: The calculated wages
    :param cost_allocation: The cost allocation data used to create the financial allocation.
    :param check_wage: Indication to check wages
    :return: True if the event contains the correct allocation, False otherwise.
    """

    alloc_results = event.get('allocationResult')
    if not alloc_results:
        logger.error('Allocation result missing or empty')
        return False

    # collect (allocationKey, allocationValue) pairs from the event
    event_pairs = set()
    for res in alloc_results:
        allocations = res.get('allocations') or []
        for a in allocations:
            key = a.get('allocationKey')
            value = a.get('allocationValue')
            if key is None or value is None:
                logger.error(f'Malformed allocation entry: {a}')
                return False
            event_pairs.add((str(key), str(value)))

    if not event_pairs:
        logger.error('No allocations found inside allocationResult')
        return False

    # Ensure every entry in cost_allocation is present in the event
    for cost_key, value_map in (cost_allocation or {}).items():
        if not isinstance(value_map, Dict):
            logger.error(f'Invalid cost_allocation format for key {cost_key}: expected dict')
            return False
        for cost_value in value_map.keys():
            if (str(cost_key), str(cost_value)) not in event_pairs:
                logger.error(f'Missing allocation in event for key/value: {cost_key}/{cost_value}')
                return False

    # Also ensure the event doesn't contain keys/values that aren't known in cost_allocation
    for (k, v) in event_pairs:
        if k not in cost_allocation or v not in cost_allocation.get(k, {}):
            logger.error(f'Event contains unexpected allocation key/value: {k}/{v}')
            return False

    #check if allocation event contains the correct values using the wage validation results as input
    wages: List[Dict] = []
    for key in ['netCalculatedAmount', 'companyContributionsForPerson']:
        wage_details: Dict = input.get(key, {})
        for wage in wage_details.get('wageElements', []):
            logger.debug(f'Checking wage element: {wage}')
            if wage.get('wageCode') == event.get('code'):
                wages.append(wage)

    if(check_wage):
        if len(wages) == 0:
            logger.error(f'No wage details found in input matching event code {event["code"]}')
            return False

        logger.info(f'Found the following wage details matching event code {event["code"]}: {wages}')
        if len(alloc_results) ==1:
            if alloc_results[0].get('amount')  == wages[0].get('deltaAmount'):
                return True
            else:
                logger.error(f'Allocation amount {alloc_results[0].get("amount")} does not match wage deltaAmount {wages[0].get("deltaAmount")}')
                return False
        else:
            logger.info(f"Checking allocation results: {alloc_results}")
            total_amount:float = 0
            for allocation in alloc_results:
                amount:float = allocation.get('amount')
                if amount is None:
                    logger.error(f'Missing amount in allocation result: {allocation}')
                    return False
                total_amount += float(amount)
            if almost_equal(total_amount, wages[0].get('deltaAmount')):
                return True
            else:
                logger.error(f'Total allocation amount {total_amount} does not match wage deltaAmount {wages[0].get("deltaAmount")}')
            return False
