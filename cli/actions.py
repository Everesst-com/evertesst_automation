from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.json import JSON
from rich.prompt import Prompt
from rich import box
from cli import PAGE_SIZE, __version__
from resources.api.pulsar.pulsar_client import PulsarClient
from resources.api.pulsar.pulsar_cleanup import cleanup
from typing import Optional

import json
import logging
logger = logging.getLogger(__name__)


def show_page(console: Console, events: list[tuple[str, str]], page: int, env: str) -> None:
    """Render a single page of the event menu as a Rich table."""
    start = page * PAGE_SIZE
    end = min(start + PAGE_SIZE, len(events))
    total_pages = (len(events) + PAGE_SIZE - 1) // PAGE_SIZE

    table = Table(
        title=f"[info]Pulsar Events[/info] — page {page + 1}/{total_pages} |"
        +f" env: [highlight]{env}[/highlight] | app_version: {__version__}",
        box=box.ROUNDED,
        show_lines=True,
        expand=False,
        min_width=80,
    )
    table.add_column("#", style="highlight", justify="right", width=4)
    table.add_column("Event name", style="bold white")
    table.add_column("Topic", style="muted")

    for idx, (event_name, topic) in enumerate(events[start:end], start=1):
        table.add_row(str(idx), event_name, topic)

    console.print()
    console.print(table)
    console.print(
        "[muted]  [N] Next page   [P] Previous page   [Q] Quit[/muted]\n"
    )

def clean_all(console: Console, client: PulsarClient, env: str):
    """ Acknowledge all messages in all topics for the current environment. """
    answer = Prompt.ask("Are you sure you want to clean all messages? (y/N)", choices=["y", "N"], default="N")
    if answer.lower() == "y":
        console.print("[info]Cleaning all messages in environment:[/info] [highlight]{env}[/highlight]")
        try:
            cleanup(client, env)
            console.print("[success]All messages cleaned successfully.[/success]")
        except (RuntimeError, OSError) as exc:
            logger.exception("Failed to clean messages for environment %s", env)
            console.print(f"[danger]Error during cleanup: {exc}[/danger]")

def read_messages(
    console: Console,
    client: PulsarClient,
    timestamp:str,
    event_name: str,
    topic: str,
    env: str,
    count: int,
    search_str: Optional[str] = None    
) -> None:
    """Subscribe to a Pulsar topic and print the last *count* messages."""
    full_topic = f"persistent://serviceBrokerPublic/{env}.pulsar-public-instance/{topic}"
    console.print(
        f"\n[info]Connecting to topic:[/info] [highlight]{full_topic}[/highlight]"
    )
    from resources.utils.json_helpers import find_in_dictionary
    try:
        # Use a unique subscription name so each run gets a fresh cursor.
        # Import pulsar module to catch its specific exceptions.
        pulsar_mod = __import__("pulsar")
        subscription = f"cli-reader-{timestamp}"
        consumer = client.client.subscribe(
            full_topic,
            subscription_name=subscription,
            consumer_type=__import__("pulsar").ConsumerType.Shared,
            initial_position=__import__("pulsar").InitialPosition.Earliest
        )

        # Seek to the beginning so we can count backwards later.
        # A simpler approach: collect up to `count` messages with a short timeout.
        messages = []
        for _ in range(count):
            try:
                msg = consumer.receive(timeout_millis=3000)
                try:
                    payload = json.loads(msg.data().decode('utf-8'))
                except UnicodeDecodeError:
                    payload = msg.data().hex()
                if search_str:
                    if find_in_dictionary(payload, search_str):
                        messages.append({
                            "topic": topic,
                            "event": event_name,
                            "message_id": str(msg.message_id()),
                            "publish_time": msg.publish_timestamp(),
                            "payload": payload,
                            "properties": msg.properties(),
                        })
                else:
                    messages.append({
                        "topic": topic,
                        "event": event_name,
                        "message_id": str(msg.message_id()),
                        "publish_time": msg.publish_timestamp(),
                        "payload": payload,
                        "properties": msg.properties(),
                    })
                consumer.negative_acknowledge(msg)
            except getattr(pulsar_mod, 'Timeout', Exception):
                # Timeout or no more messages
                break

        consumer.unsubscribe()
        consumer.close()

        if not messages:
            console.print("[warning]No messages received from this topic.[/warning]")
            return

        console.print(
            f"[success]Received {len(messages)} message(s) from "
            f"[highlight]{event_name}[/highlight][/success]\n"
        )

        for i, msg in enumerate(messages, start=1):
            console.print(
                Panel(
                    JSON(json.dumps(msg, indent=2, default=str)),
                    title=f"[info]Message {i}/{len(messages)}[/info]",
                    subtitle=f"[muted]topic: {topic}[/muted]",
                    border_style="cyan",
                    expand=False,
                )
            )

    except (RuntimeError, OSError, json.JSONDecodeError, getattr(__import__("pulsar"), 'Error', Exception)) as exc:
        logger.exception("Failed to read messages from topic %s", full_topic)
        console.print(f"[danger]Error reading topic: {exc}[/danger]")
