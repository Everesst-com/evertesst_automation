import logging
from typing import Dict
from resources.services.business_configuration_service_r02 import service as Service
from resources.utils.json_helpers import find_object_by_key_value
from libraries.execution_exception import ExecutionException

logger = logging.getLogger(__name__)

class WageElement:

    def __init__(
        self,
    ):
        self.service = Service()

    async def load_all_elements(self,client) -> Dict:
        """
        will load all elements in config
        """
        response = await self.service.v1.code_description_table.get(client, None)
        if response.status != 200:
            raise ExecutionException("Failed to collect wage_elements")
        logger.info(f'List of elements: {response.body["codeDescriptionTableElements"]}')
        return response.body["codeDescriptionTableElements"]

WageElement = WageElement()
async def get_code_for_definition(client, definition:str) -> str:
    """
    Helper to find the code for a given wage element
    """
    wage_elements= await WageElement.load_all_elements(client)
    wage_element = find_object_by_key_value(wage_elements, "definition", definition)
    logger.info(f'Found element: {wage_element}')
    if wage_element == {}:
        raise ExecutionException(f"No wage element found for {definition}")
    return wage_element.get("code")

async def get_definition_for_code(client, code:str) -> str:
    """
    Helper to find the code for a given wage element
    """
    wage_elements= await WageElement.load_all_elements(client)
    wage_element = find_object_by_key_value(wage_elements, "code", code)
    logger.info(f'Found element: {wage_element}')
    if wage_element == {}:
        raise ExecutionException(f"No wage element found for {code}")
    return wage_element.get("definition")
