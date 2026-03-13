import asyncio
from cli.cli_data import CliData
from libraries.performances import PerformancesBuilder
from terminal.logger import log_performance_added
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


def action_add_performances(data: CliData):
    agreement = data.get_agreement()
    if not agreement:
        console.print("[red]❌ Geen agreement gevonden. Maak eerst een agreement aan.[/red]")
        return None

    agreement_ess_ref = agreement.get("agreement_ess_reference")
    if not agreement_ess_ref:
        console.print("[red]❌ Agreement ESS reference niet gevonden.[/red]")
        return None

    builder = PerformancesBuilder(
        client=data.get_client(),
        agreement_ess_reference=agreement_ess_ref,
    )

    while True:
        console.print("\n[bold]Performance toevoegen[/bold]")

        start_date_raw = console.input("[green]Start datum (DD-MM-YYYY): [/green]").strip()
        end_date_raw = console.input("[green]Eind datum  (DD-MM-YYYY): [/green]").strip()
        try:
            start_date = parse_date(start_date_raw)
            end_date = parse_date(end_date_raw)
        except ValueError as e:
            console.print(f"[bold red]❌ {e}[/bold red]")
            continue
        code = console.input("[green]Code: [/green]").strip().upper()

        hours_input = console.input("[green]Uren per dag (leeg = overslaan): [/green]").strip()
        hours = float(hours_input) if hours_input else None

        skip_weekends = console.input("[green]Weekends overslaan? (j/n): [/green]").strip().lower() == "j"

        builder.add_performance(
            start_date=start_date,
            end_date=end_date,
            code=code,
            hours=hours,
            skip_weekends=skip_weekends,
        )

        log_performance_added(agreement_ess_ref, code, start_date, end_date)

        summary = builder.get_calendar_summary()
        console.print(f"[dim]Huidig totaal: {summary['total_entries']} entries over {summary['total_days']} dagen.[/dim]")

        if console.input("\n[green]Nog een performance toevoegen? (j/n): [/green]").strip().lower() != "j":
            break

    console.print("\n[yellow]Registreren...[/yellow]")

    async def _run():
        return await builder.build()

    try:
        result = _get_loop().run_until_complete(_run())
        console.print(f"[bold green]✅ {result['total_entries']} entries geregistreerd over {result['total_days']} dagen.[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None