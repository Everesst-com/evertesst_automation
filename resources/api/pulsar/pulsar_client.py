import logging
import time
import json
from pulsar import Client, AuthenticationTLS, ConsumerType, InitialPosition, Timeout
from pulsar_events import pulsar_events
from pathlib import Path
from typing import List, Dict

logger = logging.getLogger(__name__)
BASE = Path(__file__).parent

def matchingKeys(dictionary, searchString) -> List:
    """
    Recursively search for keys in a dictionary whose values contain the searchString.
    :param dictionary: The dictionary to search.
    :param searchString: The string to search for.
    :return: A list of keys where the searchString is found.
    """
    found_keys = []
    logger.debug(f'items: {dictionary.items()}')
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

def create_client() -> Client:
    pulsar_logger = logging.getLogger("pulsar")
    pulsar_logger.setLevel(logging.INFO)
    auth = AuthenticationTLS(
        str(BASE / "my-role.cert.pem"),
        str(BASE / "my-role.key-pk8.pem")
    )
    # if allow_log:
    #     return Client(
    #     "pulsar+ssl://pulsar-tst02-sni.everesst.cegeka.com:443",
    #     tls_trust_certs_file_path=str(BASE / "ca.cert_full.pem"),
    #     tls_allow_insecure_connection=False,
    #     logger=pulsar_logger,
    #     authentication=auth)
        
    return Client(
        "pulsar+ssl://pulsar-tst02-sni.everesst.cegeka.com:443",
        tls_trust_certs_file_path=str(BASE / "ca.cert_full.pem"),
        tls_allow_insecure_connection=False,
        #logger=pulsar_logger,
        authentication=auth)
    
def pulsar_event_reader(env:str, event:str, amount_of_messages:int=15) -> List[Dict]:
    """
    This function will get the pulsar events for a given event type

    Args:
        env: The environment you are testing on
        event: The event you are want to see
        amount_of_messages: number of messages you want to see. Default 15
    """
    supported_events = pulsar_events()
    pulsar_client = create_client()
    logger.debug(f'Trying to connect to pulsar of env: {env} and event:{event}')
    pulsar_event = supported_events.get_event_version(event=event)
    if pulsar_event:
        logger.debug(f'Getting event: {pulsar_event}')
        subscription =f"test-automation-{env}-{pulsar_event}-{int(time.time())}"
        consumer = pulsar_client.subscribe(
            f"persistent://serviceBrokerPublic/{env}.pulsar-public-instance/{pulsar_event}",
            subscription,
            consumer_type=ConsumerType.KeyShared,
            initial_position=InitialPosition.Earliest
        )
        logger.info(f"Connected to {pulsar_event} with subscription: {subscription}")
        events: list = []
        try:
            for i in range(1, amount_of_messages + 1):
                msg = consumer.receive()
                if msg is None:
                    logger.error("No more messages available.")
                    break
                try:
                    logger.debug(f"Received msg {i}: {msg} with {msg.publish_timestamp}")
                    events.append(json.loads(msg.data().decode('utf-8')))
                    consumer.acknowledge(msg)
                except Exception:
                    consumer.negative_acknowledge(msg)
        except Exception as e:
            logger.error(f"Error during message consumption: {e}")
        finally:
            consumer.unsubscribe()
            consumer.close()
            pulsar_client.close()
        
        return events
    else:
        logger.error(f'No version found for event: {event}')

def pulsar_event_reader_for_ess_ref(env: str, event_name: str, ess_reference: str, timeout_seconds: int = 2, timeout_milliseconds:int = 500) -> List[Dict]:
    """
    Reads Pulsar events for a specific event type and stops when a message with the given ess_reference is found.

    Args:
        env: The environment you are testing on.
        event_name: The name of the event you want to see.
        ess_reference: The ESS reference to match in the message properties.
        timeout_seconds: Maximum time to wait for a message (default: 1 second).

    Returns:
        A list containing the matched message data, or an empty list if no match is found.
    """
    supported_events = pulsar_events()
    pulsar_client = create_client()
    pulsar_event = supported_events.get_event_version(event=event_name)

    if pulsar_event:
        logger.info(f'Trying to connect to Pulsar for env: {env} and event: {pulsar_event} for ref: {ess_reference}')
        subscription = f"test-automation-{env}-{pulsar_event}-{int(time.time())}"
        consumer = pulsar_client.subscribe(
            f"persistent://serviceBrokerPublic/{env}.pulsar-public-instance/{pulsar_event}",
            subscription,
            consumer_type=ConsumerType.KeyShared,
            initial_position=InitialPosition.Earliest
        )
        logger.info(f"Connected to {pulsar_event} with subscription: {subscription}")
        events: List[Dict] = []
        try:
            start_time = time.time()
            while time.time() - start_time < timeout_seconds:
                try:
                    msg = consumer.receive(timeout_milliseconds)
                except Timeout:
                    logger.debug(f"No more messages available within timeout of {timeout_milliseconds}ms window.")
                    break
                try:
                    json_data = json.loads(msg.data().decode('utf-8'))
                    if matchingKeys(json_data, ess_reference):
                        events.append(json_data)
                        consumer.acknowledge(msg)
                        logger.info(f"Message: {json_data} acknowledged.")
                    else:
                        consumer.negative_acknowledge(msg)
                except Exception as e:
                    logger.error(f"Error processing message: {e}")
                    consumer.negative_acknowledge(msg)
        except Exception as e:
            logger.error(f"Unexpected error during message consumption: {e}")
        finally:
            consumer.unsubscribe()
            consumer.close()
            pulsar_client.close()
        return events
    else:
        logger.error(f'No version found for event: {event_name}')
        return []