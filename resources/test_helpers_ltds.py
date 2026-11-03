import logging
from typing import Optional, Dict
from resources.services.wage_government_reporting_service import service as wgrs_service
from libraries.execution_exception import ExecutionException


logger = logging.getLogger(__name__)
wgrs_service  = wgrs_service()

async def get_all_wage_declarations(client,
    agreement_ess_ref:Optional[str]=None,
    company_ess_ref:Optional[str]=None,
    ssin:Optional[str]=None)-> Dict:
    """
    Helper to collect all wage declarations
    """
    responce = await wgrs_service.wage_declarations.get(
        client=client,
        page=0,
        page_size=25,
        agreement_ess_reference=agreement_ess_ref,
        company_ess_reference=company_ess_ref,
        ssin=ssin
        )
    if responce.status != 200:
        raise ExecutionException(f"Can not get all declarations. Status: {responce.status}, Body: {responce.body}")
    return responce.body

async def get_wage_declaration_detail(client, wage_calulation_id:str) -> Dict:
    """
    Helper to recieve the details of the wage_declaration
    """
    responce = await wgrs_service.wage_declarations.by_wage_declaration_id.sent_content.get(client, wage_calulation_id, index=0)
    if responce.status != 200:
        raise ExecutionException(f"Can not get all declarations. Status: {responce.status}, Body: {responce.body}")
    return responce.body