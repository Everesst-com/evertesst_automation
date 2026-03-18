
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

import asyncio
from rich.console import Console
from cli.cli_data import CliData
from terminal.app_menu import Menu, MenuCategory, run_menu
import terminal.actions.company as company_actions
import terminal.actions.employee as employee_actions
import terminal.actions.agreement as agreement_actions
import terminal.actions.performances as performances_actions
import terminal.actions.wages as wages_actions
import terminal.actions.extra as extra_actions
import terminal.actions.companycar as companycar_actions
from display import *
import terminal.session_store as session_store
import terminal.logger as logger

console = Console()

# Helpers

def read_logs(n: int = 10) -> str:
    log_path = logger.LOG_PATH
    if not os.path.exists(log_path):
        return "[dim]Nog geen logs...[/dim]"
    with open(log_path, "r") as f:
        lines = f.readlines()
    recent = lines[-n:] if len(lines) >= n else lines
    return "".join(recent).strip() or "[dim]Nog geen logs...[/dim]"

# Opstarten

async def startup() -> CliData:
    data = CliData()
    data.set_console(console)
    environment = input("Environment (default: 'test4'): ").strip()
    data.env = environment or "test4" #dit is een heel luie fix
    session_store.init(data.env)
    logger.init(data.env)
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
    performances_actions.init(console)
    wages_actions.init(console)
    extra_actions.init(console, data.env)
    companycar_actions.init(console)

    return (
    Menu(title="EvertESSt Util")
    .add_category(
        MenuCategory(label="Companies", description="Beheer bedrijven + bedrijfwagens", store_key="companies")
        .add("Bestaand bedrijf laden", lambda: company_actions.action_load_company(data))
        .add("Nieuw bedrijf aanmaken", lambda: company_actions.action_create_new_company(data), result_display=show_company)
        .add("Company car aanmaken", lambda: companycar_actions.action_create_company_car(data), result_display=show_company_car)
        .add("Company car toewijzen aan agreement", lambda: companycar_actions.action_assign_company_car(data))
    )
    .add_category(
        MenuCategory(label="Employees", description="Beheer werknemers", store_key="employees")
        .add("Bestaande werknemer laden", lambda: employee_actions.action_load_employee(data))
        .add("Nieuwe werknemer aanmaken", lambda: employee_actions.action_create_new_employee(data), result_display=show_employee)
    )
    .add_category(
        MenuCategory(label="Agreements", description="Beheer agreements", store_key="agreements")
        .add("Bestaand agreement laden", lambda: agreement_actions.action_load_agreement(data))
        .add("Structureel agreement aanmaken", lambda: agreement_actions.action_create_structural_agreement(data), result_display=show_agreement)
        .add("Occasioneel agreement aanmaken", lambda: agreement_actions.action_create_occasional_agreement(data), result_display=show_agreement)
        .add("Managing director agreement aanmaken", lambda: agreement_actions.action_create_managing_director_agreement(data), result_display=show_agreement)
        .add("Performance toevoegen", lambda: performances_actions.action_add_performances(data), result_display=show_performances)
        .add("Wage elements toevoegen", lambda: wages_actions.action_add_wage_elements(data))
        .add("Loon finaliseren (employee)", lambda: wages_actions.action_finalize_employee_wages(data), result_display=show_finalization)
        .add("Loon finaliseren (bedrijfsleider)", lambda: wages_actions.action_finalize_managing_director_wages(data), result_display=show_finalization)
    )
    .add_category(
        MenuCategory(label="Extra", description="Hulpmiddelen")
        .add("Logs wissen", lambda: extra_actions.action_clear_logs())
        .add("Session store wissen", lambda: extra_actions.action_clear_session_store())
        .add("Alles wissen", lambda: extra_actions.action_clear_all())
    )
)


# Entry point

if __name__ == "__main__":
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    data = loop.run_until_complete(startup())
    menu = build_menu(data)
    run_menu(menu, read_logs, data)