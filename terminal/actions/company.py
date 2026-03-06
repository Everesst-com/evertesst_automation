import asyncio
import secrets
from cli.cli_data import CliData
from libraries.companyV2 import CompanyV2
from logger import log_company_created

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
    company_name = console.input("[green]Company ESS reference: [/green]").strip()
    if not company_name:
        company_name = f"COMP{secrets.token_hex(2)}"
        console.print(f"[dim]Geen naam ingegeven, gebruik: '{company_name}'[/dim]")
    
    console.print(f"\n[yellow]Aanmaken: '{company_name}'...[/yellow]")

    async def _run():
        builder = CompanyV2(
            client=data.get_client(),
            company_ess_reference=company_name,
            generate_end_date=False,
            skip_if_exists=True,
        )
        return await builder.build()

    try:
        result = _get_loop().run_until_complete(_run())  # ← aangepast
        log_company_created(company_name)
        data.set_company(result)
        console.print(f"[bold green]✅ Company aangemaakt: {result.get('company_id')}[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None


def action_load_company(data: CliData):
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