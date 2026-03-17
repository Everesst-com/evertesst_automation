import asyncio
import secrets
from cli.cli_data import CliData
from libraries.personV2 import PersonV2
from terminal.logger import log_employee_created
from terminal import session_store
from terminal.utils import parse_date

console = None  # wordt gezet via init() in main.py

def _get_loop():
    try:
        return asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        return loop

def init(c):
    global console
    console = c


def action_create_new_employee(data: CliData):
    """Maak een nieuwe werknemer aan."""
    company = data.get_company()
    if not company:
        console.print("[bold red]❌ Geen actieve company. Laad eerst een company.[/bold red]")
        return None

    console.print("\n[bold]Werknemer aanmaken[/bold]")
    person_ess_reference = console.input("[green]ESS reference werknemer: [/green]").strip()
    if not person_ess_reference:
        person_ess_reference = f"PERS{secrets.token_hex(2)}"
        console.print(f"[dim]Geen ESS reference ingegeven, gebruik: '{person_ess_reference}'[/dim]")

    fiscal_start_date = console.input(
    f"[green]Fiscale startdatum (DD-MM-YYYY, leeg = {data.global_start_date}): [/green]").strip()
    if not fiscal_start_date:
        fiscal_start_date = data.global_start_date
    else:
        try:
            fiscal_start_date = parse_date(fiscal_start_date)
        except ValueError as e:
            console.print(f"[bold red]❌ {e}[/bold red]")
            return None

    async def _run():
        builder = PersonV2(
            client=data.get_client(),
            person_ess_reference=person_ess_reference,
            company_id=company["company_id"],
            skip_if_exists=True,
        )
        builder.body["fiscalSituations"][0]["period"] = {"startDate": fiscal_start_date}
        return await builder.build()

    try:
        result = _get_loop().run_until_complete(_run())
        session_store.add_employee(result.get("person_ess_reference", ""), result.get("person_id", ""), data.get_company().get("company_ess_reference", ""))
        log_employee_created(result.get("person_ess_reference", ""))
        data.set_person(result)
        console.print(f"[bold green]✅ Werknemer aangemaakt: {result.get('person_id')}[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None


def action_load_employee(data: CliData):
    """Laad een bestaande werknemer op via ESS reference."""
    company = data.get_company()
    if not company:
        console.print("[bold red]❌ Geen actieve company. Laad eerst een company.[/bold red]")
        return None
    
    console.print("\n[bold]Werknemer laden[/bold]")
    person_ess_reference = console.input("[green]ESS reference werknemer: [/green]").strip()
    if not person_ess_reference:
        console.print("[red]Geen ESS reference ingegeven.[/red]")
        return None

    async def _run():
        builder = PersonV2(
            client=data.get_client(),
            person_ess_reference=person_ess_reference,
            company_id=company["company_id"],
            skip_if_exists=True,
        )
        
        return await builder.get_person_by_ess_reference(person_ess_reference)

    try:
        result = _get_loop().run_until_complete(_run())
        if result:
            data.set_person(result)
            console.print(f"[bold green]✅ Werknemer geladen: {result.get('person_id')}[/bold green]")
        else:
            console.print(f"[red]❌ Werknemer '{person_ess_reference}' niet gevonden.[/red]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None