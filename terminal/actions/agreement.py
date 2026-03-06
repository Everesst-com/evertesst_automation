import asyncio
import secrets
from cli.cli_data import CliData
from libraries.agreementV2 import AgreementV2
from terminal.logger import log_agreement_created
from terminal import session_store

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
    agreement_ess_reference = f"AGR{secrets.token_hex(2)}"

    agreement_ess_reference = console.input("[green]ESS reference agreement: [/green]").strip()
    if not agreement_ess_reference:
        agreement_ess_reference = f"AGR{secrets.token_hex(2)}"
        console.print(f"[dim]Geen ESS reference ingegeven, gebruik: '{agreement_ess_reference}'[/dim]")

    start_date = console.input(f"[green]Startdatum (YYYY-MM-DD) [default: 2023-01-01]: [/green]").strip()
    if not start_date:
        start_date = "2023-01-01"
    console.print(f"\n[yellow]Aanmaken structureel agreement: '{agreement_ess_reference}'...[/yellow]")

    async def _run():
        builder = AgreementV2(
            client=data.get_client(),
            person_id=person["person_id"],
            service_group_id=company["service_group_id"],
            company_id=company["company_id"],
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
        session_store.add_agreement(agreement_ess_reference, result.get("agreement_id", ""), "structureel", data.get_company().get("company_ess_reference", ""))
        log_agreement_created(agreement_ess_reference, "structureel")
        console.print(f"[bold green]✅ Agreement aangemaakt: {result.get('agreement_id')}[/bold green]")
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

    agreement_ess_reference = console.input("[green]ESS reference agreement: [/green]").strip()
    if not agreement_ess_reference:
        agreement_ess_reference = f"AGR{secrets.token_hex(2)}"
        console.print(f"[dim]Geen ESS reference ingegeven, gebruik: '{agreement_ess_reference}'[/dim]")

    start_date = console.input(f"[green]Startdatum (YYYY-MM-DD) [default: 2023-01-01]: [/green]").strip()
    if not start_date:
        start_date = "2023-01-01"

    console.print(f"\n[yellow]Aanmaken managing director agreement: '{agreement_ess_reference}'...[/yellow]")

    async def _run():
        builder = AgreementV2(
            client=data.get_client(),
            person_id=person["person_id"],
            service_group_id=company["service_group_id"],
            company_id=company["company_id"],
            agreement_ess_reference=agreement_ess_reference,
            agreement_type="managing_director",
            start_date=start_date,
            generate_end_date=False,
            finalization_group=data.finalization_group,
            skip_if_exists=True,
        )
        return await builder.build()

    try:
        result = _get_loop().run_until_complete(_run())
        data.set_agreement(result)
        session_store.add_agreement(agreement_ess_reference, result.get("agreement_id", ""), "bedrijfsleider", data.get_company().get("company_ess_reference", ""))
        log_agreement_created(agreement_ess_reference, "managing director")
        console.print(f"[bold green]✅ Agreement aangemaakt: {result.get('agreement_id')}[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None


def action_load_agreement(data: CliData):
    """Laad een bestaand agreement op via ESS reference."""
    if not _check_prerequisites(data):
        return None

    agreement_ess_reference = console.input("[green]ESS reference agreement: [/green]").strip()
    if not agreement_ess_reference:
        console.print("[red]Geen ESS reference ingegeven.[/red]")
        return None

    # Laden zetten we rechtstreeks in CliData zonder builder
    # want AgreementV2 heeft geen get_agreement_by_ess_reference methode
    console.print(f"[dim]Agreement '{agreement_ess_reference}' ingesteld als actief.[/dim]")
    data.set_agreement({"agreement_ess_reference": agreement_ess_reference})
    return data.get_agreement()