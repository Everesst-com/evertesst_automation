from typing import Dict, List
from resources.services.employer_social_security_public_event_publishing_component import service as public_event_publishing_component_service
import logging
logger = logging.getLogger(__name__)

async def get_public_events_for_company(client, company_ess_reference:str, event_type:str='ALL_EVENTS', max_amount:int=15) -> List[Dict]:
    public_events = await public_event_publishing_component_service.test_support.events.publicevents.get(
        client=client, event_type=event_type, max_amount_of_results=max_amount
    )
    logger.info(f"Retrieved: {public_events.body} public events from the service for event type {event_type}")
    event_data: List[Dict] = []
    
    for event in public_events.body:
        logger.debug(f"Processing event: {event}")
        if event["metadata"]["company-ess-reference"] == company_ess_reference:
            event_data.append(event["payload"])
    
    logger.info(f"Retrieved public events for company {company_ess_reference}: {event_data}")
    return event_data