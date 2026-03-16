class service:
    BASE_PATH = '/employer-social-security-public-event-publishing-component'
    class test_support:
        class events:
            class publicevents:
                @staticmethod
                async def get(client, event_type, max_amount_of_results=None, data=None) -> dict:
                    """
                    GET /test-support/events/publicevents
                    Query params: eventType (required), maxAmountOfResults (optional)
                    """
                    url = service.BASE_PATH + '/test-support/events/publicevents'
                    query_params = {
                        'eventType': event_type,
                        'maxAmountOfResults': max_amount_of_results,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if event_type is None:
                        raise ValueError('Query parameter "eventType" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )
