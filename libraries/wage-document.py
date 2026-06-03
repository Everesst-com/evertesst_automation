from resources.services.wage_document_component import service as wage_document_service
from resources.utils.json_helpers import convert_payload_to_dict
from typing import Dict, List
from config import static
from resources.api.decode_payload import decode_payload
import logging
logger = logging.getLogger(__name__)

async def get_public_event_for_reference(
    client,
    event_name:str,
    reference:str,
    maxAmountOfResults:int=10,
    finalizationId:str|None = None
) -> List[Dict]:
    """
    Get public event by event name and reference (could be SSN or company ESS reference).

    :param client: The client to use for the request.
    :param event_name: The name of the event to search for.
    :param reference: The reference to search for.
    :param maxAmountOfResults: The maximum number of results to return.
    :param finalizationId: The finalizationId to filter the events on, if applicable.
    :return: A list of public events matching the criteria.
    """
    saved_event_name = event_name
    for version in range(1, static.event_versions +1):
        event_name = f"{saved_event_name}-V{version}"
        logger.info(f'Getting public events for event name: {event_name} and reference: {reference}')
        response = await wage_document_service.test_support.public_events.get(
            client,
            topic_name=event_name,
            max_amount_of_results=maxAmountOfResults
        )
        if response.status != 200:
            logger.error(f"Failed to fetch wage document events: {response.status} - {response.body}")
            return []
        body = response.body
        if body is None:
            return []
        logger.info(f"Received {type(body)}")
        events: List[Dict] = []
        for event in body:
            logger.debug(f"Processing event payload: {event['payload']}")
            try:
                payload = decode_payload(event['payload'])
            except TypeError as e:
                logger.error(f"Type error while decoding payload: {e}")
                payload = {}
            except Exception as e:
                logger.error(f"Error occurred while decoding payload: {e}")
                payload = convert_payload_to_dict(event['payload'])

            logger.info(f"payload: {payload}")
            if reference and payload["companyInformation"].get("essReference") == reference:
                events.append(payload)
            elif payload["personInformation"].get('ssin') == reference:
                events.append(payload)

        logger.info(f"Found {len(events)} events for event name: {event_name} and reference: {reference}")
        if len(events) > 0:
            break

    return events
