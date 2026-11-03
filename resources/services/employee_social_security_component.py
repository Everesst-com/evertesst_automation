class service:
    BASE_PATH = '/employee-social-security-component'
    class v1:
        class superseded:
            @staticmethod
            async def post(client, start_character, data=None) -> dict:
                """
                POST /v1/superseded
                Query params: startCharacter (required)
                """
                url = service.BASE_PATH + '/v1/superseded'
                query_params = {
                    'startCharacter': start_character,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if start_character is None:
                    raise ValueError('Query parameter "startCharacter" is required')
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )

    class test_support:
        class event:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /test-support/event
                """
                url = service.BASE_PATH + '/test-support/event'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # "string"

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

        class calculations_for_person:
            @staticmethod
            async def get(client, person_id, max_amount_of_results=None, data=None) -> dict:
                """
                GET /test-support/calculations-for-person
                Query params: maxAmountOfResults (optional), personId (required)
                """
                url = service.BASE_PATH + '/test-support/calculations-for-person'
                query_params = {
                    'maxAmountOfResults': max_amount_of_results,
                    'personId': person_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if person_id is None:
                    raise ValueError('Query parameter "personId" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class business_configuration:
            class social_special_contribution_configuration:
                @staticmethod
                async def get(client, social_security_civil_state, date=None, data=None) -> dict:
                    """
                    GET /test-support/business-configuration/social-special-contribution-configuration
                    Query params: socialSecurityCivilState (required), date (optional)
                    """
                    url = service.BASE_PATH + '/test-support/business-configuration/social-special-contribution-configuration'
                    query_params = {
                        'socialSecurityCivilState': social_security_civil_state,
                        'date': date,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if social_security_civil_state is None:
                        raise ValueError('Query parameter "socialSecurityCivilState" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class social_contribution_configurations:
                @staticmethod
                async def get(client, max_amount_of_results=None, data=None) -> dict:
                    """
                    GET /test-support/business-configuration/social-contribution-configurations
                    Query params: maxAmountOfResults (optional)
                    """
                    url = service.BASE_PATH + '/test-support/business-configuration/social-contribution-configurations'
                    query_params = {
                        'maxAmountOfResults': max_amount_of_results,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class double_vacation_pay_special_contribution_configuration:
                @staticmethod
                async def get(client, date=None, data=None) -> dict:
                    """
                    GET /test-support/business-configuration/double-vacation-pay-special-contribution-configuration
                    Query params: date (optional)
                    """
                    url = service.BASE_PATH + '/test-support/business-configuration/double-vacation-pay-special-contribution-configuration'
                    query_params = {
                        'date': date,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )
