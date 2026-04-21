from resources.services.wage_document_component import service as wage_document_service
from resources.utils.json_helpers import convert_payload_to_dict
from typing import Dict, List
from config import static
import logging
logger = logging.getLogger(__name__)

async def get_public_event_for_reference(client, event_name:str, reference:str, maxAmountOfResults:int=10, finalizationId:str|None = None) -> List[Dict]:
    """
    Get public event by event name and reference (could be SSN or company ESS reference).

    :param client: The client to use for the request.
    :param event_name: The name of the event to search for.
    :param reference: The reference to search for.
    :param maxAmountOfResults: The maximum number of results to return.
    :return: A list of public events matching the criteria.
    """
    saved_event_name = event_name
    for version in range(1, static.event_versions):
        event_name = f"{saved_event_name}-V{version}"
        logger.info(f'Getting public events for event name: {event_name} and reference: {reference} with max amount of results: {maxAmountOfResults} and finalizationId: {finalizationId}')
        response = await wage_document_service.test_support.public_events.get(client, topic_name=event_name, max_amount_of_results=maxAmountOfResults)
        logger.debug(f"Retrieved {response} public events")
        body = response.body
        events: List[Dict] = []
        if finalizationId:
            for event in body:
                payload = convert_payload_to_dict(event['payload'])
                logger.info(f"Processing event with payload: {payload["version"]}")
                if payload["version"].get('finalizationId') == finalizationId:
                    events.append(event['payload'])
        else:
            for event in body:
                payload = convert_payload_to_dict(event['payload'])
                logger.debug(f"Processing event with payload: {payload}")
                logger.debug(f"Looking for reference {reference} in event payload using event name {event_name}")
                if payload["personInformation"].get('ssin') == reference:
                    events.append(event['payload'])
                elif payload["companyInformation"].get("essReference") == reference:
                    events.append(event['payload'])
        if len(events) > 0:
            break

    return events