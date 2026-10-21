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

async def get_FinProf_declaratons(client) -> dict:
    """
    This will return all FinProf declarations
    """
    responce = fiscal_service.v1.finprof_declarations.get_all(
        client=client,
        pageable=0
    )
    if responce.status != 200:
        raise ExecutionException
    return responce.body
