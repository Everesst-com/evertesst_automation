class service:
    BASE_PATH = '/todo-service'
    class test_support:
        class integration_events:
            class publish_integration_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/integration-events/publish-integration-event
                    """
                    url = service.BASE_PATH + '/test-support/integration-events/publish-integration-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class todo_definitions:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/todo-definitions
                """
                url = service.BASE_PATH + '/test-support/todo-definitions'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class public_events:
            @staticmethod
            async def get(client, max_amount_of_results=None, data=None) -> dict:
                """
                GET /test-support/public-events
                Query params: maxAmountOfResults (optional)
                """
                url = service.BASE_PATH + '/test-support/public-events'
                query_params = {
                    'maxAmountOfResults': max_amount_of_results,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class changelog:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/public-events/changelog
                    """
                    url = service.BASE_PATH + '/test-support/public-events/changelog'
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

    class v1:
        class wage_todos:
            @staticmethod
            async def get(client, company_id=None, person_ids=None, data=None) -> dict:
                """
                GET /v1/wage-todos
                Query params: companyId (optional), personIds (optional)
                """
                url = service.BASE_PATH + '/v1/wage-todos'
                query_params = {
                    'companyId': company_id,
                    'personIds': person_ids,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_todo_id:
                @staticmethod
                async def get(client, todo_id, data=None) -> dict:
                    """
                    GET /v1/wage-todos/{todoId}
                    Path params: todoId (required)
                    """
                    path_params = {
                        'todoId': todo_id,
                    }
                    url = (service.BASE_PATH + '/v1/wage-todos/{todoId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class fiscal_todos:
            @staticmethod
            async def get(client, company_id=None, data=None) -> dict:
                """
                GET /v1/fiscal-todos
                Query params: companyId (optional)
                """
                url = service.BASE_PATH + '/v1/fiscal-todos'
                query_params = {
                    'companyId': company_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_todo_id:
                @staticmethod
                async def get(client, todo_id, data=None) -> dict:
                    """
                    GET /v1/fiscal-todos/{todoId}
                    Path params: todoId (required)
                    """
                    path_params = {
                        'todoId': todo_id,
                    }
                    url = (service.BASE_PATH + '/v1/fiscal-todos/{todoId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class companies:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /v1/companies
                """
                url = service.BASE_PATH + '/v1/companies'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_company_id:
                class persons:
                    @staticmethod
                    async def get(client, company_id, data=None) -> dict:
                        """
                        GET /v1/companies/{companyId}/persons
                        Path params: companyId (required)
                        """
                        path_params = {
                            'companyId': company_id,
                        }
                        url = (service.BASE_PATH + '/v1/companies/{companyId}/persons').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )
