from resources.services.financial_allocation_service import service as fas_service

async def get_financial_allocation_event(client, topic_name:str|None=None, filer:str|None=None) -> list[dict]:
    """
    Get financial allocation events from the financial allocation service.
    :param client: The client to use for making the request.
    :param topic_name: The topic name to filter the events by.
    :param filer: The filer to filter the events by.
    :return: A list of financial allocation events.
    """
    response = await fas_service.test_support.public_events.get(client=client, topic_name=topic_name, payload_filter=filer)
    if response.ok():
        raise Exception(f"Failed to get financial allocation events: {response.status} - {response.text}")
    return response.body
