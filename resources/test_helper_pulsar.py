from datetime import datetime, timezone
import json
import logging
import time
from typing import List, Dict
from pulsar import Timeout, MessageId
from resources.api.pulsar.pulsar_events import pulsar_events
from resources.api.pulsar.pulsar_client import PulsarClient

logger = logging.getLogger(__name__)

# Manier om 5 minuten te compenseren voor clock skew tussen de pulsar client en de pulsar broker. Dit is nodig omdat de pulsar client zoekt naar berichten die zijn gepubliceerd sinds een bepaalde tijd, en als er een verschil is tussen de klok van de client en de broker, kan dit leiden tot het missen van berichten. Door een marge van 5 minuten toe te voegen, wordt dit probleem verminderd.
CLOCK_SKEW_MS = 5 * 60 * 1000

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
    client.since_ms = int(time.time() * 1000) - CLOCK_SKEW_MS
    logger.info(f'PulsarClient created: {client}')
    client.open()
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
    wait_seconds: float = 30,
) -> List[Dict]:
    """
    Helper to read the pulsar messages using a reader.
    Starts at pulsar_client.since_ms (set when the client was opened) and keeps polling
    for up to wait_seconds until at least one matching event shows up.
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
    try:
        if pulsar_client.since_ms:
            reader.seek(pulsar_client.since_ms)
        deadline = time.monotonic() + wait_seconds
        while True:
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
                    continue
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
            if events or time.monotonic() >= deadline:
                break
            time.sleep(1)
    finally:
        reader.close()
    if not events:
        logger.warning(f"No {event} found for {ess_reference} on {full_topic} within {wait_seconds}s")
    return events
