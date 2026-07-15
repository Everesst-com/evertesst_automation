class service:
    BASE_PATH = '/settlement-service'
    class v1:
        class net_amounts_to_recover:
            class by_person_id:
                @staticmethod
                async def get(client, person_id, data=None) -> dict:
                    """
                    GET /v1/net-amounts-to-recover/{personId}
                    Path params: personId (required)
                    """
                    path_params = {
                        'personId': person_id,
                    }
                    url = (service.BASE_PATH + '/v1/net-amounts-to-recover/{personId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                @staticmethod
                async def put(client, person_id, data=None) -> dict:
                    """
                    PUT /v1/net-amounts-to-recover/{personId}
                    Path params: personId (required)
                    """
                    path_params = {
                        'personId': person_id,
                    }
                    url = (service.BASE_PATH + '/v1/net-amounts-to-recover/{personId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "value": 100.0
                    # }

        class debt_amounts_to_recover:
            class by_debt_id:
                @staticmethod
                async def get(client, debt_id, data=None) -> dict:
                    """
                    GET /v1/debt-amounts-to-recover/{debtId}
                    Path params: debtId (required)
                    """
                    path_params = {
                        'debtId': debt_id,
                    }
                    url = (service.BASE_PATH + '/v1/debt-amounts-to-recover/{debtId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                @staticmethod
                async def put(client, debt_id, data=None) -> dict:
                    """
                    PUT /v1/debt-amounts-to-recover/{debtId}
                    Path params: debtId (required)
                    """
                    path_params = {
                        'debtId': debt_id,
                    }
                    url = (service.BASE_PATH + '/v1/debt-amounts-to-recover/{debtId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "value": 100.0
                    # }

        class collective_debt_settlement_amounts_to_recover:
            class by_collective_debt_settlement_id:
                @staticmethod
                async def get(client, collective_debt_settlement_id, data=None) -> dict:
                    """
                    GET /v1/collective-debt-settlement-amounts-to-recover/{collectiveDebtSettlementId}
                    Path params: collectiveDebtSettlementId (required)
                    """
                    path_params = {
                        'collectiveDebtSettlementId': collective_debt_settlement_id,
                    }
                    url = (service.BASE_PATH + '/v1/collective-debt-settlement-amounts-to-recover/{collectiveDebtSettlementId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                @staticmethod
                async def put(client, collective_debt_settlement_id, data=None) -> dict:
                    """
                    PUT /v1/collective-debt-settlement-amounts-to-recover/{collectiveDebtSettlementId}
                    Path params: collectiveDebtSettlementId (required)
                    """
                    path_params = {
                        'collectiveDebtSettlementId': collective_debt_settlement_id,
                    }
                    url = (service.BASE_PATH + '/v1/collective-debt-settlement-amounts-to-recover/{collectiveDebtSettlementId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "value": 100.0
                    # }

        class wage_advances_settlements:
            class all_wage_calculations:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/wage-advances-settlements/all-wage-calculations
                    """
                    url = service.BASE_PATH + '/v1/wage-advances-settlements/all-wage-calculations'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "wageCalculationIds": [
                    #         "string"
                    #     ],
                    #     "paymentExecutionDate": "string"
                    # }

            class all_possible_wage_calculations:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/wage-advances-settlements/all-possible-wage-calculations
                    """
                    url = service.BASE_PATH + '/v1/wage-advances-settlements/all-possible-wage-calculations'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "wageCalculationIds": [
                    #         "string"
                    #     ],
                    #     "paymentExecutionDate": "string"
                    # }

        class wages_ui:
            class net_amounts_to_recover:
                class by_person_id:
                    @staticmethod
                    async def get(client, person_id, data=None) -> dict:
                        """
                        GET /v1/wages-ui/net-amounts-to-recover/{personId}
                        Path params: personId (required)
                        """
                        path_params = {
                            'personId': person_id,
                        }
                        url = (service.BASE_PATH + '/v1/wages-ui/net-amounts-to-recover/{personId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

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

        class wage_advances_settlement:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/wage-advances-settlement
                """
                url = service.BASE_PATH + '/test-support/wage-advances-settlement'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_id:
                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /test-support/wage-advances-settlement/{id}
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/test-support/wage-advances-settlement/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class wage_advance_settlement:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/wage-advance-settlement
                """
                url = service.BASE_PATH + '/test-support/wage-advance-settlement'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class settlement_for_persons:
            @staticmethod
            async def get(client, complete_wage_finalization_id=None, data=None) -> dict:
                """
                GET /test-support/settlement-for-persons
                Query params: completeWageFinalizationId (optional)
                """
                url = service.BASE_PATH + '/test-support/settlement-for-persons'
                query_params = {
                    'completeWageFinalizationId': complete_wage_finalization_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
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

        class debt_amounts_to_recover:
            @staticmethod
            async def get(client, debt_id=None, data=None) -> dict:
                """
                GET /test-support/debt-amounts-to-recover
                Query params: debtId (optional)
                """
                url = service.BASE_PATH + '/test-support/debt-amounts-to-recover'
                query_params = {
                    'debtId': debt_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class collective_debt_settlement_amounts_to_recover:
            @staticmethod
            async def get(client, collective_debt_settlement_id, data=None) -> dict:
                """
                GET /test-support/collective-debt-settlement-amounts-to-recover
                Query params: collectiveDebtSettlementId (required)
                """
                url = service.BASE_PATH + '/test-support/collective-debt-settlement-amounts-to-recover'
                query_params = {
                    'collectiveDebtSettlementId': collective_debt_settlement_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if collective_debt_settlement_id is None:
                    raise ValueError('Query parameter "collectiveDebtSettlementId" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )
