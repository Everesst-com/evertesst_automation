class service:
    BASE_PATH = '/wage-advance-component'
    class test_support:
        class wage_advance_calculation_for_person:
            class calculate:
                @staticmethod
                async def post_calculate_wage_advance_for_person(client, data=None) -> dict:
                    """
                    POST /test-support/wage-advance-calculation-for-person/calculate
                    Summary: Calculate wage advance for person
                    """
                    url = service.BASE_PATH + '/test-support/wage-advance-calculation-for-person/calculate'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "netDeductionsCalculationForPersonId": "string",
                    #     "wageCalculationForPersonId": "string",
                    #     "personId": "string",
                    #     "wagePeriod": {
                    #         "startDate": "string",
                    #         "endDate": "string"
                    #     },
                    #     "netDeductionsCalculations": [
                    #         {
                    #             "wageCalculationId": "string",
                    #             "agreementId": "string",
                    #             "calculatedPaidExpensesByDefinition": {},
                    #             "calculatedReimbursements": [
                    #                 {
                    #                     "code": "string",
                    #                     "definition": "string",
                    #                     "amount": 0.0
                    #                 }
                    #             ],
                    #             "calculatedTaxWithholdingsAtSource": [
                    #                 {
                    #                     "code": "string",
                    #                     "amount": 0.0
                    #                 }
                    #             ],
                    #             "calculatedActivationAllowance": {
                    #                 "code": "string",
                    #                 "type": "string",
                    #                 "amount": {
                    #                     "value": 0.0,
                    #                     "redistributionsPerDay": {},
                    #                     "justification": {
                    #                         "identifier": "string",
                    #                         "value": "string",
                    #                         "formula": "string",
                    #                         "subJustifications": [
                    #                             null
                    #                         ]
                    #                     }
                    #                 },
                    #                 "baseAmount": null
                    #             },
                    #             "validationErrors": [
                    #                 {
                    #                     "creationTime": "string",
                    #                     "startDate": "string",
                    #                     "endDate": "string"
                    #                 }
                    #             ]
                    #         }
                    #     ],
                    #     "cancellingNetDeductionsCalculations": [
                    #         null
                    #     ]
                    # }

            @staticmethod
            async def get(client, person_id=None, data=None) -> dict:
                """
                GET /test-support/wage-advance-calculation-for-person
                Query params: personId (optional)
                """
                url = service.BASE_PATH + '/test-support/wage-advance-calculation-for-person'
                query_params = {
                    'personId': person_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class wage_advance_calculations:
                @staticmethod
                async def get(client, agreement_id=None, data=None) -> dict:
                    """
                    GET /test-support/wage-advance-calculation-for-person/wage-advance-calculations
                    Query params: agreementId (optional)
                    """
                    url = service.BASE_PATH + '/test-support/wage-advance-calculation-for-person/wage-advance-calculations'
                    query_params = {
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
