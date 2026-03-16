import os
<<<<<<< HEAD

=======
from terminal.logger import log_session_store_cleared
>>>>>>> 53a3f4ba6be3740072be64730ed59553eee01007

console = None

_LOGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "logs")
_LOG_FILE = os.path.join(_LOGS_DIR, "history.log")
_SESSION_FILE = os.path.join(_LOGS_DIR, "session_store.json")


def init(c):
    global console
    console = c


def action_clear_logs():
    """Wis het logbestand."""
    if not os.path.exists(_LOG_FILE):
        console.print("[dim]Geen logbestand gevonden.[/dim]")
        return None
    confirm = console.input("[yellow]Logs wissen? (j/n): [/yellow]").strip().lower()
    if confirm != "j":
        console.print("[dim]Geannuleerd.[/dim]")
        return None
    open(_LOG_FILE, "w").close()
    console.print("[bold green]✅ Logs gewist.[/bold green]")
    return None


def action_clear_session_store():
    """Wis de session store."""
    if not os.path.exists(_SESSION_FILE):
        console.print("[dim]Geen session store gevonden.[/dim]")
        return None
    confirm = console.input("[yellow]Session store wissen? (j/n): [/yellow]").strip().lower()
    if confirm != "j":
        console.print("[dim]Geannuleerd.[/dim]")
        return None
    with open(_SESSION_FILE, "w") as f:
        f.write("{}")
<<<<<<< HEAD
=======
    log_session_store_cleared()
>>>>>>> 53a3f4ba6be3740072be64730ed59553eee01007
    console.print("[bold green]✅ Session store gewist.[/bold green]")
    return None


def action_clear_all():
    """Wis zowel logs als session store."""
    confirm = console.input("[yellow]Logs én session store wissen? (j/n): [/yellow]").strip().lower()
    if confirm != "j":
        console.print("[dim]Geannuleerd.[/dim]")
        return None
    if os.path.exists(_LOG_FILE):
        open(_LOG_FILE, "w").close()
    if os.path.exists(_SESSION_FILE):
        with open(_SESSION_FILE, "w") as f:
            f.write("{}")
<<<<<<< HEAD
=======
    log_session_store_cleared()
>>>>>>> 53a3f4ba6be3740072be64730ed59553eee01007
    console.print("[bold green]✅ Logs en session store gewist.[/bold green]")
    return None
