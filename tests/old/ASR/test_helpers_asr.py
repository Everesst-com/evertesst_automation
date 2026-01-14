"""Shared helpers for ASR (Automated Social Risk) tests."""
import asyncio
import secrets
from typing import Dict, Any, List

from resources.utils.date_helpers import get_date, convert_to_datetime
from libraries.factory import BuilderFactory
from resources.services.social_risk_declaration_service import service as SocialRiskDeclarationService


async def create_asr_setup(
    client,
    prefix: str,
    start_date: str,
    wage_period_end_date: str,
    **kwargs
) -> tuple[BuilderFactory, Dict[str, Any], str]:
    """
    Create setup for ASR testing.
    
    Args:
        client: Test client
        prefix: Prefix for ESS references
        start_date: Global start date
        wage_period_end_date: Wage validation end date
        **kwargs: Additional setup parameters
        
    Returns:
        Tuple of (factory, setup, triggered_at)
    """
    initial_wage_period_end_date = get_date(months=2, day=31)
    
    factory = BuilderFactory(
        client=client,
        global_start_date=start_date,
        global_end_date="",
        finalization_group="FG_1",
        skip_if_exists=True,
    )

    random_hash = secrets.token_hex(2)
    setup = await factory.create_full_setup(
        company_ess_reference=f"{prefix}{random_hash}",
        person_ess_reference=f"w{prefix}{random_hash}",
        agreement_type="employee",
        nature_of_work=kwargs.pop("nature_of_work", "WHITE_COLLAR"),
        wage_validation_end_date=initial_wage_period_end_date,
        **kwargs
    )

    triggered_at = convert_to_datetime(setup["wage_validation"]["results"][0]["creationTime"])

    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]

    return factory, setup, triggered_at


async def finalize_and_verify_declarations(
    client,
    wage_workflow,
    wage_period_end_date: str,
    start_date: str,
    person_ssin: str,
    company_ess_ref: str,
    scenario_subrisks: List[str],
    expected_scenarios: Dict[str, str]
):
    """
    Finalize wages and verify social risk declarations.
    
    Args:
        client: Test client
        wage_workflow: Wage workflow instance
        wage_period_end_date: Period end date
        start_date: Start date
        person_ssin: Person SSIN
        company_ess_ref: Company ESS reference
        scenario_subrisks: List of scenario/subrisk combinations
        expected_scenarios: Dict mapping scenario names to expected subrisk codes
    """
    finalization_result = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
    )
    assert finalization_result["success"]

    await asyncio.sleep(2)

    declarations_result = await SocialRiskDeclarationService.v1.declaration_overviews.get(
        client,
        ssin=person_ssin,
        company_ess_reference=company_ess_ref,
        scenario_subrisks=scenario_subrisks,
    )
    
    assert declarations_result.body.get("totalElements") == len(expected_scenarios)
    declarations = declarations_result.body.get("content")
    
    for scenario, expected_subrisk in expected_scenarios.items():
        from src.utils.json_helpers import find_object_by_key_value
        declaration = find_object_by_key_value(declarations, "scenario", scenario)
        assert declaration is not None, f"Declaration for {scenario} not found"
        assert declaration.get("subRisks")[0] == expected_subrisk
