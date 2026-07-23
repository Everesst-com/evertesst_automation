import logging

import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pulsar import ConsumerType, InitialPosition, Timeout, Client
from resources.api.pulsar.pulsar_events import pulsar_events
from resources.api.pulsar.pulsar_client import PulsarClient

logger = logging.getLogger(__name__)

CLEANUP_SUBSCRIPTION_SUFFIX = "cleanup"  # stable name — broker remembers cursor between runs
MAX_WORKERS = 10                          # how many events to drain in parallel
DRAIN_TIMEOUT_SECONDS = 7                # per event: how long to wait for messages
TIME_OUT_MILS= 700


def drain_event(client: Client, env: str, pulsar_event: str) -> str:
    """Drain all pending messages for a single event. Returns a summary string."""
    subscription = f"{env}-{pulsar_event}-{CLEANUP_SUBSCRIPTION_SUFFIX}"
    acked = 0

    try:
        consumer = client.subscribe(
            f"persistent://serviceBrokerPublic/{env}.pulsar-public-instance/{pulsar_event}",
            subscription,
            consumer_type=ConsumerType.Exclusive,
            initial_position=InitialPosition.Earliest
        )
        try:
            start = time.time()
            while time.time() - start < DRAIN_TIMEOUT_SECONDS:
                try:
                    msg = consumer.receive(timeout_millis=TIME_OUT_MILS)
                    consumer.acknowledge(msg)
                    acked += 1
                except Timeout:
                    logger.info(f'No more messages after {TIME_OUT_MILS}ms')
                    break  # no more messages, done draining
                except Exception as e:
                    logger.error(f"[{pulsar_event}] Error processing message: {e}")
                    break
            else:
                logger.error(f"Time out after: {DRAIN_TIMEOUT_SECONDS}s")
        finally:
            logger.info('unsubscribing consumer and closing consumer')
            consumer.unsubscribe()
            consumer.close()
    except Exception as e:
        return f"[{pulsar_event}] FAILED to connect: {e}"

    return f"[{pulsar_event}] OK — {acked} messages acknowledged"


def cleanup(env: str, pulsar_client:PulsarClient):
    """
    This will clean all messages from all queues
    Args:
        env The environment where the tests will run
        client the PulsarClient instance to work with
    """

    if not pulsar_client.is_open:
        logger.info("Client was not open opening client")
        pulsar_client.open()

    supported_events = pulsar_events()
    unique_topics = set(supported_events.supported_events.values())
    logger.info(f"Starting cleanup for env='{env}' — {len(unique_topics)} unique topics, {MAX_WORKERS} workers")

    try:
        start = time.time()
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            futures = {
                executor.submit(drain_event, pulsar_client.client, env, topic): topic
                for topic in unique_topics
            }
            for future in as_completed(futures):
                logger.info(future.result())

        elapsed = time.time() - start
        logger.info(f"Cleanup done in {elapsed:.1f}s")
    finally:
        logger.info("Closing client")
        pulsar_client.close()
