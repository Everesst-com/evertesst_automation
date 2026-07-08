import asyncio
from typing import Dict, Optional, List

from resources.utils.date_helpers import convert_to_datetime, get_now
from libraries.factory import BuilderFactory
from resources.actions.wages import WageProcessWorkflow
from resources.services.wage_document_component import service as WageDocumentComponentService

import logging
logger = logging.getLogger(__name__)

DEFAULT_WAIT_TIMEOUT = 60

def check_wage_calculation_is_valid(wage_calculation: Dict) -> bool:
    """Returns True if the 'invalid' key exists and its value is False."""
    from resources.utils.json_helpers import find_object_by_key
    return find_object_by_key(wage_calculation, "invalid") is False

def get_triggered_at(setup: Dict):
    """Extract triggered_at timestamp from setup."""
    return convert_to_datetime(setup["wage_validation"]["results"][0]["creationTime"])

async def recalculate_wage(
    factory: BuilderFactory,
    triggered_at: str,
    wage_period_end_date: str
) -> tuple[List[Dict], Dict]:
    """Recalculate wage after performance update."""
    wage_workflow = factory.get_wage_workflow()
    triggered_at_dt = convert_to_datetime(triggered_at)
    new_results = await wage_workflow.wait_for_new_calculation(
        wage_period_end_date=wage_period_end_date,
        triggered_at=triggered_at_dt,
        timeout_seconds=DEFAULT_WAIT_TIMEOUT,
        poll_interval_seconds=2,
    )
    assert len(new_results) > 0, "No new wage calculation results found after performance update"
    new_validation = await wage_workflow.validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )
    assert new_validation["valid"], "Wage validation failed after performance update"
    return new_results, new_validation

async def get_wage_calculation_details(
    factory: BuilderFactory,
    calculation_id: str
) -> Dict:
    """Get wage calculation details."""
    wage_workflow = factory.get_wage_workflow()
    return await wage_workflow.get_wage_calculation_details(calculation_id)

async def get_wage_calculation_element_details(
    factory:BuilderFactory,
    wage_calculation_id:str,
    wage_element_id:str
) -> Dict:
    """
    Get wage calculation element details.
    """
    wage_workflow = factory.get_wage_workflow()
    element_detail = await wage_workflow.get_wage_calculation_element_details(wage_calculation_id,wage_element_id)
    return element_detail

async def get_wage_element_details(
    factory: BuilderFactory,
    calculation_id: str,
    element_id: str
) -> Dict:
    """Get wage calculation element details."""
    wage_workflow = factory.get_wage_workflow()
    return await wage_workflow.get_wage_calculation_element_details(calculation_id, element_id)

async def finalize_employee_wages(
    factory: BuilderFactory,
    wage_period_end_date: str,
    start_date: str
) -> Dict:
    """
    Finalize the wages for the employee agreement in the setup.
    
    :param factory: The BuilderFactory instance used to create the setup
    :param wage_period_end_date: The end date of the wage period to finalize
    :param start_date: The start date of the wage period to finalize
    :return: The finalization result
    """
    wage_workflow = factory.get_wage_workflow()
    finalization_result = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
    )
    assert finalization_result["success"], "Wage finalization failed"
    return finalization_result

async def wait_for_calculation_and_validate(
    wage_workflow: WageProcessWorkflow,
    wage_period_end_date: str,
    triggered_at,
    timeout_seconds: int = DEFAULT_WAIT_TIMEOUT,
) -> tuple[List[Dict], Dict]:
    """
    Wait for new wage calculation and validate results.
    
    Returns:
        Tuple of (new_results, validation)
    """
    new_results = await wage_workflow.wait_for_new_calculation(
        wage_period_end_date=wage_period_end_date,
        triggered_at=triggered_at,
        timeout_seconds=timeout_seconds,
        poll_interval_seconds=2,
    )

    validation = await wage_workflow.validate_wage_results(
        wage_period_end_date=wage_period_end_date
    )

    return new_results, validation

async def finalize_wages(
    wage_workflow: WageProcessWorkflow,
    wage_period_end_date: str,
    start_date: str,
    finalization_type: Optional[str] = None,
    cancel: bool = False
) -> Dict:
    """Finalize wages and return result."""
    finalization_result = await wage_workflow.finalize_employee_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
        finalization_type=finalization_type,
        cancel=cancel,
    )
    return finalization_result

