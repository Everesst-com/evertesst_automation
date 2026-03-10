class service:
    BASE_PATH = '/net-deductions-component'
    class test_support:
        class net_deductions_calculation_for_person:
            class net_deductions_calculations:
                @staticmethod
                async def get(client, agreement_id, data=None) -> dict:
                    """
                    GET /test-support/net-deductions-calculation-for-person/net-deductions-calculations
                    Query params: agreementId (required)
                    """
                    url = service.BASE_PATH + '/test-support/net-deductions-calculation-for-person/net-deductions-calculations'
                    query_params = {
                        'agreementId': agreement_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if agreement_id is None:
                        raise ValueError('Query parameter "agreementId" is required')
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

        class configuration:
            class work_time_elements_applicable_for_activation_allowance:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/configuration/work-time-elements-applicable-for-activation-allowance
                    """
                    url = service.BASE_PATH + '/test-support/configuration/work-time-elements-applicable-for-activation-allowance'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )
