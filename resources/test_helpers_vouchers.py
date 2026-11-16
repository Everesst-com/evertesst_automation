import logging
from resources.services.vouchers_component import service as VoucherService
from libraries.execution_exception import ExecutionException

logger = logging.getLogger(__name__)

service = VoucherService()

async def send_all_meal_vouchers(client):
    """
    Helper to send all meal vouchers
    """
    #First we need to get all the meal vouchers
    response = await service.v1.vouchers.meal.bundles.post(client)
    if response.status != 200:
        raise ExecutionException(f"Can not send all meal vouchers. Status: {response.status}, Body: {response.body}")
    #Send per provider
    response = await service.v1.vouchers.meal.bundles.send.by_provider.post(client, 'EDENRED',{})
    if response.status != 200:
        raise ExecutionException(f"Can not send meal voucher for provider EDENRED. Status: {response.status}, Body: {response.body}")
    response = await service.v1.vouchers.meal.bundles.send.by_provider.post(client, 'MONIZZE',{})
    if response.status != 200:
        raise ExecutionException(f"Can not send meal voucher for provider MONIZZE. Status: {response.status}, Body: {response.body}")
    response = await service.v1.vouchers.meal.bundles.send.by_provider.post(client, 'SODEXO',{})
    if response.status != 200:
        raise ExecutionException(f"Can not send meal voucher for provider SODEXO. Status: {response.status}, Body: {response.body}")

async def bundle_meal_vouchers(client):
    """
    Helper to bundle all meal vouchers
    """
    response = await service.v1.vouchers.meal.bundles.post(client)
    if response.status != 200:
        raise ExecutionException(f"Can not bundle all meal vouchers. Status: {response.status}, Body: {response.body}")
