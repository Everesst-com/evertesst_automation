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
from resources.services.employer_employee_service import service as EmployerEmployeeService
from terminal import session_store
from terminal.logger import log_wage_elements_added, log_wages_finalized
from terminal.utils import parse_date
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
        console.print("[bold red]❌ No active company. Load a company first.[/bold red]")
        return False
    if need_agreement and not data.get_agreement():
        console.print("[bold red]❌ No active agreement. Load an agreement first.[/bold red]")
        return False
    return True


def _ask_finalization_params() -> tuple[str, str]:
    """Vraag wage period end date en finalization type op."""
    wage_period_end_date_raw = console.input("[green]Wage period end date (DD-MM-YYYY): [/green]").strip()
    try:
        wage_period_end_date = parse_date(wage_period_end_date_raw)
    except ValueError as e:
        console.print(f"[bold red]❌ {e}[/bold red]")
        return None, None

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

    console.print("\n[bold]Werknemer lonen finaliseren[/bold]")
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
        console.print(f"[dim]Current wage period start: {start_date} → process till {wage_period_end_date}[/dim]")
        return await workflow.finalize_employee_wages(
            wage_period_end_date=wage_period_end_date,
            finalization_type=finalization_type,
            start_date=start_date,
        )

    try:
        with console.status("[yellow]Gathering periods...[/yellow]") as status:
            result = _get_loop().run_until_complete(_run(status))
        log_wages_finalized(agreement["agreement_ess_reference"], wage_period_end_date, "employee")
        console.print("[bold green]✅ Finalisation finished.[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Error: {e}[/bold red]")
        return None


def action_add_wage_elements(data: CliData):
    """Voeg imposed gross wage elements toe aan het actieve agreement."""
    if not _check_prerequisites(data):
        return None

    agreement = data.get_agreement()
    agreement_ess_ref = agreement.get("agreement_ess_reference")
    agreement_id = agreement.get("agreement_id")
    if isinstance(agreement_id, dict):
        agreement_id = agreement_id.get("id", "")
    agreement_type = None

    console.print("\n[bold]Allocating wage elements [/bold]")
    stored = next(
        (a for a in session_store.get_agreements() if a["ess_reference"] == agreement_ess_ref),
        None,
    )
    if stored:
        if not agreement_id:
            agreement_id = stored.get("agreement_id")
        agreement_type = stored.get("type", "structureel")

    if not agreement_id:
        ess_ref_input = console.input("[green]ESS reference agreement: [/green]").strip()
        if not ess_ref_input:
            console.print("[bold red]❌ No agreement available.[/bold red]")
            return None

        async def _fetch_agreement_id(ess_ref: str):
            # Probeer structural
            try:
                response = await EmployerEmployeeService.test_support.structural_employee_agreements.by_ess_reference.get(
                    data.client, ess_ref
                )
                if response.body and response.body.get("agreementId"):
                    return response.body["agreementId"], "structureel"
            except Exception:
                pass
            # Probeer managing director
            try:
                response = await EmployerEmployeeService.test_support.managing_director_agreements.by_ess_reference.get(
                    data.client, ess_ref
                )
                if response.body and response.body.get("agreementId"):
                    return response.body["agreementId"], "managing_director"
            except Exception:
                pass
            return None, None

        with console.status("[yellow]Looking up agreement via API...[/yellow]"):
            agreement_id, agreement_type = _get_loop().run_until_complete(_fetch_agreement_id(ess_ref_input))

        if not agreement_id:
            console.print("[bold red]❌ Agreement not found via API.[/bold red]")
            return None

    if not agreement_type:
        agreement_type = "structureel"

    start_date_raw = console.input("[green]Period start date (DD-MM-YYYY): [/green]").strip()
    end_date_raw = console.input("[green]Period end date (DD-MM-YYYY): [/green]").strip()
    try:
        start_date = parse_date(start_date_raw)
        end_date = parse_date(end_date_raw)
    except ValueError as e:
        console.print(f"[bold red]❌ {e}[/bold red]")
        return None

    elements = []
    while True:
        code = console.input("[green]Element code (leave empty to stop): [/green]").strip()
        if not code:
            break
        def _parse_optional_float(prompt) -> float | None:
            val = console.input(prompt).strip()
            if not val:
                return None
            try:
                return float(val)
            except ValueError:
                console.print("[red]Illegal number, choosing None.[/red]")
                return None

        base_amount = _parse_optional_float("[green]Base amount (empty = None): [/green]")
        unit_amount = _parse_optional_float("[green]Unit amount (empty = None): [/green]")
        units_str = console.input("[green]Units (empty = None): [/green]").strip()
        units = float(units_str) if units_str else None

        elements.append({
            "code": code,
            "period": {"startDate": start_date, "endDate": end_date},
            "baseAmount": base_amount,
            "imposedResult": None,
            "unitAmount": unit_amount,
            "units": units,
        })
        console.print(f"[dim]Element toegevoegd: {code} = {base_amount}[/dim]")

    if not elements:
        console.print("[red]No wage elements given.[/red]")
        return None

    body = {
        "period": {"startDate": start_date, "endDate": end_date},
        "imposedGrossWageElements": elements,
    }

    console.print(f"\n[yellow]Wage element allocation to agreement '{agreement_ess_ref}'...[/yellow]")

    async def _run():
        if agreement_type == "occasioneel":
            return await EmployerEmployeeService.v2.occasional_employee_agreements.by_id.imposed_gross_wage_elements.put(
                data.get_client(), agreement_id, body
            )
        else:
            return await EmployerEmployeeService.v2.structural_employee_agreements.by_id.imposed_gross_wage_elements.put(
                data.get_client(), agreement_id, body
            )

    try:
        response = _get_loop().run_until_complete(_run())
        if response.status in [200, 204]:
            log_wage_elements_added(agreement_ess_ref, len(elements))
            console.print(f"[bold green]✅ {len(elements)} wage element(s) added.[/bold green]")
        else:
            console.print(f"[bold red]❌ Error: status {response.status}, body: {response.body}[/bold red]")
        return response
    except Exception as e:
        console.print(f"[bold red]❌ Error: {e}[/bold red]")
        return None


