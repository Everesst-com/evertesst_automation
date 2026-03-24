import asyncio
import secrets
from cli.cli_data import CliData
from libraries.companyV2 import CompanyV2
from terminal.logger import log_company_created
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



def action_create_new_company(data: CliData):
    console.print("\n[bold]Company aanmaken[/bold]")
    company_name = console.input("[green]Company ESS reference: [/green]").strip()
    if not company_name:
        company_name = f"COMP{secrets.token_hex(2)}"
        console.print(f"[dim]Geen naam ingegeven, gebruik: '{company_name}'[/dim]")

    start_date = console.input(f"[green]Startdatum (DD-MM-YYYY) [default: 01-01-2023]: [/green]").strip()
    if not start_date:
        start_date = "2023-01-01"
    else:
        try:
            start_date = parse_date(start_date)
        except ValueError as e:
            console.print(f"[bold red]❌ {e}[/bold red]")
            return None
    
    console.print(f"\n[yellow]Aanmaken: '{company_name}'...[/yellow]")

    async def _run():
        builder = CompanyV2(
            client=data.get_client(),
            company_ess_reference=company_name,
            start_date=start_date,
            generate_end_date=False,
            skip_if_exists=True,
        )
        return await builder.build()

    try:
        result = _get_loop().run_until_complete(_run())  # ← aangepast
        async def _fetch(): # Dit is tijdelijk totdat service_group_id niet in comment staat
            builder = CompanyV2(
                client=data.get_client(),
                company_ess_reference=company_name,
                generate_end_date=False,
            )
            return await builder.get_company_by_ess_reference(company_name)
        full_result = _get_loop().run_until_complete(_fetch())
        data.set_company(full_result)
        session_store.add_company(company_name, full_result.get("company_id", ""))
        log_company_created(company_name)
        console.print(f"[bold green]✅ Company aangemaakt: {result.get('company_id')}[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None


def action_load_company(data: CliData):
    console.print("\n[bold]Company laden[/bold]")
    company_name = console.input("[green]ESS reference: [/green]").strip()
    if not company_name:
        console.print("[red]Geen naam ingegeven.[/red]")
        return None
    

    async def _run():
        builder = CompanyV2(
            client=data.get_client(),
            company_ess_reference=company_name,
            generate_end_date=False,
            skip_if_exists=True,
        )
        return await builder.get_company_by_ess_reference(company_name)

    try:
        result = _get_loop().run_until_complete(_run())
        if result:
            data.set_company(result)
            console.print(f"[bold green]✅ Company geladen: {result.get('company_id')}[/bold green]")
        else:
            console.print(f"[red]❌ Company '{company_name}' niet gevonden.[/red]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None