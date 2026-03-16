class service:
    BASE_PATH = '/wage-determination-testsupport-component'
    class test_support:
        class events:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /test-support/events
                """
                url = service.BASE_PATH + '/test-support/events'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # "string"

            class wagecalculatedevents:
                @staticmethod
                async def get(client, page=None, size=None, data=None) -> dict:
                    """
                    GET /test-support/events/wagecalculatedevents
                    Query params: page (optional), size (optional)
                    """
                    url = service.BASE_PATH + '/test-support/events/wagecalculatedevents'
                    query_params = {
                        'page': page,
                        'size': size,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class by_wage_calculation_id:
                    @staticmethod
                    async def get(client, wage_calculation_id, data=None) -> dict:
                        """
                        GET /test-support/events/wagecalculatedevents/{wageCalculationId}
                        Path params: wageCalculationId (required)
                        """
                        path_params = {
                            'wageCalculationId': wage_calculation_id,
                        }
                        url = (service.BASE_PATH + '/test-support/events/wagecalculatedevents/{wageCalculationId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class publicevents:
                @staticmethod
                async def get(client, max_amount_of_results=None, data=None) -> dict:
                    """
                    GET /test-support/events/publicevents
                    Query params: maxAmountOfResults (optional)
                    """
                    url = service.BASE_PATH + '/test-support/events/publicevents'
                    query_params = {
                        'maxAmountOfResults': max_amount_of_results,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class integrationevents:
                @staticmethod
                async def get(client, max_amount_of_results=None, data=None) -> dict:
                    """
                    GET /test-support/events/integrationevents
                    Query params: maxAmountOfResults (optional)
                    """
                    url = service.BASE_PATH + '/test-support/events/integrationevents'
                    query_params = {
                        'maxAmountOfResults': max_amount_of_results,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class domainevents:
                @staticmethod
                async def get(client, event_type=None, component=None, max_amount_of_results=None, data=None) -> dict:
                    """
                    GET /test-support/events/domainevents
                    Query params: eventType (optional), component (optional), maxAmountOfResults (optional)
                    """
                    url = service.BASE_PATH + '/test-support/events/domainevents'
                    query_params = {
                        'eventType': event_type,
                        'component': component,
                        'maxAmountOfResults': max_amount_of_results,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                @staticmethod
                async def delete(client, data=None) -> dict:
                    """
                    DELETE /test-support/events/domainevents
                    """
                    url = service.BASE_PATH + '/test-support/events/domainevents'
                    query_params = None
                    return await client.request(
                        'DELETE', url, json=data, params=query_params,
                    )

        class integration_event_json_schemas:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/integration-event-json-schemas
                """
                url = service.BASE_PATH + '/test-support/integration-event-json-schemas'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_integration_event_name:
                @staticmethod
                async def get(client, integration_event_name, data=None) -> dict:
                    """
                    GET /test-support/integration-event-json-schemas/{integrationEventName}
                    Path params: integrationEventName (required)
                    """
                    path_params = {
                        'integrationEventName': integration_event_name,
                    }
                    url = (service.BASE_PATH + '/test-support/integration-event-json-schemas/{integrationEventName}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )
