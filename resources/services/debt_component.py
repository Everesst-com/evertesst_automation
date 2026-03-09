class service:
    BASE_PATH = '/debt-component'
    class test_support:
        class scales_configuration:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/scales-configuration
                """
                url = service.BASE_PATH + '/test-support/scales-configuration'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class repayments:
            @staticmethod
            async def get(client, debt_id, data=None) -> dict:
                """
                GET /test-support/repayments
                Query params: debtId (required)
                """
                url = service.BASE_PATH + '/test-support/repayments'
                query_params = {
                    'debtId': debt_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if debt_id is None:
                    raise ValueError('Query parameter "debtId" is required')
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

        class debt_withholding_calculation_for_person:
            @staticmethod
            async def get(client, person_id=None, data=None) -> dict:
                """
                GET /test-support/debt-withholding-calculation-for-person
                Query params: personId (optional)
                """
                url = service.BASE_PATH + '/test-support/debt-withholding-calculation-for-person'
                query_params = {
                    'personId': person_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class debt_withholding_calculations:
                @staticmethod
                async def get(client, agreement_id=None, data=None) -> dict:
                    """
                    GET /test-support/debt-withholding-calculation-for-person/debt-withholding-calculations
                    Query params: agreementId (optional)
                    """
                    url = service.BASE_PATH + '/test-support/debt-withholding-calculation-for-person/debt-withholding-calculations'
                    query_params = {
                        'agreementId': agreement_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )
