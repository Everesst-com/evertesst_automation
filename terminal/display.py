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
    table.add_row("Start date", data.get("start_date", ""))
    table.add_row("Contract ESS", data.get("contract_ess_reference", ""))
    console.print(Panel(table, title="[bold green]✅ Company created succesfully![/bold green]"))

def show_employee(data: dict):
    table = Table(show_header=False, box=None, padding=(0, 2))
    table.add_column(style="dim")
    table.add_column(style="bold cyan")
    table.add_row("ESS Reference", data.get("person_ess_reference", ""))
    table.add_row("Person ID", data.get("person_id", ""))
    table.add_row("SSIN", data.get("ssin", ""))
    console.print(Panel(table, title="[bold green]✅ Employee created succesfully![/bold green]"))

def show_agreement(data: dict):
    table = Table(show_header=False, box=None, padding=(0, 2))
    table.add_column(style="dim")
    table.add_column(style="bold cyan")
    table.add_row("ESS Reference", data.get("agreement_ess_reference", ""))
    agreement_id = data.get("agreement_id", "")
    if isinstance(agreement_id, dict):
        agreement_id = agreement_id.get("id", "")
    table.add_row("Agreement ID", agreement_id)
    table.add_row("Type", data.get("agreement_type", ""))
    table.add_row("Start date", data.get("start_date", ""))
    console.print(Panel(table, title="[bold green]✅ Agreement created succesfully![/bold green]"))

def show_finalization(data: dict):
    table = Table(show_header=False, box=None, padding=(0, 2))
    table.add_column(style="dim")
    table.add_column(style="bold cyan")

    if data.get("skipped_reason"):
        table.add_row("Skipped", data["skipped_reason"])
    else:
        periods = data.get("periods_processed", [])
        table.add_row("Periodes processed", str(len(periods)))
        table.add_row("Succes", "✅ Yes" if data.get("success") else "❌ No")
        for p in periods:
            label = p.get("period_end", "")
            status = p.get("finalized_status") or p.get("status", "")
            table.add_row(label, status)
        errors = data.get("errors", [])
        if errors:
            for err in errors:
                table.add_row(f"[red]{err.get('period_end', '')}[/red]", f"[red]{err.get('error', '')}[/red]")

    console.print(Panel(table, title="[bold green]✅ Wages finalized[/bold green]"))


def show_company_car(data: dict):
    table = Table(show_header=False, box=None, padding=(0, 2))
    table.add_column(style="dim")
    table.add_column(style="bold cyan")
    table.add_row("ESS Reference", data.get("company_car_ess_reference", ""))
    table.add_row("Company Car ID", data.get("company_car_id", ""))
    table.add_row("License plate", data.get("license_plate", ""))
    table.add_row("Fuel", data.get("fuel_type", ""))
    table.add_row("Catalogue value", str(data.get("catalog_value", "")))
    console.print(Panel(table, title="[bold green]✅ Company car created succesfully![/bold green]"))


def show_performances(data: dict):
    table = Table(show_header=False, box=None, padding=(0, 2))
    table.add_column(style="dim")
    table.add_column(style="bold cyan")
    table.add_row("Agreement ESS Ref", data.get("agreement_ess_reference", ""))
    table.add_row("Total amount of days", str(data.get("total_days", "")))
    table.add_row("Total entries", str(data.get("total_entries", "")))

    summary = data.get("calendar_days", {})
    if summary:
        dates = sorted(summary.keys())
        table.add_row("From", dates[0])
        table.add_row("Till", dates[-1])

        codes = {
            entry["workTimeElementCode"]
            for day in summary.values()
            for entry in day["entries"]
        }
        table.add_row("Codes", ", ".join(sorted(codes)))

    console.print(Panel(table, title="[bold green]✅ Performances registerred succesfully![/bold green]"))