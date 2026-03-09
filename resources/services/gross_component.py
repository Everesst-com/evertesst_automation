class service:
    BASE_PATH = '/gross-component'
    class v1:
        class reference_data:
            class by_data_type:
                @staticmethod
                async def get(client, data_type, data=None) -> dict:
                    """
                    GET /v1/reference-data/{dataType}
                    Path params: dataType (required)
                    """
                    path_params = {
                        'dataType': data_type,
                    }
                    url = (service.BASE_PATH + '/v1/reference-data/{dataType}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                @staticmethod
                async def post(client, data_type, data=None) -> dict:
                    """
                    POST /v1/reference-data/{dataType}
                    Path params: dataType (required)
                    """
                    path_params = {
                        'dataType': data_type,
                    }
                    url = (service.BASE_PATH + '/v1/reference-data/{dataType}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "versionId": "string",
                    #     "data": null
                    # }

                class by_version_id:
                    @staticmethod
                    async def get(client, data_type, version_id, data=None) -> dict:
                        """
                        GET /v1/reference-data/{dataType}/{versionId}
                        Path params: dataType (required), versionId (required)
                        """
                        path_params = {
                            'dataType': data_type,
                            'versionId': version_id,
                        }
                        url = (service.BASE_PATH + '/v1/reference-data/{dataType}/{versionId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class data_types:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /v1/reference-data/data-types
                    """
                    url = service.BASE_PATH + '/v1/reference-data/data-types'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class transport_table:
            class by_ess_reference:
                @staticmethod
                async def get(client, ess_reference, data=None) -> dict:
                    """
                    GET /v1/transport-table/{essReference}
                    Path params: essReference (required)
                    """
                    path_params = {
                        'essReference': ess_reference,
                    }
                    url = (service.BASE_PATH + '/v1/transport-table/{essReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class essreferences:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /v1/transport-table/essreferences
                    """
                    url = service.BASE_PATH + '/v1/transport-table/essreferences'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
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

        class referencetables:
            class wagescale:
                class youth:
                    class by_ess_reference:
                        @staticmethod
                        async def get(client, ess_reference, data=None) -> dict:
                            """
                            GET /test-support/referencetables/wagescale/youth/{essReference}
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/test-support/referencetables/wagescale/youth/{essReference}').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

                class student:
                    class by_ess_reference:
                        @staticmethod
                        async def get(client, ess_reference, data=None) -> dict:
                            """
                            GET /test-support/referencetables/wagescale/student/{essReference}
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/test-support/referencetables/wagescale/student/{essReference}').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

                class standard:
                    class by_ess_reference:
                        @staticmethod
                        async def get(client, ess_reference, data=None) -> dict:
                            """
                            GET /test-support/referencetables/wagescale/standard/{essReference}
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/test-support/referencetables/wagescale/standard/{essReference}').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

                class agmmi:
                    class by_ess_reference:
                        @staticmethod
                        async def get(client, ess_reference, data=None) -> dict:
                            """
                            GET /test-support/referencetables/wagescale/agmmi/{essReference}
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/test-support/referencetables/wagescale/agmmi/{essReference}').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

            class minimum_benefit_in_kind_company_car:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/referencetables/minimumBenefitInKindCompanyCar
                    """
                    url = service.BASE_PATH + '/test-support/referencetables/minimumBenefitInKindCompanyCar'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class meal_voucher_limit:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/referencetables/mealVoucherLimit
                    """
                    url = service.BASE_PATH + '/test-support/referencetables/mealVoucherLimit'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class maximum_bicycle_allowance:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/referencetables/maximumBicycleAllowance
                    """
                    url = service.BASE_PATH + '/test-support/referencetables/maximumBicycleAllowance'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class educational_leave_wage_limit:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/referencetables/educationalLeaveWageLimit
                    """
                    url = service.BASE_PATH + '/test-support/referencetables/educationalLeaveWageLimit'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class ecovoucherscale:
                class by_ess_reference:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/referencetables/ecovoucherscale/{essReference}
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/referencetables/ecovoucherscale/{essReference}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class costs_reasonable_standards:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/referencetables/costsReasonableStandards
                    """
                    url = service.BASE_PATH + '/test-support/referencetables/costsReasonableStandards'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class carbon_dioxide_emissions:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/referencetables/carbonDioxideEmissions
                    """
                    url = service.BASE_PATH + '/test-support/referencetables/carbonDioxideEmissions'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class benefit_in_kind:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/referencetables/benefitInKind
                    """
                    url = service.BASE_PATH + '/test-support/referencetables/benefitInKind'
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

        class grossingups:
            @staticmethod
            async def get(client, max_amount_of_results=None, employee_agreement_id=None, data=None) -> dict:
                """
                GET /test-support/grossingups
                Query params: maxAmountOfResults (optional), employeeAgreementId (optional)
                """
                url = service.BASE_PATH + '/test-support/grossingups'
                query_params = {
                    'maxAmountOfResults': max_amount_of_results,
                    'employeeAgreementId': employee_agreement_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class business_configurations:
            class wageconcept:
                class by_wage_concept_configuration_version_id:
                    @staticmethod
                    async def get(client, wage_concept_configuration_version_id, data=None) -> dict:
                        """
                        GET /test-support/business-configurations/wageconcept/{wageConceptConfigurationVersionId}
                        Path params: wageConceptConfigurationVersionId (required)
                        """
                        path_params = {
                            'wageConceptConfigurationVersionId': wage_concept_configuration_version_id,
                        }
                        url = (service.BASE_PATH + '/test-support/business-configurations/wageconcept/{wageConceptConfigurationVersionId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )
