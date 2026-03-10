class service:
    BASE_PATH = '/financial-allocation-service'
    class test_support:
        class integration_events:
            class publish:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/integration-events/publish
                    """
                    url = service.BASE_PATH + '/test-support/integration-events/publish'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class publish_list:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/integration-events/publish-list
                    """
                    url = service.BASE_PATH + '/test-support/integration-events/publish-list'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "events": [
                    #         null
                    #     ]
                    # }

            class publish_async:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/integration-events/publish-async
                    """
                    url = service.BASE_PATH + '/test-support/integration-events/publish-async'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            @staticmethod
            async def get(client, max_amount_of_results=None, data=None) -> dict:
                """
                GET /test-support/integration-events
                Query params: maxAmountOfResults (optional)
                """
                url = service.BASE_PATH + '/test-support/integration-events'
                query_params = {
                    'maxAmountOfResults': max_amount_of_results,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class event_recorder:
            class stop_recording:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/event-recorder/stop-recording
                    """
                    url = service.BASE_PATH + '/test-support/event-recorder/stop-recording'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class start_recording:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/event-recorder/start-recording
                    """
                    url = service.BASE_PATH + '/test-support/event-recorder/start-recording'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class public_events:
            @staticmethod
            async def get(client, max_amount_of_results=None, topic_name=None, payload_filter=None, data=None) -> dict:
                """
                GET /test-support/public-events
                Query params: maxAmountOfResults (optional), topicName (optional), payloadFilter (optional)
                """
                url = service.BASE_PATH + '/test-support/public-events'
                query_params = {
                    'maxAmountOfResults': max_amount_of_results,
                    'topicName': topic_name,
                    'payloadFilter': payload_filter,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

    class migration:
        class companies:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /migration/companies
                """
                url = service.BASE_PATH + '/migration/companies'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )
