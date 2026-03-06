
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import asyncio
from rich.console import Console
from cli.cli_data import CliData
from terminal.app_menu import Menu, MenuCategory, run_menu
import terminal.actions.company as company_actions

console = Console()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def read_logs(n: int = 10) -> str:
    log_path = os.path.abspath("history.log")
    if not os.path.exists(log_path):
        return "[dim]Nog geen logs...[/dim]"
    with open(log_path, "r") as f:
        lines = f.readlines()
    recent = lines[-n:] if len(lines) >= n else lines
    return "".join(recent).strip() or "[dim]Nog geen logs...[/dim]"


# ---------------------------------------------------------------------------
# Opstarten
# ---------------------------------------------------------------------------

async def startup() -> CliData:
    data = CliData()
    data.set_console(console)
    console.print("[yellow]Client initialiseren...[/yellow]")
    await data.Init_client()
    console.print("[bold green]✅ Client klaar.[/bold green]\n")
    return data


# ---------------------------------------------------------------------------
# Menu definitie
# ---------------------------------------------------------------------------

def build_menu(data: CliData) -> Menu:
    # Geef de console door aan de action modules
    company_actions.init(console)

    return (
        Menu(title="EverESSt Util")
        .add_category(
            MenuCategory(label="Companies", description="Beheer bedrijven")
            .add("Nieuw bedrijf aanmaken", lambda: company_actions.action_create_new_company(data))
            .add("Bestaand bedrijf laden", lambda: company_actions.action_load_company(data))
        )
        # Voeg hier later categorieën toe:
        # .add_category(
        #     MenuCategory(label="Employees", description="Beheer werknemers")
        #     .add("Nieuwe werknemer aanmaken", lambda: employee_actions.action_create_employee(data))
        # )
    )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    data = loop.run_until_complete(startup())
    menu = build_menu(data)
    run_menu(menu, read_logs)