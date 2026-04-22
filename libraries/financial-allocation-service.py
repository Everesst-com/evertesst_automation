import math
from typing import Dict, List
from resources.services.financial_allocation_service import service as fas_service
from resources.utils.json_helpers import convert_payload_to_dict
from config import static
import logging
logger = logging.getLogger(__name__)

def almost_equal(a: float, b: float, tol: float = 0.01) -> bool:
    """Compare two floats with a symmetric tolerance."""
    return math.isclose(a, b, abs_tol=tol)

async def get_financial_allocation_event(client, topic_name:str|None=None, filer:str|None=None) -> list[dict]:
    """
    Get financial allocation events from the financial allocation service.
    :param client: The client to use for making the request.
    :param topic_name: The topic name to filter the events by.
    :param filer: The filer to filter the events by.
    :return: A list of financial allocation events.
    """
    events: list[dict] = []
    saved_event_type = topic_name
    for i in range(1, static.event_versions):
        topic_name = f"{saved_event_type}-v{i}"
        response = await fas_service.test_support.public_events.get(client=client, topic_name=topic_name, payload_filter=filer)
        events.extend(response.body)
        if len(response.body) > 0:
            break
    return events

def check_allocation_event_contains_correct_allocation(event:Dict, input:Dict, cost_allocation:Dict) -> bool:
    """
    Check that the financial allocation event contains the correct allocation based on the input data and cost allocation data.
    :param event: The financial allocation event to check.
    :param input: The calculated wages
    :param cost_allocation: The cost allocation data used to create the financial allocation.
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
    
    if len(wages) == 0:
        logger.error(f'No wage details found in input matching event code {event["code"]}')
        return False
    else:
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