def action_finalize_managing_director_wages(data: CliData):
    """Finaliseer lonen voor een bedrijfsleider (managing director agreement)."""
    if not _check_prerequisites(data):
        return None
    console.print("\n[bold]Finalize managing director wages[/bold]")
    company = data.get_company()
    agreement = data.get_agreement()

    wage_period_end_date, finalization_type = _ask_finalization_params()

    console.print(f"\n[yellow]Managing director wages finalizing for agreement '{agreement.get('agreement_ess_reference')}'...[/yellow]")

    async def _run(status):
        workflow = _StopOnErrorWorkflow(
            client=data.get_client(),
            company_ess_reference=company["company_ess_reference"],
            ess_agreement=agreement["agreement_ess_reference"],
            finalization_group_code=data.finalization_group,
            status=status,
        )
        start_date, _ = await workflow.get_wage_period_dates(ess_agreement=agreement["agreement_ess_reference"])
        console.print(f"[dim]Current wage period start: {start_date} → process till {wage_period_end_date}[/dim]")
        return await workflow.finalize_managing_director_wages(
            wage_period_end_date=wage_period_end_date,
            finalization_type=finalization_type,
            start_date=start_date,
        )

    try:
        with console.status("[yellow]Gathering periods...[/yellow]") as status:
            result = _get_loop().run_until_complete(_run(status))
        log_wages_finalized(agreement["agreement_ess_reference"], wage_period_end_date, "managing director")
        console.print("[bold green]✅ Finalisation managing director finished.[/bold green]")
        return result
    except Exception as e:
        console.print(f"[bold red]❌ Error: {e}[/bold red]")
        return None
