import logging
import asyncio
import datetime

from pathlib import Path
from cli.cli_data import CliData
from rich.prompt import Prompt
from rich.console import Console
from rich.theme import Theme
from rich.panel import Panel
from rich.table import Table
from rich import box

from cli.actions import read_messages, show_page, clean_all
from resources.api.pulsar.pulsar_events import pulsar_events
from resources.api.pulsar.pulsar_client import PulsarClient
from cli import PAGE_SIZE, DEFAULT_MSG_COUNT

# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------
logs_dir = Path(__file__).resolve().parents[1] / "logs"
logs_dir.mkdir(parents=True, exist_ok=True)
timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
log_file = logs_dir / f"cli_{timestamp}.log"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    filename=str(log_file),
    level=logging.DEBUG,
)
logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
ENVIRONMENTS = ["test", "test2", "test3", "test4"]

CUSTOM_THEME = Theme(
    {
        "info": "bold cyan",
        "warning": "bold magenta",
        "danger": "bold red",
        "success": "bold green",
        "muted": "dim white",
        "highlight": "bold yellow",
    }
)

MODES = [
    ("Clean all messages", "Remove all pending messages from the queue"),
    ("Read messages",      "Browse and inspect messages per event topic"),
]

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def build_event_list() -> list[tuple[str, str]]:
    """Return a sorted list of (event_name, topic) tuples."""
    pe = pulsar_events()
    return sorted(pe.supported_events.items(), key=lambda x: x[0])


def show_mode_menu(console: Console) -> None:
    """Render the mode-selection table."""
    mode_table = Table(box=box.SIMPLE, show_header=False, expand=False)
    mode_table.add_column("#", style="highlight", justify="right", width=4)
    mode_table.add_column("Action", style="bold white")
    mode_table.add_column("Description", style="muted")
    for i, (name, desc) in enumerate(MODES, start=1):
        mode_table.add_row(str(i), name, desc)

    console.print()
    console.print(Panel(mode_table, title="[info]Select Mode[/info]", border_style="cyan", expand=False))


# ---------------------------------------------------------------------------
# Main menu loop
# ---------------------------------------------------------------------------
async def main_menu() -> None:
    """Main menu"""
    data = CliData()
    console = Console(width=200, theme=CUSTOM_THEME)
    data.set_console(console)

    # ── Environment selection ────────────────────────────────────────────────
    env_table = Table(box=box.SIMPLE, show_header=False, expand=False)
    env_table.add_column("#", style="highlight", justify="right", width=4)
    env_table.add_column("Environment", style="bold white")
    for i, e in enumerate(ENVIRONMENTS, start=1):
        env_table.add_row(str(i), e)

    console.print()
    console.print(Panel(env_table, title="[info]Select Environment[/info]", border_style="cyan", expand=False))

    while True:
        env_choice = Prompt.ask("[info]Enter environment #[/info]", default='1').strip()
        if env_choice.isdigit() and 1 <= int(env_choice) <= len(ENVIRONMENTS):
            env = ENVIRONMENTS[int(env_choice) - 1]
            break
        console.print("[warning]Please enter a number between 1 and 4.[/warning]")

    console.print(f"[success]Environment set to:[/success] [highlight]{env}[/highlight]\n")

    # ── Mode selection ───────────────────────────────────────────────────────
    show_mode_menu(console)

    while True:
        mode_choice = Prompt.ask("[info]Enter mode #[/info]", default='2').strip()
        if mode_choice.isdigit() and 1 <= int(mode_choice) <= len(MODES):
            mode = int(mode_choice)
            break
        console.print(f"[warning]Please enter 1 or 2.[/warning]")

    # ── Open Pulsar connection once for the whole session ────────────────────
    pulsar_client = PulsarClient()
    pulsar_client.set_logging(True)
    try:
        pulsar_client.open()
        console.print("[success]Pulsar connection established.[/success]")
    except Exception as exc:
        console.print(f"[danger]Could not connect to Pulsar: {exc}[/danger]")
        return

    try:
        # ── Mode 1: Clean all messages ───────────────────────────────────────
        if mode == 1:
            clean_all(console, pulsar_client, env)
            return

        # ── Mode 2: Read messages (existing flow) ────────────────────────────
        events = build_event_list()
        total_pages = (len(events) + PAGE_SIZE - 1) // PAGE_SIZE
        page = 0

        while True:
            show_page(console, events, page, env)

            choice = Prompt.ask("[info]Select an event # or command[/info]").strip().lower()

            if choice == "q":
                console.print("[muted]Goodbye![/muted]")
                break

            elif choice == "n":
                if page < total_pages - 1:
                    page += 1
                else:
                    console.print("[warning]Already on the last page.[/warning]")

            elif choice == "p":
                if page > 0:
                    page -= 1
                else:
                    console.print("[warning]Already on the first page.[/warning]")

            elif choice.isdigit():
                local_idx = int(choice) - 1          # 0-based within current page
                global_idx = page * PAGE_SIZE + local_idx

                if 0 <= local_idx < PAGE_SIZE and global_idx < len(events):
                    event_name, topic = events[global_idx]

                    # Ask for message count with default
                    raw_count = Prompt.ask(
                        f"[info]How many messages to read?[/info] "
                        f"[muted](default: {DEFAULT_MSG_COUNT})[/muted]",
                        default=str(DEFAULT_MSG_COUNT),
                    ).strip()
                    search_tef = Prompt.ask("Enter the reference to search for", default=None)
                    try:
                        msg_count = int(raw_count)
                        if msg_count < 1:
                            raise ValueError
                    except ValueError:
                        console.print(
                            f"[warning]Invalid number, using default ({DEFAULT_MSG_COUNT}).[/warning]"
                        )
                        msg_count = DEFAULT_MSG_COUNT

                    read_messages(console, pulsar_client, timestamp, event_name, topic, env, msg_count, search_str=search_tef)
                    Prompt.ask("\n[muted]Press Enter to return to the menu[/muted]")
                else:
                    console.print("[warning]Invalid selection. Pick a number shown in the table.[/warning]")

            else:
                console.print("[warning]Unknown command. Use a number, N, P, or Q.[/warning]")

    finally:
        pulsar_client.close()
        console.print("[muted]Pulsar connection closed.[/muted]")

if __name__ == "__main__":
    asyncio.run(main_menu())
