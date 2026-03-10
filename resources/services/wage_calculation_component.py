class service:
    BASE_PATH = '/wage-calculation-component'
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

        class wage_calculations:
            @staticmethod
            async def get(client, max_amount_of_results=None, agreement_id=None, data=None) -> dict:
                """
                GET /test-support/wage-calculations
                Query params: maxAmountOfResults (optional), agreementId (optional)
                """
                url = service.BASE_PATH + '/test-support/wage-calculations'
                query_params = {
                    'maxAmountOfResults': max_amount_of_results,
                    'agreementId': agreement_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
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

    class manual_wagecalculation_trigger:
        @staticmethod
        async def post(client, data=None) -> dict:
            """
            POST /manual-wagecalculation-trigger
            """
            url = service.BASE_PATH + '/manual-wagecalculation-trigger'
            query_params = None
            return await client.request(
                'POST', url, json=data, params=query_params,
            )
            # Example request body:
            # {
            #     "employmentId": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
            #     "date": "2022-01-01"
            # }

        class by_first_calculation_date:
            @staticmethod
            async def post(client, first_calculation_date, data=None) -> dict:
                """
                POST /manual-wagecalculation-trigger/{firstCalculationDate}
                Path params: firstCalculationDate (required)
                """
                path_params = {
                    'firstCalculationDate': first_calculation_date,
                }
                url = (service.BASE_PATH + '/manual-wagecalculation-trigger/{firstCalculationDate}').format(**path_params)
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # [
                #     {
                #         "companyEssReference": "string",
                #         "essAgreements": [
                #             "string"
                #         ]
                #     }
                # ]

        class agreements:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /manual-wagecalculation-trigger/agreements
                """
                url = service.BASE_PATH + '/manual-wagecalculation-trigger/agreements'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )
