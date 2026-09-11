from datetime import datetime, timezone
import time
import json
import logging
from typing import List, Dict
from pulsar import Timeout, ConsumerType, InitialPosition, PulsarException, MessageId
from resources.api.pulsar.pulsar_events import pulsar_events
from resources.api.pulsar.pulsar_client import PulsarClient

logger = logging.getLogger(__name__)

def epoch_ms_to_utc(epoch_ms: int) -> str:
    """Convert a Pulsar publish_timestamp() (epoch milliseconds) to a UTC ISO-8601 string."""
    if not epoch_ms:
        return ""
    return datetime.fromtimestamp(epoch_ms / 1000, tz=timezone.utc).isoformat()

def matching_keys(dictionary: Dict, search_string: str) -> List:
    """
    Recursively search for keys in a dictionary whose values contain the search_string.

    :param dictionary: The dictionary to search.
    :param search_string: The string to search for.
    :return: A list of keys where the search_string is found.
    """
    found_keys = []
    logger.debug(f"items: {dictionary.items()}")
    for key, val in dictionary.items():
        if isinstance(val, dict):
            found_keys.extend(matching_keys(val, search_string))
        elif isinstance(val, list):
            if any(search_string in str(item) for item in val):
                found_keys.append(key)
        elif isinstance(val, str):
            if search_string in val:
                found_keys.append(key)
    return found_keys

def open_pulsar_client(allow_log:bool = False) -> PulsarClient:
    """
    This function will return a pulsarClient instance
    Args:
        allow_log  Indicates if we want to have logging or not.
    """
    client = PulsarClient()
    client.set_logging(allowed=allow_log)
    logger.info(f'PulsarClient created: {client}')
    return client

def close_pulsar_client(pulsar_client: PulsarClient) -> None:
    """
    This will close the client
    """
    pulsar_client.close()

def read_pulsar_message(
    pulsar_client: PulsarClient,
    env: str,
    event: str,
    ess_reference: str,
    timeout_milliseconds: int = 500,
) -> List[Dict]:
    """
    Helper to read the pulsar messages using a reader
    """
    if not pulsar_client.is_open:
        logger.info("Client was not open opening client")
        pulsar_client.open()

    events = []
    supported_events = pulsar_events()
    pulsar_event = supported_events.get_event_version(event=event)
    if not pulsar_event:
        logger.error(f"No version found for event: {event}")
        return []
    logger.debug(f"Trying to connect to Pulsar for env: {env} and event: {pulsar_event}")
    full_topic = f"persistent://serviceBrokerPublic/{env}.pulsar-public-instance/{pulsar_event}"
    reader = pulsar_client.reader(full_topic, start_message_id=MessageId.earliest)
    while reader.has_message_available():
        try:
            msg = reader.read_next(timeout_milliseconds)
        except Timeout:
            logger.info(
                f"No more messages within {timeout_milliseconds} ms window."
            )
            break
        try:
            payload = json.loads(msg.data().decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            payload = msg.data().hex()
        if event and not payload.get("@type", "").startswith(event):
            continue
        if matching_keys(payload, ess_reference):
            events.append({
                "topic": pulsar_event,
                "event": event,
                "message_id": str(msg.message_id()),
                "publish_time": epoch_ms_to_utc(msg.publish_timestamp()),
                "payload": payload,
                "properties": msg.properties()
            })
    return events

def pulsar_event_reader(
    pulsar_client: PulsarClient,
    env: str,
    event: str,
    amount_of_messages: int = 15,
) -> List[Dict]:
    """
    Read a fixed number of Pulsar events for a given event type.
    Args:
        pulsar_client: An open PulsarClient instance.
        env: The environment you are testing on.
        event: The event type you want to read.
        amount_of_messages: Number of messages to read (default: 15).
    Returns:
        A list of decoded message payloads.
    """
    if not pulsar_client.is_open:
        logger.info("Client was not open opening client")
        pulsar_client.open()

    supported_events = pulsar_events()
    pulsar_event = supported_events.get_event_version(event=event)
    if not pulsar_event:
        logger.error(f"No version found for event: {event}")
        return []

    logger.debug(f"Trying to connect to Pulsar for env: {env} and event: {pulsar_event}")
    subscription = f"test-automation-{env}-{pulsar_event}-{int(time.time())}"
    consumer = pulsar_client.subscribe(
        f"persistent://serviceBrokerPublic/{env}.pulsar-public-instance/{pulsar_event}",
        subscription,
        consumer_type=ConsumerType.Shared,
        initial_position=InitialPosition.Earliest,
    )
    logger.info(f"Connected to {pulsar_event} with subscription: {subscription}")

    events: List[Dict] = []
    try:
        for i in range(1, amount_of_messages + 1):
            msg = consumer.receive()
            if msg is None:
                logger.error("No more messages available.")
                break
            try:
                logger.debug(f"Received msg {i}: {msg} with {msg.publish_timestamp}")
                events.append(json.loads(msg.data().decode("utf-8")))
                consumer.acknowledge(msg)
            except ValueError:
                consumer.negative_acknowledge(msg)
    except PulsarException as e:
        logger.error(f"Error during message consumption: {e}")
    finally:
        consumer.unsubscribe()
        consumer.close()

    return events

def pulsar_event_reader_for_ess_ref(
    pulsar_client: PulsarClient,
    env: str,
    event_name: str,
    ess_reference: str,
    timeout_seconds: int = 2,
    timeout_milliseconds: int = 500,
    break_on_first_occurrence:bool = False
) -> List[Dict]:
    """
    Read Pulsar events for a specific event type and stop when a message
    matching the given ess_reference is found.

    Args:
        pulsar_client: An open PulsarClient instance.
        env: The environment you are testing on.
        event_name: The name of the event you want to read.
        ess_reference: The ESS reference to match in the message payload.
        timeout_seconds: Total maximum time to keep consuming (default: 2).
        timeout_milliseconds: Per-receive timeout window (default: 500 ms).

    Returns:
        A list containing the matched message data, or an empty list if no match is found.
    """

    if not pulsar_client.is_open:
        logger.info("Client was not open opening client")
        pulsar_client.open()

    supported_events = pulsar_events()
    pulsar_event = supported_events.get_event_version(event=event_name)
    if not pulsar_event:
        logger.error(f"No version found for event: {event_name}")
        return []

    logger.info(
        f"Trying to connect to Pulsar for env: {env}, event: {pulsar_event}, ref: {ess_reference}"
    )
    subscription = f"test-automation-{env}-{pulsar_event}-{int(time.time())}"
    consumer = pulsar_client.subscribe(
        f"persistent://serviceBrokerPublic/{env}.pulsar-public-instance/{pulsar_event}",
        subscription,
        consumer_type=ConsumerType.Exclusive,
        initial_position=InitialPosition.Earliest,
    )
    logger.info(f"Connected to {pulsar_event} with subscription: {subscription}")

    events: List[Dict] = []
    try:
        start_time = time.time()
        while time.time() - start_time < timeout_seconds:
            try:
                msg = consumer.receive(timeout_milliseconds)
            except Timeout:
                logger.info(
                    f"No more messages within {timeout_milliseconds} ms window."
                )
                break
            try:
                json_data = json.loads(msg.data().decode("utf-8"))
                logger.debug(f'msg received: {json_data}')
                if event_name and not json_data.get("@type", "").startswith(event_name):
                    consumer.negative_acknowledge(msg)
                    continue  # Skip messages that don't match the event type
                if matching_keys(json_data, ess_reference):
                    events.append({
                        "topic": pulsar_event,
                        "event": event_name,
                        "message_id": str(msg.message_id()),
                        "publish_time": epoch_ms_to_utc(msg.publish_timestamp()),
                        "payload": json_data,
                        "properties": msg.properties()
                    })
                    consumer.acknowledge(msg)
                    logger.info(f"Message acknowledged: {json_data}")
                    if break_on_first_occurrence:
                        break
                else:
                    consumer.negative_acknowledge(msg)
            except ValueError as e:
                logger.error(f"Error processing message: {e}")
                consumer.negative_acknowledge(msg)
        else:
            logger.error(f'No more messages after timeout of {timeout_seconds}s')
            logger.info(f'amount of msg: {len(events)}')
    except PulsarException as e:
        logger.error(f"Unexpected error during message consumption: {e}")
    finally:
        logger.info('unsubscribing consumer and closing consumer')
        consumer.unsubscribe()
        consumer.close()

    return events

def pulsar_event_reader_for_ess_ref_with_retry(
    pulsar_client: PulsarClient,
    env: str,
    event_name: str,
    ess_reference: str,
    timeout_seconds: int = 2,
    timeout_milliseconds: int = 500,
    max_retries: int = 3
) -> List[Dict]:
    """
    Read Pulsar events for a specific event type and stop when a message
    matching the given ess_reference is found, with retry logic.

    Args:
        pulsar_client: An open PulsarClient instance.
        env: The environment you are testing on.
        event_name: The name of the event you want to read.
        ess_reference: The ESS reference to match in the message payload.
        timeout_seconds: Total maximum time to keep consuming (default: 2).
        timeout_milliseconds: Per-receive timeout window (default: 500 ms).
        max_retries: Maximum number of retries if no matching message is found (default: 3).

    Returns:
        A list containing the matched message data, or an empty list if no match is found after retries.
    """
    events: List[Dict] = []
    for attempt in range(max_retries):
        logger.info(f"Attempt {attempt + 1} of {max_retries} to read Pulsar events.")
        events = pulsar_event_reader_for_ess_ref(
            pulsar_client=pulsar_client,
            env=env,
            event_name=event_name,
            ess_reference=ess_reference,
            timeout_seconds=timeout_seconds,
            timeout_milliseconds=timeout_milliseconds
        )
        if events:
            logger.info(f"Found matching events on attempt {attempt + 1}.")
            break
        time.sleep(1)  # Wait before retrying
        logger.warning(f"No matching events found on attempt {attempt + 1}. Retrying...")
    else:
        logger.error(f"No matching events found after {max_retries} attempts.")

    return events
