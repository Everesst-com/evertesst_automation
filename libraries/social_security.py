from typing import Dict, List
from resources.services.employer_social_security_public_event_publishing_component import service as public_event_publishing_component_service
from resources.services.employer_social_security_integration_event_publishing_component import service as integration_publishing_component_service
import math
import logging
logger = logging.getLogger(__name__)

async def get_public_events_for_company(client, company_ess_reference:str, event_type:str='ALL_EVENTS', max_amount:int=15) -> List[Dict]:
    event_data: List[Dict] = []
    if event_type == 'ALL_EVENTS':
        public_events = await public_event_publishing_component_service.test_support.events.publicevents.get(
            client=client, event_type=event_type, max_amount_of_results=max_amount
        )
        logger.info(f"Retrieved: {public_events.body} public events from the service for event type {event_type}")
        
        for event in public_events.body:
            logger.debug(f"Processing event: {event}")
            if event["metadata"]["company-ess-reference"] == company_ess_reference:
                event_data.append(event["payload"])

    else:
        from config import static
        saved_event_type = event_type
        for i in range(1, static.event_versions):
            event_type = f"{saved_event_type}_V{i}"
            public_events = await public_event_publishing_component_service.test_support.events.publicevents.get(
                client=client, event_type=event_type, max_amount_of_results=max_amount
            )
            logger.info(f"Retrieved: {public_events.body} public events from the service for event type {event_type}")
        
            for event in public_events.body:
                logger.debug(f"Processing event: {event}")
                if event["metadata"]["company-ess-reference"] == company_ess_reference:
                    event_data.append(event["payload"])
            
            if len(event_data) > 0:
                break

    logger.info(f"Retrieved public events for company {company_ess_reference}: {event_data}")
    return event_data

async def get_integration_event_for_calculation(client, wage_calculation_id:str) -> Dict:
    integration_events = await integration_publishing_component_service.test_support.integration_event.employer_social_security_calculated_for_employee_event.get(
        client=client, wage_calculation_id=wage_calculation_id
    )
    return integration_events.body

def almost_equal(a: float, b: float, tol: float = 0.01) -> bool:
    """Compare two floats with a symmetric tolerance."""
    return math.isclose(a, b, abs_tol=tol)

def sum_redistributions_amount(redistributions: list[dict]) -> float:
    return round(sum(r['amount'] for r in redistributions), 2)

def contributions_by_definition(contributions: list[dict], amount_key: str) -> dict:
    """
    Create a dict: {definition: amount} from a list of contributions.
    amount_key is 'amount' on your side, 'deltaAmount' on the event side.
    """
    result = {}
    for c in contributions:
        definition = c['definition']
        result[definition] = result.get(definition, 0.0) + float(c[amount_key])
    return result

def check_employee_contribution(worker_calc:Dict, worker_event:Dict) -> bool:
    """
    This will check if the employee contribution in the worker calculation matches the employee contribution in the worker event, within a certain tolerance.
    
    :param worker_calc: The worker calculation data
    :type worker_calc: Dict
    :param worker_event: The worker event data
    :type worker_event: Dict
    :return: True if the contributions match within the tolerance, False otherwise
    :rtype: bool
    """
    # Map your internal definitions to DMFA definitions
    contribution_definition_map = {
        'SOCIAL_CONTRIBUTION': 'BASIC_CONTRIBUTION',
        'SOCIAL_SPECIAL_CONTRIBUTION': 'BBSZ_CONTRIBUTION',
    }

    # Build dicts {definition: amount}
    calc_contributions = contributions_by_definition(worker_calc['contributions'], 'amount')

    event_contributions_raw = contributions_by_definition(
        worker_event['contributions'],
        'deltaAmount'
    )
    # Remap your internal keys to DMFA keys so they become comparable
    mapped_calc_contributions = {}
    for internal_def, amount in calc_contributions.items():
        dmfa_def = contribution_definition_map[internal_def]
        mapped_calc_contributions[dmfa_def] = amount

    for dmfa_def, expected_amount in event_contributions_raw.items():
        if dmfa_def not in mapped_calc_contributions:
            return False
        actual_amount = mapped_calc_contributions[dmfa_def]
        return almost_equal(expected_amount, actual_amount)
    
def check_employee_deduction_match(worker_calc:Dict, worker_event:Dict) -> bool:
    """
    This will check if the employee deduction in the worker calculation matches the employee deduction in the worker event, within a certain tolerance.
    
    :param worker_calc: The worker calculation data
    :type worker_calc: Dict
    :param worker_event: The worker event data
    :type worker_event: Dict
    :return: True if the sums match within the tolerance, False otherwise
    :rtype: bool
    """
    calc_deductions = {d['definition']: float(d['amount']) for d in worker_calc['deductions']}
    event_deductions = {d['definition']: float(d['deltaAmount']) for d in worker_event['deductions']}

    # For this case, we only have WORK_BONUS
    for definition, expected_amount in event_deductions.items():
        if definition not in calc_deductions:
            return False
        actual_amount = calc_deductions[definition]
        return almost_equal(expected_amount, actual_amount)
    
def check_redistributions_sum_matches(worker_calc:Dict) -> bool:
    """
    This will check if the sum of redistributions
    
    :param worker_calc: The worker calculation data
    :type worker_calc: Dict
    :return: True if the sums match within the tolerance, False otherwise
    :rtype: bool
    """
    for contrib in worker_calc['contributions']:
        total = float(contrib['amount'])
        redistribution_sum = sum_redistributions_amount(contrib['redistributions'])
        return almost_equal(total, redistribution_sum)
    
    for ded in worker_calc['deductions']:
        total = float(ded['amount'])
        redistribution_sum = sum_redistributions_amount(ded['redistributions'])
        return almost_equal(total, redistribution_sum)
    
def transpose(data: List[Dict]) -> List[Dict]:
    def to_number(s: str):
        try:
            return int(s)
        except ValueError:
            try:
                return float(s)
            except ValueError:
                return s
    return [{item['identifier']: to_number(item['value'])} for item in data]