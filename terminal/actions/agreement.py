import asyncio
import secrets
from cli.cli_data import CliData
from libraries.agreement import AgreementBuilder
from terminal.logger import log_agreement_created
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


def _check_prerequisites(data: CliData, need_person: bool = True) -> bool:
    """Controleer of company en optioneel person aanwezig zijn."""
    if not data.get_company():
        console.print("[bold red]❌ Geen actieve company. Laad eerst een company.[/bold red]")
        return False
    if need_person and not data.get_person():
        console.print("[bold red]❌ Geen actieve werknemer. Laad eerst een werknemer.[/bold red]")
        return False
    return True


def action_create_structural_agreement(data: CliData):
    """Maak een structureel agreement aan voor de actieve werknemer."""
    if not _check_prerequisites(data):
        return None

    company = data.get_company()
    person = data.get_person()
    console.print("\n[bold]Structureel agreement aanmaken[/bold]")
    agreement_ess_reference = console.input("[green]ESS reference agreement: [/green]").strip()
    if not agreement_ess_reference:
        agreement_ess_reference = f"AGR{secrets.token_hex(2)}"
        console.print(f"[dim]Geen ESS reference ingegeven, gebruik: '{agreement_ess_reference}'[/dim]")

    start_date = console.input(f"[green]Startdatum (DD-MM-YYYY) [default: 01-01-2023]: [/green]").strip()
    if not start_date:
        start_date = "2023-01-01"
    else:
        try:
            start_date = parse_date(start_date)
        except ValueError as e:
            console.print(f"[bold red]❌ {e}[/bold red]")
            return None
    console.print(f"\n[yellow]Aanmaken structureel agreement: '{agreement_ess_reference}'...[/yellow]")

    async def _run():
        builder = AgreementBuilder(
            client=data.get_client(),
            person_ess_reference=person["person_ess_reference"],
            service_group=company["service_group_ess_reference"],  # check welke key dit is in get_company()
            agreement_ess_reference=agreement_ess_reference,
            agreement_type="employee",
            start_date=start_date,
            generate_end_date=False,
            finalization_group=data.finalization_group,
            nature_of_work=data.nature_of_work,
            skip_if_exists=True,
            full_time_basic_wage=3000
        )
        return await builder.build()

    try:
        result = _get_loop().run_until_complete(_run())
        data.set_agreement(result)
        agreement_id = result.get("agreement_id", "")
        if isinstance(agreement_id, dict):
            agreement_id = agreement_id.get("id", "")
        session_store.add_agreement(agreement_ess_reference, agreement_id, "structureel", data.get_company().get("company_ess_reference", ""), person["person_ess_reference"])
        log_agreement_created(agreement_ess_reference, "structureel")
        console.print(f"[bold green]✅ Agreement aangemaakt: {agreement_id}[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None


def action_create_managing_director_agreement(data: CliData):
    """Maak een managing director agreement aan voor de actieve werknemer."""
    if not _check_prerequisites(data):
        return None

    company = data.get_company()
    person = data.get_person()
    console.print("\n[bold]Managing director agreement aanmaken[/bold]")
    agreement_ess_reference = console.input("[green]ESS reference agreement: [/green]").strip()
    if not agreement_ess_reference:
        agreement_ess_reference = f"AGR{secrets.token_hex(2)}"
        console.print(f"[dim]Geen ESS reference ingegeven, gebruik: '{agreement_ess_reference}'[/dim]")

    start_date = console.input(f"[green]Startdatum (DD-MM-YYYY) [default: 01-01-2023]: [/green]").strip()
    if not start_date:
        start_date = "2023-01-01"
    else:
        try:
            start_date = parse_date(start_date)
        except ValueError as e:
            console.print(f"[bold red]❌ {e}[/bold red]")
            return None

    console.print(f"\n[yellow]Aanmaken managing director agreement: '{agreement_ess_reference}'...[/yellow]")

    async def _run():
        builder = AgreementBuilder(
            client=data.get_client(),
            person_ess_reference=person["person_ess_reference"],
            service_group=company["service_group_ess_reference"],
            agreement_ess_reference=agreement_ess_reference,
            agreement_type="employee",
            start_date=start_date,
            generate_end_date=False,
            finalization_group=data.finalization_group,
            nature_of_work=data.nature_of_work,
            skip_if_exists=True,
        )
        return await builder.build()

    try:
        result = _get_loop().run_until_complete(_run())
        data.set_agreement(result)
        agreement_id = result.get("agreement_id", "")
        if isinstance(agreement_id, dict):
            agreement_id = agreement_id.get("id", "")
        session_store.add_agreement(agreement_ess_reference, agreement_id, "bedrijfsleider", data.get_company().get("company_ess_reference", ""), person["person_ess_reference"])
        log_agreement_created(agreement_ess_reference, "managing director")
        console.print(f"[bold green]✅ Agreement aangemaakt: {agreement_id}[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None


def action_create_occasional_agreement(data: CliData):
    """Maak een occasioneel agreement aan voor de actieve werknemer."""
    if not _check_prerequisites(data):
        return None

    company = data.get_company()
    person = data.get_person()
    console.print("\n[bold]Occasioneel agreement aanmaken[/bold]")
    agreement_ess_reference = console.input("[green]ESS reference agreement: [/green]").strip()
    if not agreement_ess_reference:
        agreement_ess_reference = f"AGR{secrets.token_hex(2)}"
        console.print(f"[dim]Geen ESS reference ingegeven, gebruik: '{agreement_ess_reference}'[/dim]")

    start_date = console.input("[green]Startdatum (DD-MM-YYYY) [default: 01-01-2023]: [/green]").strip()
    if not start_date:
        start_date = "2023-01-01"
    else:
        try:
            start_date = parse_date(start_date)
        except ValueError as e:
            console.print(f"[bold red]❌ {e}[/bold red]")
            return None

    end_date = console.input("[green]Einddatum (DD-MM-YYYY): [/green]").strip()
    if not end_date:
        console.print("[bold red]❌ Einddatum is verplicht voor een occasioneel agreement.[/bold red]")
        return None
    try:
        end_date = parse_date(end_date)
    except ValueError as e:
        console.print(f"[bold red]❌ {e}[/bold red]")
        return None

    console.print(f"\n[yellow]Aanmaken occasioneel agreement: '{agreement_ess_reference}'...[/yellow]")

    async def _run():
        builder = AgreementBuilder(
            client=data.get_client(),
            person_ess_reference=person["person_ess_reference"],
            service_group=company["service_group_ess_reference"],
            agreement_ess_reference=agreement_ess_reference,
            agreement_type="employee",
            is_flexi=True,
            start_date=start_date,
            end_date=end_date,
            generate_end_date=False,
            finalization_group=data.finalization_group,
            nature_of_work=data.nature_of_work,
            skip_if_exists=True,
        )
        return await builder.build()

    try:
        result = _get_loop().run_until_complete(_run())
        data.set_agreement(result)
        agreement_id = result.get("agreement_id", "")
        if isinstance(agreement_id, dict):
            agreement_id = agreement_id.get("id", "")
        session_store.add_agreement(agreement_ess_reference, agreement_id, "occasioneel", data.get_company().get("company_ess_reference", ""), person["person_ess_reference"])
        log_agreement_created(agreement_ess_reference, "occasioneel")
        console.print(f"[bold green]✅ Agreement aangemaakt: {agreement_id}[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None


def action_load_agreement(data: CliData):
    """Laad een bestaand agreement op via ESS reference."""
    if not _check_prerequisites(data):
        return None
    console.print("\n[bold]Agrmeent laden[/bold]")
    agreement_ess_reference = console.input("[green]ESS reference agreement: [/green]").strip()
    if not agreement_ess_reference:
        console.print("[red]Geen ESS reference ingegeven.[/red]")
        return None

    console.print(f"[bold green]Agreement '{agreement_ess_reference}' ingesteld als actief.[/bold green]")
    data.set_agreement({"agreement_ess_reference": agreement_ess_reference})
    return data.get_agreement()