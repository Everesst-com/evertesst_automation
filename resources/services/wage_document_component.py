class service:
    BASE_PATH = '/wage-document-component'
    class individual_account:
        @staticmethod
        async def post(client, calendar_year, data=None) -> dict:
            """
            POST /individual-account
            Query params: calendarYear (required)
            """
            url = service.BASE_PATH + '/individual-account'
            query_params = {
                'calendarYear': calendar_year,
            }
            # Remove optional query params with None
            query_params = {k: v for k, v in query_params.items() if v is not None} or None
            if calendar_year is None:
                raise ValueError('Query parameter "calendarYear" is required')
            return await client.request(
                'POST', url, json=data, params=query_params,
            )

    class test_support:
        class vacation_certificate_previous_service_year:
            @staticmethod
            async def get(client, ess_agreement, data=None) -> dict:
                """
                GET /test-support/vacation-certificate-previous-service-year
                Query params: essAgreement (required)
                """
                url = service.BASE_PATH + '/test-support/vacation-certificate-previous-service-year'
                query_params = {
                    'essAgreement': ess_agreement,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if ess_agreement is None:
                    raise ValueError('Query parameter "essAgreement" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class vacation_certificate_current_service_year:
            @staticmethod
            async def get(client, ess_agreement, data=None) -> dict:
                """
                GET /test-support/vacation-certificate-current-service-year
                Query params: essAgreement (required)
                """
                url = service.BASE_PATH + '/test-support/vacation-certificate-current-service-year'
                query_params = {
                    'essAgreement': ess_agreement,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if ess_agreement is None:
                    raise ValueError('Query parameter "essAgreement" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class remuneration_slip:
            @staticmethod
            async def get(client, ess_agreement, start_date=None, end_date=None, data=None) -> dict:
                """
                GET /test-support/remuneration-slip
                Query params: essAgreement (required), startDate (optional), endDate (optional)
                """
                url = service.BASE_PATH + '/test-support/remuneration-slip'
                query_params = {
                    'essAgreement': ess_agreement,
                    'startDate': start_date,
                    'endDate': end_date,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if ess_agreement is None:
                    raise ValueError('Query parameter "essAgreement" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class public_events:
            @staticmethod
            async def get(client, max_amount_of_results=None, topic_name=None, payload_contains=None, data=None) -> dict:
                """
                GET /test-support/public-events
                Query params: maxAmountOfResults (optional), topicName (optional), payloadContains (optional)
                """
                url = service.BASE_PATH + '/test-support/public-events'
                query_params = {
                    'maxAmountOfResults': max_amount_of_results,
                    'topicName': topic_name,
                    'payloadContains': payload_contains,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class payslip:
            @staticmethod
            async def get(client, ess_agreement, start_date=None, end_date=None, data=None) -> dict:
                """
                GET /test-support/payslip
                Query params: essAgreement (required), startDate (optional), endDate (optional)
                """
                url = service.BASE_PATH + '/test-support/payslip'
                query_params = {
                    'essAgreement': ess_agreement,
                    'startDate': start_date,
                    'endDate': end_date,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if ess_agreement is None:
                    raise ValueError('Query parameter "essAgreement" is required')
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
