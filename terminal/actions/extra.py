import os

console = None

_LOGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "logs")
_LOG_FILE = os.path.join(_LOGS_DIR, "history.log")
_SESSION_FILE = os.path.join(_LOGS_DIR, "session_store.json")


def init(c, env: str = None):
    global console, _LOG_FILE, _SESSION_FILE
    console = c
    if env:
        env_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "logs", env)
        _LOG_FILE = os.path.join(env_dir, "history.log")
        _SESSION_FILE = os.path.join(env_dir, "session_store.json")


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
    console.print("[bold green]✅ Logs en session store gewist.[/bold green]")
    return None
