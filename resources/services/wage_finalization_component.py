class service:
    BASE_PATH = '/wage-finalization-component'
    class v1:
        class wageresults:
            class synchronize_subtotals:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/wageresults/synchronize-subtotals
                    """
                    url = service.BASE_PATH + '/v1/wageresults/synchronize-subtotals'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            @staticmethod
            async def get(client, ess_agreement, data=None) -> dict:
                """
                GET /v1/wageresults
                Query params: essAgreement (required)
                """
                url = service.BASE_PATH + '/v1/wageresults'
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

            class by_wage_calculation_id:
                @staticmethod
                async def get(client, wage_calculation_id, data=None) -> dict:
                    """
                    GET /v1/wageresults/{wageCalculationId}
                    Path params: wageCalculationId (required)
                    """
                    path_params = {
                        'wageCalculationId': wage_calculation_id,
                    }
                    url = (service.BASE_PATH + '/v1/wageresults/{wageCalculationId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class by_wage_result_element_id:
                    @staticmethod
                    async def get(client, wage_calculation_id, wage_result_element_id, data=None) -> dict:
                        """
                        GET /v1/wageresults/{wageCalculationId}/{wageResultElementId}
                        Path params: wageCalculationId (required), wageResultElementId (required)
                        """
                        path_params = {
                            'wageCalculationId': wage_calculation_id,
                            'wageResultElementId': wage_result_element_id,
                        }
                        url = (service.BASE_PATH + '/v1/wageresults/{wageCalculationId}/{wageResultElementId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class justification:
                    @staticmethod
                    async def get(client, wage_calculation_id, data=None) -> dict:
                        """
                        GET /v1/wageresults/{wageCalculationId}/justification
                        Path params: wageCalculationId (required)
                        """
                        path_params = {
                            'wageCalculationId': wage_calculation_id,
                        }
                        url = (service.BASE_PATH + '/v1/wageresults/{wageCalculationId}/justification').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class persons:
            class net_amount_to_recover:
                class synchronize:
                    @staticmethod
                    async def post(client, data=None) -> dict:
                        """
                        POST /v1/persons/net-amount-to-recover/synchronize
                        """
                        url = service.BASE_PATH + '/v1/persons/net-amount-to-recover/synchronize'
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

            class by_person_id:
                @staticmethod
                async def get(client, person_id, data=None) -> dict:
                    """
                    GET /v1/persons/{personId}
                    Path params: personId (required)
                    """
                    path_params = {
                        'personId': person_id,
                    }
                    url = (service.BASE_PATH + '/v1/persons/{personId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class agreement_ess_references:
                @staticmethod
                async def get(client, person_ssin, data=None) -> dict:
                    """
                    GET /v1/persons/agreement-ess-references
                    Query params: personSsin (required)
                    """
                    url = service.BASE_PATH + '/v1/persons/agreement-ess-references'
                    query_params = {
                        'personSsin': person_ssin,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if person_ssin is None:
                        raise ValueError('Query parameter "personSsin" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class non_finalized_corrections:
            class update_to_be_invoiced:
                @staticmethod
                async def post(client, company_id, data=None) -> dict:
                    """
                    POST /v1/non-finalized-corrections/update-to-be-invoiced
                    Query params: companyId (required)
                    """
                    url = service.BASE_PATH + '/v1/non-finalized-corrections/update-to-be-invoiced'
                    query_params = {
                        'companyId': company_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if company_id is None:
                        raise ValueError('Query parameter "companyId" is required')
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # [
                    #     {
                    #         "wageCalculationId": "string",
                    #         "toBeInvoiced": true
                    #     }
                    # ]

            @staticmethod
            async def get(client, company_id, ess_agreement=None, year=None, data=None) -> dict:
                """
                GET /v1/non-finalized-corrections
                Query params: companyId (required), essAgreement (optional), year (optional)
                """
                url = service.BASE_PATH + '/v1/non-finalized-corrections'
                query_params = {
                    'companyId': company_id,
                    'essAgreement': ess_agreement,
                    'year': year,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if company_id is None:
                    raise ValueError('Query parameter "companyId" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class currentwageperiodforagreements:
            class synchronize:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/currentwageperiodforagreements/synchronize
                    """
                    url = service.BASE_PATH + '/v1/currentwageperiodforagreements/synchronize'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class completewagefinalizations:
            @staticmethod
            async def get(client, company_ess_reference, status=None, data=None) -> dict:
                """
                GET /v1/completewagefinalizations
                Query params: companyEssReference (required), status (optional)
                """
                url = service.BASE_PATH + '/v1/completewagefinalizations'
                query_params = {
                    'companyEssReference': company_ess_reference,
                    'status': status,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if company_ess_reference is None:
                    raise ValueError('Query parameter "companyEssReference" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/completewagefinalizations
                """
                url = service.BASE_PATH + '/v1/completewagefinalizations'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "wagePeriodRange": {
                #         "startDate": "string",
                #         "endDate": "string"
                #     },
                #     "finalizationGroupId": "string",
                #     "individualEssAgreement": "string",
                #     "excludedEssAgreements": [
                #         "string"
                #     ],
                #     "type": "CORRECTIONS_ONLY",
                #     "paymentExecutionDate": "string",
                #     "wageCalculationsHashCode": 0
                # }

            class by_complete_wage_finalization_id:
                class finalize:
                    @staticmethod
                    async def post(client, complete_wage_finalization_id, data=None) -> dict:
                        """
                        POST /v1/completewagefinalizations/{completeWageFinalizationId}/finalize
                        Path params: completeWageFinalizationId (required)
                        """
                        path_params = {
                            'completeWageFinalizationId': complete_wage_finalization_id,
                        }
                        url = (service.BASE_PATH + '/v1/completewagefinalizations/{completeWageFinalizationId}/finalize').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

                @staticmethod
                async def get(client, complete_wage_finalization_id, data=None) -> dict:
                    """
                    GET /v1/completewagefinalizations/{completeWageFinalizationId}
                    Path params: completeWageFinalizationId (required)
                    """
                    path_params = {
                        'completeWageFinalizationId': complete_wage_finalization_id,
                    }
                    url = (service.BASE_PATH + '/v1/completewagefinalizations/{completeWageFinalizationId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                @staticmethod
                async def delete(client, complete_wage_finalization_id, data=None) -> dict:
                    """
                    DELETE /v1/completewagefinalizations/{completeWageFinalizationId}
                    Path params: completeWageFinalizationId (required)
                    """
                    path_params = {
                        'completeWageFinalizationId': complete_wage_finalization_id,
                    }
                    url = (service.BASE_PATH + '/v1/completewagefinalizations/{completeWageFinalizationId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'DELETE', url, json=data, params=query_params,
                    )

                class more_recent_wage_calculations:
                    @staticmethod
                    async def get(client, complete_wage_finalization_id, data=None) -> dict:
                        """
                        GET /v1/completewagefinalizations/{completeWageFinalizationId}/moreRecentWageCalculations
                        Path params: completeWageFinalizationId (required)
                        """
                        path_params = {
                            'completeWageFinalizationId': complete_wage_finalization_id,
                        }
                        url = (service.BASE_PATH + '/v1/completewagefinalizations/{completeWageFinalizationId}/moreRecentWageCalculations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class synchronize_finalized:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/completewagefinalizations/synchronize-finalized
                    """
                    url = service.BASE_PATH + '/v1/completewagefinalizations/synchronize-finalized'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyEssReferences": [
                    #         "string"
                    #     ]
                    # }

            class synchronize_finalization_results:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/completewagefinalizations/synchronize-finalization-results
                    """
                    url = service.BASE_PATH + '/v1/completewagefinalizations/synchronize-finalization-results'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class automatic_finalize_for_finalizationgroup:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/completewagefinalizations/automatic-finalize-for-finalizationgroup
                    """
                    url = service.BASE_PATH + '/v1/completewagefinalizations/automatic-finalize-for-finalizationgroup'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyEssReference": "string",
                    #     "finalizationGroupCode": "string",
                    #     "currentWagePeriodEndDate": "string"
                    # }

            class automatic_finalize:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/completewagefinalizations/automatic-finalize
                    """
                    url = service.BASE_PATH + '/v1/completewagefinalizations/automatic-finalize'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyEssReference": "string",
                    #     "essAgreement": "string",
                    #     "currentWagePeriodEndDate": "string"
                    # }

            class automatic_finalize_for_agreement:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/completewagefinalizations/automatic-finalize-for-agreement
                    """
                    url = service.BASE_PATH + '/v1/completewagefinalizations/automatic-finalize-for-agreement'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyEssReference": "string",
                    #     "essAgreement": "string",
                    #     "currentWagePeriodEndDate": "string"
                    # }

            class automatic_corrections_finalize_for_group:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/completewagefinalizations/automatic-corrections-finalize-for-group
                    """
                    url = service.BASE_PATH + '/v1/completewagefinalizations/automatic-corrections-finalize-for-group'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyEssReference": "string",
                    #     "finalizationGroupCode": "string",
                    #     "endDate": "string"
                    # }

            class automatic_corrections_finalize_for_agreement:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/completewagefinalizations/automatic-corrections-finalize-for-agreement
                    """
                    url = service.BASE_PATH + '/v1/completewagefinalizations/automatic-corrections-finalize-for-agreement'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyEssReference": "string",
                    #     "essAgreement": "string",
                    #     "endDate": "string"
                    # }

            class automatic_corrections_finalize:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/completewagefinalizations/automatic-corrections-finalize
                    """
                    url = service.BASE_PATH + '/v1/completewagefinalizations/automatic-corrections-finalize'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyEssReference": "string",
                    #     "essAgreement": "string",
                    #     "endDate": "string"
                    # }

            class validated:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /v1/completewagefinalizations/validated
                    """
                    url = service.BASE_PATH + '/v1/completewagefinalizations/validated'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class proposals:
                @staticmethod
                async def get(client, wage_period_range_end_date, type, finalization_group_id, individual_ess_agreement=None, excluded_ess_agreement=None, data=None) -> dict:
                    """
                    GET /v1/completewagefinalizations/proposals
                    Query params: wagePeriodRangeEndDate (required), individualEssAgreement (optional), excludedEssAgreement (optional), type (required), finalizationGroupId (required)
                    """
                    url = service.BASE_PATH + '/v1/completewagefinalizations/proposals'
                    query_params = {
                        'wagePeriodRangeEndDate': wage_period_range_end_date,
                        'individualEssAgreement': individual_ess_agreement,
                        'excludedEssAgreement': excluded_ess_agreement,
                        'type': type,
                        'finalizationGroupId': finalization_group_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if wage_period_range_end_date is None:
                        raise ValueError('Query parameter "wagePeriodRangeEndDate" is required')
                    if type is None:
                        raise ValueError('Query parameter "type" is required')
                    if finalization_group_id is None:
                        raise ValueError('Query parameter "finalizationGroupId" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class agreements_with_different_current_wage_period:
                @staticmethod
                async def get(client, finalization_group_id, data=None) -> dict:
                    """
                    GET /v1/completewagefinalizations/agreements-with-different-current-wage-period
                    Query params: finalizationGroupId (required)
                    """
                    url = service.BASE_PATH + '/v1/completewagefinalizations/agreements-with-different-current-wage-period'
                    query_params = {
                        'finalizationGroupId': finalization_group_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if finalization_group_id is None:
                        raise ValueError('Query parameter "finalizationGroupId" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class agreements:
            class all_employer_social_security:
                class synchronize:
                    @staticmethod
                    async def post(client, data=None) -> dict:
                        """
                        POST /v1/agreements/all-employer-social-security/synchronize
                        """
                        url = service.BASE_PATH + '/v1/agreements/all-employer-social-security/synchronize'
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

            @staticmethod
            async def get(client, ess_agreement, data=None) -> dict:
                """
                GET /v1/agreements
                Query params: essAgreement (required)
                """
                url = service.BASE_PATH + '/v1/agreements'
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

            class by_ess_agreement:
                class current_wage_period:
                    @staticmethod
                    async def get(client, ess_agreement, data=None) -> dict:
                        """
                        GET /v1/agreements/{essAgreement}/current-wage-period
                        Path params: essAgreement (required)
                        """
                        path_params = {
                            'essAgreement': ess_agreement,
                        }
                        url = (service.BASE_PATH + '/v1/agreements/{essAgreement}/current-wage-period').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class global_statistics:
            class by_finalization_group_id:
                class gross_net_company:
                    @staticmethod
                    async def get(client, finalization_group_id, gross_net_company_type, wage_period_end_date=None, data=None) -> dict:
                        """
                        GET /v1/global-statistics/{finalizationGroupId}/gross-net-company
                        Path params: finalizationGroupId (required)
                        Query params: wagePeriodEndDate (optional), grossNetCompanyType (required)
                        """
                        path_params = {
                            'finalizationGroupId': finalization_group_id,
                        }
                        url = (service.BASE_PATH + '/v1/global-statistics/{finalizationGroupId}/gross-net-company').format(**path_params)
                        query_params = {
                            'wagePeriodEndDate': wage_period_end_date,
                            'grossNetCompanyType': gross_net_company_type,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        if gross_net_company_type is None:
                            raise ValueError('Query parameter "grossNetCompanyType" is required')
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class gross_net_company_detail:
                    @staticmethod
                    async def get(client, finalization_group_id, sub_total_identifier, wage_period_end_date, gross_net_company_type, wage_element_code=None, data=None) -> dict:
                        """
                        GET /v1/global-statistics/{finalizationGroupId}/gross-net-company-detail
                        Path params: finalizationGroupId (required)
                        Query params: subTotalIdentifier (required), wageElementCode (optional), wagePeriodEndDate (required), grossNetCompanyType (required)
                        """
                        path_params = {
                            'finalizationGroupId': finalization_group_id,
                        }
                        url = (service.BASE_PATH + '/v1/global-statistics/{finalizationGroupId}/gross-net-company-detail').format(**path_params)
                        query_params = {
                            'subTotalIdentifier': sub_total_identifier,
                            'wageElementCode': wage_element_code,
                            'wagePeriodEndDate': wage_period_end_date,
                            'grossNetCompanyType': gross_net_company_type,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        if sub_total_identifier is None:
                            raise ValueError('Query parameter "subTotalIdentifier" is required')
                        if wage_period_end_date is None:
                            raise ValueError('Query parameter "wagePeriodEndDate" is required')
                        if gross_net_company_type is None:
                            raise ValueError('Query parameter "grossNetCompanyType" is required')
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class finalization_groups:
            @staticmethod
            async def get_return_all_finalization_groups_for_company_id(client, company_id, data=None) -> dict:
                """
                GET /v1/finalization-groups
                Summary: Return all finalization groups for company id
                Query params: companyId (required)
                """
                url = service.BASE_PATH + '/v1/finalization-groups'
                query_params = {
                    'companyId': company_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if company_id is None:
                    raise ValueError('Query parameter "companyId" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_finalization_group_id:
                @staticmethod
                async def get_return_finalization_group_for_id(client, finalization_group_id, data=None) -> dict:
                    """
                    GET /v1/finalization-groups/{finalizationGroupId}
                    Summary: Return finalization group for id
                    Path params: finalizationGroupId (required)
                    """
                    path_params = {
                        'finalizationGroupId': finalization_group_id,
                    }
                    url = (service.BASE_PATH + '/v1/finalization-groups/{finalizationGroupId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class current_wage_period:
                    @staticmethod
                    async def get_return_current_wage_period_for_a_finalization_group(client, finalization_group_id, excluded_ess_agreement=None, data=None) -> dict:
                        """
                        GET /v1/finalization-groups/{finalizationGroupId}/current-wage-period
                        Summary: Return current wage period for a finalization group
                        Path params: finalizationGroupId (required)
                        Query params: excludedEssAgreement (optional)
                        """
                        path_params = {
                            'finalizationGroupId': finalization_group_id,
                        }
                        url = (service.BASE_PATH + '/v1/finalization-groups/{finalizationGroupId}/current-wage-period').format(**path_params)
                        query_params = {
                            'excludedEssAgreement': excluded_ess_agreement,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class agreements:
                    @staticmethod
                    async def get_return_all_agreements_for_the_given_finalization_group_id(client, finalization_group_id, data=None) -> dict:
                        """
                        GET /v1/finalization-groups/{finalizationGroupId}/agreements
                        Summary: Return all agreements for the given finalization group id
                        Path params: finalizationGroupId (required)
                        """
                        path_params = {
                            'finalizationGroupId': finalization_group_id,
                        }
                        url = (service.BASE_PATH + '/v1/finalization-groups/{finalizationGroupId}/agreements').format(**path_params)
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
                @staticmethod
                async def get(client, company_id, data=None) -> dict:
                    """
                    GET /v1/companies/{companyId}
                    Path params: companyId (required)
                    """
                    path_params = {
                        'companyId': company_id,
                    }
                    url = (service.BASE_PATH + '/v1/companies/{companyId}').format(**path_params)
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

        class complete_wage_finalization:
            @staticmethod
            async def get(client, max_amount_of_results=None, complete_wage_finalization_id=None, data=None) -> dict:
                """
                GET /test-support/complete-wage-finalization
                Query params: maxAmountOfResults (optional), completeWageFinalizationId (optional)
                """
                url = service.BASE_PATH + '/test-support/complete-wage-finalization'
                query_params = {
                    'maxAmountOfResults': max_amount_of_results,
                    'completeWageFinalizationId': complete_wage_finalization_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class get_everesst_wage_finalization_id:
                class by_complete_wage_finalization_id:
                    @staticmethod
                    async def get(client, complete_wage_finalization_id, data=None) -> dict:
                        """
                        GET /test-support/complete-wage-finalization/get-everesst-wage-finalization-id/{completeWageFinalizationId}
                        Path params: completeWageFinalizationId (required)
                        """
                        path_params = {
                            'completeWageFinalizationId': complete_wage_finalization_id,
                        }
                        url = (service.BASE_PATH + '/test-support/complete-wage-finalization/get-everesst-wage-finalization-id/{completeWageFinalizationId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )
