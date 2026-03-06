
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import asyncio
from rich.console import Console
from cli.cli_data import CliData
from terminal.app_menu import Menu, MenuCategory, run_menu
import terminal.actions.company as company_actions
import terminal.actions.employee as employee_actions
import terminal.actions.agreement as agreement_actions

console = Console()

# Helpers

def read_logs(n: int = 10) -> str:
    log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "history.log")
    if not os.path.exists(log_path):
        return "[dim]Nog geen logs...[/dim]"
    with open(log_path, "r") as f:
        lines = f.readlines()
    recent = lines[-n:] if len(lines) >= n else lines
    return "".join(recent).strip() or "[dim]Nog geen logs...[/dim]"

# Opstarten

async def startup() -> CliData:
    data = CliData()
    data.env = "test" # dit is beter zodat we test1 niet volspammen (geeft wel problemen met overeenkomsten)
    data.set_console(console)
    console.print("[yellow]Client initialiseren...[/yellow]")
    await data.Init_client()
    console.print("[bold green]✅ Client klaar.[/bold green]\n")
    return data

# Menu definitie

def build_menu(data: CliData) -> Menu:
    # Geef de console door aan de action modules
    company_actions.init(console)
    employee_actions.init(console)
    agreement_actions.init(console)

    return (
        Menu(title="EvertESSt Util")
        .add_category(
            MenuCategory(label="Companies", description="Beheer bedrijven", store_key="companies")
            .add("Nieuw bedrijf aanmaken", lambda: company_actions.action_create_new_company(data))
            .add("Bestaand bedrijf laden", lambda: company_actions.action_load_company(data))
        )
        .add_category(
            MenuCategory(label="Employees", description="Beheer werknemers", store_key="employees")
            .add("Nieuwe werknemer aanmaken", lambda: employee_actions.action_create_new_employee(data))
            .add("Bestaande werknemer laden", lambda: employee_actions.action_load_employee(data))
        )
        .add_category(
            MenuCategory(label="Agreements", description="Beheer agreements", store_key="agreements")
            .add("Structureel agreement aanmaken", lambda: agreement_actions.action_create_structural_agreement(data))
            .add("Managing director agreement aanmaken", lambda: agreement_actions.action_create_managing_director_agreement(data))
            .add("Bestaand agreement laden", lambda: agreement_actions.action_load_agreement(data))
        )
        # Voeg hier later categorieën toe:
        # .add_category(
        #     MenuCategory(label="Employees", description="Beheer werknemers")
        #     .add("Nieuwe werknemer aanmaken", lambda: employee_actions.action_create_employee(data))
        # )
    )

# Entry point

if __name__ == "__main__":
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    data = loop.run_until_complete(startup())
    menu = build_menu(data)
    run_menu(menu, read_logs, data)