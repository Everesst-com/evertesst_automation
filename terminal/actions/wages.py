import asyncio
import sys
import os
from cli.cli_data import CliData

# resources/actions/wages.py gebruikt interne imports als 'from services.xxx'
# daarom voegen we tijdelijk de resources-map toe aan sys.path
_resources_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../resources"))
if _resources_path not in sys.path:
    sys.path.insert(0, _resources_path)

from actions.wages import WageProcessWorkflow
from typing import Optional, List, Dict


class _StopOnErrorWorkflow(WageProcessWorkflow):
    """Zelfde als WageProcessWorkflow maar stopt bij de eerste fout en toont voortgang."""

    def __init__(self, *args, status=None, **kwargs):
        super().__init__(*args, **kwargs)
        self._status = status

    async def _process_finalization_periods(
        self,
        periods: List[str],
        finalization_type: str,
        finalization_group_id: int,
        excluded_ess_agreements: Optional[List[str]] = None,
        cancel: bool = False,
        use_individual_agreement: bool = True,
    ) -> Dict:
        results = {"periods_processed": [], "success": True, "errors": []}
        total = len(periods)

        for i, period_end in enumerate(periods, 1):
            if self._status:
                self._status.update(f"[yellow]Periode {i}/{total}: {period_end} verwerken...[/yellow]")
            try:
                should_skip, skip_reason = await self._should_skip_period(period_end, finalization_type)
                if should_skip:
                    results["periods_processed"].append({
                        "period_end": period_end,
                        "status": "skipped",
                        "reason": skip_reason,
                    })
                    continue

                finalization_id, initial_status, validated_status = await self._create_or_retrieve_finalization(
                    period_end, finalization_type, finalization_group_id, excluded_ess_agreements, use_individual_agreement
                )
                finalized_status = await self._execute_finalization_action(finalization_id, period_end, cancel)

                results["periods_processed"].append({
                    "period_end": period_end,
                    "finalization_id": finalization_id,
                    "status": "success",
                    "initial_status": initial_status,
                    "validated_status": validated_status,
                    "finalized_status": finalized_status,
                })

            except Exception as e:
                results["success"] = False
                results["errors"].append({"period_end": period_end, "error": str(e)})
                break  # stop bij eerste fout

        return results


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


def _check_prerequisites(data: CliData, need_agreement: bool = True) -> bool:
    if not data.get_company():
        console.print("[bold red]❌ Geen actieve company. Laad eerst een company.[/bold red]")
        return False
    if need_agreement and not data.get_agreement():
        console.print("[bold red]❌ Geen actief agreement. Laad eerst een agreement.[/bold red]")
        return False
    return True


def _ask_finalization_params() -> tuple[str, str]:
    """Vraag wage period end date en finalization type op."""
    wage_period_end_date = console.input("[green]Wage period end date (YYYY-MM-DD): [/green]").strip()

    console.print("[dim]1[/dim] CURRENT_WAGE_PERIOD_AND_CORRECTIONS")
    console.print("[dim]2[/dim] CORRECTIONS_ONLY")
    type_choice = console.input("[green]Finalization type (1/2, default: 1): [/green]").strip()
    finalization_type = (
        "CORRECTIONS_ONLY" if type_choice == "2" else "CURRENT_WAGE_PERIOD_AND_CORRECTIONS"
    )

    return wage_period_end_date, finalization_type


def action_finalize_employee_wages(data: CliData):
    """Finaliseer lonen voor de actieve werknemer (structureel agreement)."""
    if not _check_prerequisites(data):
        return None

    company = data.get_company()
    agreement = data.get_agreement()

    wage_period_end_date, finalization_type = _ask_finalization_params()

    console.print(f"\n[yellow]Lonen finaliseren voor agreement '{agreement.get('agreement_ess_reference')}'...[/yellow]")

    async def _run(status):
        workflow = _StopOnErrorWorkflow(
            client=data.get_client(),
            company_ess_reference=company["company_ess_reference"],
            ess_agreement=agreement["agreement_ess_reference"],
            finalization_group_code=data.finalization_group,
            status=status,
        )
        start_date, _ = await workflow.get_wage_period_dates(ess_agreement=agreement["agreement_ess_reference"])
        console.print(f"[dim]Huidige loonperiode start: {start_date} → verwerkt tot {wage_period_end_date}[/dim]")
        return await workflow.finalize_employee_wages(
            wage_period_end_date=wage_period_end_date,
            finalization_type=finalization_type,
            start_date=start_date,
        )

    try:
        with console.status("[yellow]Periodes ophalen...[/yellow]") as status:
            result = _get_loop().run_until_complete(_run(status))
        console.print("[bold green]✅ Finalisatie afgerond.[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None


def action_finalize_group_wages(data: CliData):
    """Finaliseer lonen voor de volledige finalizatiegroep van de actieve company."""
    if not _check_prerequisites(data, need_agreement=False):
        return None

    company = data.get_company()

    finalization_group_code = console.input("[green]Finalization group code (bv. FG-1): [/green]").strip() or None
    wage_period_end_date, finalization_type = _ask_finalization_params()

    console.print(f"\n[yellow]Groepslonen finaliseren voor company '{company.get('company_ess_reference')}'...[/yellow]")

    async def _run(status):
        workflow = _StopOnErrorWorkflow(
            client=data.get_client(),
            company_ess_reference=company["company_ess_reference"],
            finalization_group_code=finalization_group_code,
            status=status,
        )
        finalization_group_id = await workflow.get_finalization_group_id()
        start_date, _ = await workflow.get_wage_period_dates(finalization_group_id=finalization_group_id)
        console.print(f"[dim]Huidige loonperiode start: {start_date} → verwerkt tot {wage_period_end_date}[/dim]")
        return await workflow.finalize_group_wages(
            wage_period_end_date=wage_period_end_date,
            finalization_type=finalization_type,
            start_date=start_date,
        )

    try:
        with console.status("[yellow]Periodes ophalen...[/yellow]") as status:
            result = _get_loop().run_until_complete(_run(status))
        console.print("[bold green]✅ Groepsfinalisatie afgerond.[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None


def action_finalize_managing_director_wages(data: CliData):
    """Finaliseer lonen voor een bedrijfsleider (managing director agreement)."""
    if not _check_prerequisites(data):
        return None

    company = data.get_company()
    agreement = data.get_agreement()

    wage_period_end_date, finalization_type = _ask_finalization_params()

    console.print(f"\n[yellow]Bedrijfsleider lonen finaliseren voor agreement '{agreement.get('agreement_ess_reference')}'...[/yellow]")

    async def _run(status):
        workflow = _StopOnErrorWorkflow(
            client=data.get_client(),
            company_ess_reference=company["company_ess_reference"],
            ess_agreement=agreement["agreement_ess_reference"],
            finalization_group_code=data.finalization_group,
            status=status,
        )
        start_date, _ = await workflow.get_wage_period_dates(ess_agreement=agreement["agreement_ess_reference"])
        console.print(f"[dim]Huidige loonperiode start: {start_date} → verwerkt tot {wage_period_end_date}[/dim]")
        return await workflow.finalize_managing_director_wages(
            wage_period_end_date=wage_period_end_date,
            finalization_type=finalization_type,
            start_date=start_date,
        )

    try:
        with console.status("[yellow]Periodes ophalen...[/yellow]") as status:
            result = _get_loop().run_until_complete(_run(status))
        console.print("[bold green]✅ Finalisatie bedrijfsleider afgerond.[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Fout: {e}[/bold red]")
        return None
