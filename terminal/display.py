from rich.panel import Panel
from rich.table import Table
from rich.console import Console

console = Console()

def show_company(data: dict):
    table = Table(show_header=False, box=None, padding=(0, 2))
    table.add_column(style="dim")
    table.add_column(style="bold cyan")
    table.add_row("ESS Reference", data.get("company_ess_reference", ""))
    table.add_row("Company ID", data.get("company_id", ""))
    table.add_row("Start datum", data.get("start_date", ""))
    table.add_row("Contract ESS", data.get("contract_ess_reference", ""))
    console.print(Panel(table, title="[bold green]✅ Company aangemaakt[/bold green]"))

def show_employee(data: dict):
    table = Table(show_header=False, box=None, padding=(0, 2))
    table.add_column(style="dim")
    table.add_column(style="bold cyan")
    table.add_row("ESS Reference", data.get("person_ess_reference", ""))
    table.add_row("Person ID", data.get("person_id", ""))
    table.add_row("SSIN", data.get("ssin", ""))
    console.print(Panel(table, title="[bold green]✅ Werknemer aangemaakt[/bold green]"))

def show_agreement(data: dict):
    table = Table(show_header=False, box=None, padding=(0, 2))
    table.add_column(style="dim")
    table.add_column(style="bold cyan")
    table.add_row("ESS Reference", data.get("agreement_ess_reference", ""))
    table.add_row("Agreement ID", data.get("agreement_id", ""))
    table.add_row("Type", data.get("agreement_type", ""))
    table.add_row("Start datum", data.get("start_date", ""))
    console.print(Panel(table, title="[bold green]✅ Agreement aangemaakt[/bold green]"))