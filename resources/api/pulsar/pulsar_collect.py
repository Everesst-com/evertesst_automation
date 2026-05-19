import logging
import traceback

import time
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from pulsar import ConsumerType, InitialPosition, Timeout
from resources.api.pulsar.pulsar_events import pulsar_events
from resources.api.pulsar.pulsar_client import PulsarClient

logger = logging.getLogger(__name__)

COLLECT_SUBSCRIPTION_SUFFIX = "collect"
MAX_WORKERS = 10
DRAIN_TIMEOUT_SECONDS = 5


def collect_event(
    pulsar_client: PulsarClient,
    env: str,
    pulsar_event: str,
    search_ref:str | None = None,
    acknowledge: bool = False
) -> list[dict]:
    """
    Collect all pending messages for a single event topic.

    Args:
        env:          Target environment (e.g. "dev", "staging").
        pulsar_event: Topic name as returned by pulsar_events().
        acknowledge:  If True, messages are acknowledged (consumed) while collecting.
            If False (default), messages are left in the queue (read-only peek).

    Returns:
        A list of dicts, one per message, containing:
            - topic       (str)   Full persistent topic path.
            - event       (str)   Short event/topic name.
            - message_id  (str)   Pulsar message ID.
            - publish_time (int)  Publish timestamp in milliseconds (epoch).
            - payload     (str)   UTF-8 decoded message body.
            - properties  (dict)  Any key/value properties attached to the message.
            - acknowledged (bool) Whether the message was acknowledged during collection.
    """
    from resources.utils.json_helpers import find_in_dictionary
    if not search_ref or search_ref == "None":
        search_ref = None
    topic = f"persistent://serviceBrokerPublic/{env}.pulsar-public-instance/{pulsar_event}"
    subscription = f"{env}-{pulsar_event}-{COLLECT_SUBSCRIPTION_SUFFIX}"
    collected: list[dict] = []
    logger.info(
        "[%s] Starting collection on topic: %s with subscription %s and search_ref='%s'",
        pulsar_event,
        topic,
        subscription,
        search_ref,
    )
    try:
        consumer = pulsar_client.subscribe(
            topic,
            subscription,
            consumer_type=ConsumerType.KeyShared,
            initial_position=InitialPosition.Earliest,
        )
        try:
            start = time.time()
            while time.time() - start < DRAIN_TIMEOUT_SECONDS:
                try:
                    msg = consumer.receive(timeout_millis=500)

                    try:
                        payload = json.loads(msg.data().decode('utf-8'))
                    except UnicodeDecodeError:
                        payload = msg.data().hex()
                    if search_ref:
                        if len(find_in_dictionary(payload, search_ref)) > 0:
                            collected.append({
                                "topic": topic,
                                "event": pulsar_event,
                                "message_id": str(msg.message_id()),
                                "publish_time": msg.publish_timestamp(),
                                "payload": payload,
                                "properties": msg.properties(),
                                "acknowledged": acknowledge,
                            })
                    else:
                        collected.append({
                            "topic": topic,
                            "event": pulsar_event,
                            "message_id": str(msg.message_id()),
                            "publish_time": msg.publish_timestamp(),
                            "payload": payload,
                            "properties": msg.properties(),
                            "acknowledged": acknowledge,
                        })

                    if acknowledge:
                        consumer.acknowledge(msg)
                    else:
                        consumer.negative_acknowledge(msg)  # return message to queue

                except Timeout:
                    break  # no more messages in this window
                except Exception as e:
                    logger.error(
                        "[%s] Error processing message: %s\n%s",
                        pulsar_event, e, traceback.format_exc()
                    )
                    break
            else:
                logger.warning(f"[{pulsar_event}] Timed out after {DRAIN_TIMEOUT_SECONDS}s — some messages may remain")
        finally:
            consumer.unsubscribe()
            consumer.close()
    except Exception as e:
        logger.error(f"[{pulsar_event}] FAILED to connect: {e}\n{traceback.format_exc()}")

    logger.info(f"[{pulsar_event}] Collected {len(collected)} message(s) (acknowledged={acknowledge})")
    return collected

def collect_all_events(env: str,
    search_ref:str|None = None,
    acknowledge:bool = False
) -> list[dict]:
    """
    Collect all pending messages across every unique Pulsar topic for the given environment.

    Args:
        env:         Target environment (e.g. "dev", "staging").
        acknowledge: Passed through to collect_event — controls whether messages are consumed or left in the queue.

    Returns:
        A flat list of message dicts (see collect_event for the dict structure),
        ordered by completion of each topic's drain (i.e. not strictly time-ordered
        across topics, but each topic's messages are in receive order).
    """
    supported_events = pulsar_events()
    unique_topics = set(supported_events.supported_events.values())

    logger.info(
        f"Starting collect for env='{env}' — {len(unique_topics)} unique topics, "
        f"{MAX_WORKERS} workers, acknowledge={acknowledge} using search_ref='{search_ref}'"
    )

    all_messages: list[dict] = []
    start = time.time()
    client = PulsarClient()
    client.set_logging(True)
    client.open()

    try:
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            futures = {
                executor.submit(collect_event, client, env, topic, search_ref,acknowledge): topic
                for topic in unique_topics
            }
            for future in as_completed(futures):
                try:
                    messages = future.result()
                    all_messages.extend(messages)
                except Exception as e:
                    topic = futures[future]
                    logger.error(f"[{topic}] Unexpected error during collection: {e}")

        elapsed = time.time() - start
        logger.info(f"Collection done in {elapsed:.1f}s — {len(all_messages)} total message(s) collected")
    
    except Exception as e:
        logger.error(f"Unexpected error during collection: {e}\n{traceback.format_exc()}")
    finally:
        client.close()

    return all_messages
