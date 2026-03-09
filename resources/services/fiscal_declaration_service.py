class service:
    BASE_PATH = '/fiscal-declaration-service'
    class test_support:
        class events:
            @staticmethod
            async def post_add_a_new_event(client, data=None) -> dict:
                """
                POST /test-support/events
                Summary: Add a new event
                """
                url = service.BASE_PATH + '/test-support/events'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # "string"

            class public:
                @staticmethod
                async def get_get_all_public_events(client, data=None) -> dict:
                    """
                    GET /test-support/events/public
                    Summary: Get all public events
                    """
                    url = service.BASE_PATH + '/test-support/events/public'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class integration:
                @staticmethod
                async def get_get_all_integration_events(client, data=None) -> dict:
                    """
                    GET /test-support/events/integration
                    Summary: Get all integration events
                    """
                    url = service.BASE_PATH + '/test-support/events/integration'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class domainevents:
                @staticmethod
                async def get(client, event_type=None, max_amount_of_results=None, data=None) -> dict:
                    """
                    GET /test-support/events/domainevents
                    Query params: eventType (optional), maxAmountOfResults (optional)
                    """
                    url = service.BASE_PATH + '/test-support/events/domainevents'
                    query_params = {
                        'eventType': event_type,
                        'maxAmountOfResults': max_amount_of_results,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class wage_calculations:
            class by_id:
                @staticmethod
                async def get_get_wage_calculation_by_id(client, id, data=None) -> dict:
                    """
                    GET /test-support/wage-calculations/{id}
                    Summary: Get wage calculation by id
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/test-support/wage-calculations/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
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

        class gov_debt_codes:
            @staticmethod
            async def get_get_government_debt_codes(client, data=None) -> dict:
                """
                GET /test-support/gov-debt-codes
                Summary: Get government debt codes
                """
                url = service.BASE_PATH + '/test-support/gov-debt-codes'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class fiscal_configurations:
            @staticmethod
            async def get_get_fiscal_configuration(client, data=None) -> dict:
                """
                GET /test-support/fiscal-configurations
                Summary: Get fiscal configuration
                """
                url = service.BASE_PATH + '/test-support/fiscal-configurations'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class belcotax_declarations:
            class by_id:
                @staticmethod
                async def get_get__belcotax_declaration_by_id(client, id, data=None) -> dict:
                    """
                    GET /test-support/belcotax-declarations/{id}
                    Summary: Get Belcotax declaration by id
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/test-support/belcotax-declarations/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )
