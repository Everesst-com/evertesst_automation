import asyncio
import secrets
from cli.cli_data import CliData
from libraries.company_car import CompanyCarBuilder
from terminal.logger import log_company_car_created, log_company_car_assigned
from terminal import session_store
from terminal.utils import parse_date

console = None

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


def _check_prerequisites(data: CliData, need_agreement: bool = False) -> bool:
    if not data.get_company():
        console.print("[bold red]❌ Geen actieve company. Laad eerst een company.[/bold red]")
        return False
    if need_agreement and not data.get_agreement():
        console.print("[bold red]❌ Geen actief agreement. Laad eerst een agreement.[/bold red]")
        return False
    return True


def action_create_company_car(data: CliData):
    """Maak een company car aan voor de actieve company."""
    if not _check_prerequisites(data):
        return None

    company = data.get_company()
    console.print("\n[bold]Company car aanmaken[/bold]")
    car_ess_reference = console.input("[green]ESS reference company car: [/green]").strip()
    if not car_ess_reference:
        car_ess_reference = f"CAR{secrets.token_hex(2)}"
        console.print(f"[dim]Geen ESS reference ingegeven, gebruik: '{car_ess_reference}'[/dim]")

    start_date = console.input("[green]Startdatum (DD-MM-YYYY) [default: 01-01-2023]: [/green]").strip()
    if not start_date:
        start_date = "2023-01-01"
    else:
        try:
            start_date = parse_date(start_date)
        except ValueError as e:
            console.print(f"[bold red]❌ {e}[/bold red]")
            return None

    license_plate = console.input("[green]Nummerplaat [leeg = automatisch]: [/green]").strip() or None
    fuel_type_input = console.input("[green]Brandstoftype (DIESEL/PETROL/LPG/CNG/ELECTRIC/HYBRID) [leeg = automatisch]: [/green]").strip().upper() or None
    if fuel_type_input and fuel_type_input not in ("DIESEL", "PETROL", "LPG", "CNG", "ELECTRIC", "HYBRID"):
        console.print("[bold red]❌ Ongeldig brandstoftype.[/bold red]")
        return None

    catalog_value_input = console.input("[green]Cataloguswaarde (EUR) [leeg = automatisch]: [/green]").strip()
    catalog_value = float(catalog_value_input) if catalog_value_input else None

    co2_input = console.input("[green]CO2 (g/km) [leeg = automatisch]: [/green]").strip()
    carbon_dioxide = int(co2_input) if co2_input else None

    console.print(f"\n[yellow]Aanmaken company car: '{car_ess_reference}'...[/yellow]")

    async def _run():
        builder = CompanyCarBuilder(
            client=data.get_client(),
            company_ess_reference=company["company_ess_reference"],
            company_car_ess_reference=car_ess_reference,
            start_date=start_date,
            generate_end_date=False,
            license_plate=license_plate,
            fuel_type=fuel_type_input,
            catalog_value=catalog_value,
            carbon_dioxide=carbon_dioxide,
            skip_if_exists=True,
        )
        await builder.create_company_car()
        return builder

    try:
        builder = _get_loop().run_until_complete(_run())
        car_id = builder.company_car_id or ""
        session_store.add_company_car(car_ess_reference, car_id, company["company_ess_reference"])
        log_company_car_created(car_ess_reference)
        console.print(f"[bold green]✅ Company car aangemaakt: {car_id}[/bold green]")
        return {
            "company_car_ess_reference": car_ess_reference,
            "company_car_id": car_id,
            "license_plate": builder.license_plate,
            "fuel_type": builder.fuel_type,
            "catalog_value": builder.catalog_value,
        }
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None


def action_assign_company_car(data: CliData):
    """Wijs een bestaande company car toe aan het actieve agreement."""
    if not _check_prerequisites(data, need_agreement=True):
        return None

    company = data.get_company()
    agreement = data.get_agreement()
    agreement_ess_reference = agreement.get("agreement_ess_reference", "")

    console.print("\n[bold]Company car toewijzen[/bold]")

    car_ess_reference = console.input("[green]ESS reference company car: [/green]").strip()
    if not car_ess_reference:
        console.print("[bold red]❌ Geen ESS reference ingegeven.[/bold red]")
        return None

    start_date = console.input("[green]Startdatum toewijzing (DD-MM-YYYY) [default: 01-01-2023]: [/green]").strip()
    if not start_date:
        start_date = "2023-01-01"
    else:
        try:
            start_date = parse_date(start_date)
        except ValueError as e:
            console.print(f"[bold red]❌ {e}[/bold red]")
            return None

    agreement_type_input = console.input("[green]Agreement type (employee/managing_director) [default: employee]: [/green]").strip().lower()
    if not agreement_type_input:
        agreement_type_input = "employee"
    if agreement_type_input not in ("employee", "managing_director"):
        console.print("[bold red]❌ Ongeldig agreement type.[/bold red]")
        return None

    console.print(f"\n[yellow]Toewijzen company car '{car_ess_reference}' aan agreement '{agreement_ess_reference}'...[/yellow]")

    async def _run():
        builder = CompanyCarBuilder(
            client=data.get_client(),
            company_ess_reference=company["company_ess_reference"],
            company_car_ess_reference=car_ess_reference,
            start_date=start_date,
            generate_end_date=False,
            skip_if_exists=True,
        )
        return await builder.assign_to_agreement(
            agreement_ess_reference=agreement_ess_reference,
            agreement_type=agreement_type_input,
        )

    try:
        result = _get_loop().run_until_complete(_run())
        log_company_car_assigned(car_ess_reference, agreement_ess_reference)
        console.print(f"[bold green]✅ Company car toegewezen aan agreement '{agreement_ess_reference}'.[/bold green]")
        return {
            "company_car_ess_reference": car_ess_reference,
            "agreement_ess_reference": agreement_ess_reference,
            "status": result.get("status"),
        }
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None
