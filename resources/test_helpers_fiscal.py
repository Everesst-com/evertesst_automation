from datetime import date
from typing import Literal, Optional
from resources.services.fiscal_declaration_service import service as fiscal_service
from libraries.execution_exception import ExecutionException

fiscal_service = fiscal_service()

async def get_FinProf_bundles(client) -> dict:
    """
    This will return all FinProf bundles
    """
    responce = fiscal_service.v1.finprof_bundles.get_find_all__finprof_bundles(
        client=client,
        pageable=0
    )
    if responce.status != 200:
        raise ExecutionException
    return responce.body

async def get_FinProf_declaratons(
        client,
        company_ess_ref: Optional[str]=None,
        year: Optional[str]=None,
        month: Optional[str]=None,
        nature:Optional[str]=None,
        status: Optional[Literal['CREATED','PROCESSED_ZERO_VALUE','BUNDLED','UPLOADED','ACCEPTED','REJECTED']]=None
    ) -> dict:
    """
    This will return all FinProf declarations
    """
    responce = await fiscal_service.v1.finprof_declarations.get_all_finprof_declarations(
        client=client,
        company_ess_reference=company_ess_ref,
        year=year,
        month=month.upper() if month is not None else None,
        statuses=status,
        nature=nature,
        pageable=0
    )
    if responce.status != 200:
        raise ExecutionException
    return responce.body

async def close_finprof(client, year:int, month:str):
    """
    Helper for closing FinProf period
    """
    closer_data={
        "year":year,
        "month":month.upper()
    }
    responce = await fiscal_service.v1.fiscal_periods.closure.close_fiscal_period(client,data=closer_data)
    if responce.status != 200:
        raise ExecutionException
    return responce.body


async def close_all_finprof_periods(client, start_date:str, end_date:str):
    current = date.fromisoformat(start_date).replace(day=1)
    last_month = date.fromisoformat(end_date).replace(day=1)

    while current <= last_month:
        await close_finprof(client, current.year, current.strftime("%B"))
        if current.month == 12:
            current = current.replace(year=current.year + 1, month=1)
        else:
            current = current.replace(month=current.month + 1)