async def finalize_md_wages(
    wage_workflow: WageProcessWorkflow,
    wage_period_end_date: str,
    start_date: str,
    finalization_type: Optional[str] = None
) -> Dict:
    """
    Finalize the wages for a MD contract
    """
    finalization_result = await wage_workflow.finalize_managing_director_wages(
        wage_period_end_date=wage_period_end_date,
        start_date=start_date,
        finalization_type=finalization_type
    )
    return finalization_result

async def complete_wage_calculation(
    factory:BuilderFactory,
    setup:Dict,
    end_date:str,
    start_date:str,
    cancel:bool = False,
    finalization_type:str = 'CURRENT_WAGE_PERIOD_AND_CORRECTIONS'
) -> Dict:
    """Finalize wage calculation using the factory's wage workflow.
    :param factory: The BuilderFactory instance used to create the setup
    :param setup: The setup dictionary containing wage validation results
    :param end_date: The end date of the wage period to finalize
    :param start_date: The start date of the wage period to finalize
    :param cancel: Whether to cancel the wage finalization
    :param finalization_type: The type of finalization to perform
    :return: The finalization result
    """
    wage_workflow = factory.get_wage_workflow()
    if setup["agreement"]["agreement_type"] == "managing_director":
        finalization_result = await finalize_md_wages(
            wage_workflow,
            wage_period_end_date=end_date,
            start_date=start_date,
            finalization_type=finalization_type
        )
    else:
        finalization_result = await finalize_wages(
            wage_workflow,
            wage_period_end_date=end_date,
            start_date=start_date,
            cancel=cancel,
            finalization_type=finalization_type
        )
    await asyncio.sleep(5)
    return finalization_result

async def wait_for_wage_calculation(factory:BuilderFactory, setup:Dict, wage_period_end_date:str) -> tuple[List[Dict], Dict]:
    """Wait for wage finalization using the factory's wage workflow."""
    triggered_at = get_triggered_at(setup)
    wage_workflow = factory.get_wage_workflow()
    return await wait_for_calculation_and_validate(
        wage_workflow, wage_period_end_date, triggered_at
    )

async def finalize_wage_calculation_group(
    factory: BuilderFactory,
    company_ess_reference: str,
    wage_period_end_date: str,
    start_date: str,
    excluded_ess_contract:str|None
) -> Dict:
    """Finalize wage calculation for a company using the factory's wage workflow."""
    wage_workflow = factory.get_wage_workflow(company_ess_reference=company_ess_reference)
    if excluded_ess_contract:
        finalization_result = await wage_workflow.finalize_group_wages(
            wage_period_end_date=wage_period_end_date,
            start_date=start_date,
            excluded_ess_agreements=[excluded_ess_contract]
        )
    else:
        finalization_result = await wage_workflow.finalize_group_wages(
            wage_period_end_date=wage_period_end_date,
            start_date=start_date,
        )
    return finalization_result

async def validate_wage_results(
    factory:BuilderFactory,
    agreement_ess_reference:str | None,
    company_ess_reference:str | None,
    wage_validation_end_date:str
) -> Dict:
    """
    This will validate wage results using the factory's validation method.
    
    :param factory: The BuilderFactory instance
    :type factory: BuilderFactory
    :param agreement_ess_reference: The agreement ESS reference
    :type agreement_ess_reference: str
    :param company_ess_reference: The company ESS reference
    :type company_ess_reference: str
    :param wage_validation_end_date: The wage validation end date
    :type wage_validation_end_date: str
    :return: The validation result
    :rtype: Dict
    """
    initial_validation = await factory.validate_wage_results(
        agreement_ess_reference=agreement_ess_reference,
        company_ess_reference=company_ess_reference,
        wage_validation_end_date=wage_validation_end_date
    )
    return initial_validation

async def trigger_individual_account(client, calendar_year:str|None = None) -> Dict:
    """Trigger individual account for a calendar year."""
    if calendar_year is None:
        calendar_year = get_now().year
    response = await WageDocumentComponentService.individual_account.post(client, calendar_year=calendar_year)
    assert response.status == 200, f"Failed to trigger individual account for calendar year {calendar_year}: {response.body}"
    await asyncio.sleep(5)
    return response
