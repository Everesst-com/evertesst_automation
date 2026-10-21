class service:
    BASE_PATH = '/fiscal-declaration-service'
    class v1:
        class wage_calculations_rearrangements:
            @staticmethod
            async def put_rearrange__wage__calculations_for_a_company_and_fiscal_period(client, data=None) -> dict:
                """
                PUT /v1/wage-calculations-rearrangements
                Summary: Rearrange Wage Calculations for a company and fiscal period
                """
                url = service.BASE_PATH + '/v1/wage-calculations-rearrangements'
                query_params = None
                return await client.request(
                    'PUT', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "originalFiscalPeriod": "{2022-01}",
                #     "companyEssReference": "Fegeka",
                #     "companyFiscalPeriodClosureId": "728c6564-5617-47db-ab8a-d3b91e12b955",
                #     "rearrangements": {},
                #     "version": 1
                # }

        class finprof_declarations:
            class by_rejected_fin_prof_declaration_id:
                class reason_of_rejection:
                    @staticmethod
                    async def put_update_reason_of_rejection_for_a_rejected__fin_prof_declaration(client, rejected_fin_prof_declaration_id, data=None) -> dict:
                        """
                        PUT /v1/finprof-declarations/{rejectedFinProfDeclarationId}/reason-of-rejection
                        Summary: Update reason of rejection for a rejected FinProf declaration
                        Path params: rejectedFinProfDeclarationId (required)
                        """
                        path_params = {
                            'rejectedFinProfDeclarationId': rejected_fin_prof_declaration_id,
                        }
                        url = (service.BASE_PATH + '/v1/finprof-declarations/{rejectedFinProfDeclarationId}/reason-of-rejection').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "newReasonOfRejection": "Negative prepayment amount"
                        # }

            class register_resolved_finprof_declarations:
                @staticmethod
                async def put_register_all_reasons_of_rejection_of_a_company_as_resolved_for_a__finprof_bundle(client, data=None) -> dict:
                    """
                    PUT /v1/finprof-declarations/register-resolved-finprof-declarations
                    Summary: Register all reasons of rejection of a company as resolved for a Finprof bundle
                    """
                    url = service.BASE_PATH + '/v1/finprof-declarations/register-resolved-finprof-declarations'
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyId": "728c6564-5617-47db-ab8a-d3b91e12b955",
                    #     "finProfBundleId": "9c2d9007-0fc0-48cb-a01f-cb448e265ab1"
                    # }

            @staticmethod
            async def get_all(client, pageable, year=None, month=None, company_ess_reference=None, nature=None, statuses=None, status_of_rejection=None, data=None) -> dict:
                """
                GET /v1/finprof-declarations
                Summary: Find all Finprof declaration overviews by fiscal period, company ess reference, nature, statuses and status of rejection
                Query params: year (optional), month (optional), companyEssReference (optional), nature (optional), statuses (optional), statusOfRejection (optional), pageable (required)
                """
                url = service.BASE_PATH + '/v1/finprof-declarations'
                query_params = {
                    'year': year,
                    'month': month,
                    'companyEssReference': company_ess_reference,
                    'nature': nature,
                    'statuses': statuses,
                    'statusOfRejection': status_of_rejection,
                    'pageable': pageable,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if pageable is None:
                    raise ValueError('Query parameter "pageable" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_fin_prof_declaration_id:
                class justification:
                    @staticmethod
                    async def get_retreive__finprof_declaration_justification_by_fiscal_declaration_id(client, fin_prof_declaration_id, data=None) -> dict:
                        """
                        GET /v1/finprof-declarations/{finProfDeclarationId}/justification
                        Summary: Retreive Finprof declaration justification by fiscal declaration id
                        Path params: finProfDeclarationId (required)
                        """
                        path_params = {
                            'finProfDeclarationId': fin_prof_declaration_id,
                        }
                        url = (service.BASE_PATH + '/v1/finprof-declarations/{finProfDeclarationId}/justification').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class by_company_id:
                class by_fiscal_period:
                    class total_prepayments:
                        @staticmethod
                        async def get_get_total_prepayments_amounts_by_fiscal_period_and_company_id(client, company_id, fiscal_period, data=None) -> dict:
                            """
                            GET /v1/finprof-declarations/{companyId}/{fiscalPeriod}/total-prepayments
                            Summary: Get total prepayments amounts by fiscal period and company id
                            Path params: companyId (required), fiscalPeriod (required)
                            """
                            path_params = {
                                'companyId': company_id,
                                'fiscalPeriod': fiscal_period,
                            }
                            url = (service.BASE_PATH + '/v1/finprof-declarations/{companyId}/{fiscalPeriod}/total-prepayments').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

            class by_company_ess_reference:
                class by_fiscal_year:
                    class by_month:
                        class prepayments:
                            @staticmethod
                            async def get_get_fiscal_year_prepayments_amounts_by_fiscal_year__month_and_company_ess_reference(client, company_ess_reference, fiscal_year, month, data=None) -> dict:
                                """
                                GET /v1/finprof-declarations/{companyEssReference}/{fiscalYear}/{month}/prepayments
                                Summary: Get fiscal year prepayments amounts by fiscal year, month and company ess reference
                                Path params: companyEssReference (required), fiscalYear (required), month (required)
                                """
                                path_params = {
                                    'companyEssReference': company_ess_reference,
                                    'fiscalYear': fiscal_year,
                                    'month': month,
                                }
                                url = (service.BASE_PATH + '/v1/finprof-declarations/{companyEssReference}/{fiscalYear}/{month}/prepayments').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

                    class prepayments:
                        class with_errors:
                            @staticmethod
                            async def get_get_fiscal_year_prepayments_amounts_by_fiscal_year_and_company_ess_reference(client, company_ess_reference, fiscal_year, data=None) -> dict:
                                """
                                GET /v1/finprof-declarations/{companyEssReference}/{fiscalYear}/prepayments/with-errors
                                Summary: Get fiscal year prepayments amounts by fiscal year and company ess reference
                                Path params: companyEssReference (required), fiscalYear (required)
                                """
                                path_params = {
                                    'companyEssReference': company_ess_reference,
                                    'fiscalYear': fiscal_year,
                                }
                                url = (service.BASE_PATH + '/v1/finprof-declarations/{companyEssReference}/{fiscalYear}/prepayments/with-errors').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

            class unresolved_finprof_declarations:
                @staticmethod
                async def get_find_all_companies_having__finprof_declarations_with_unresolved_reasons_of_rejection(client, pageable, data=None) -> dict:
                    """
                    GET /v1/finprof-declarations/unresolved-finprof-declarations
                    Summary: Find all companies having Finprof declarations with unresolved reasons of rejection
                    Query params: pageable (required)
                    """
                    url = service.BASE_PATH + '/v1/finprof-declarations/unresolved-finprof-declarations'
                    query_params = {
                        'pageable': pageable,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if pageable is None:
                        raise ValueError('Query parameter "pageable" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class finprof_closure_dates:
            class by_fiscal_year:
                @staticmethod
                async def put_register_finprof_closure_date_for_a_given_year(client, fiscal_year, data=None) -> dict:
                    """
                    PUT /v1/finprof-closure-dates/{fiscalYear}
                    Summary: Register finprof closure date for a given year
                    Path params: fiscalYear (required)
                    """
                    path_params = {
                        'fiscalYear': fiscal_year,
                    }
                    url = (service.BASE_PATH + '/v1/finprof-closure-dates/{fiscalYear}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "finProfClosureDate": "2021-04-27"
                    # }

                class information:
                    @staticmethod
                    async def get_get_fiscal_year__fin_prof_information(client, fiscal_year, data=None) -> dict:
                        """
                        GET /v1/finprof-closure-dates/{fiscalYear}/information
                        Summary: Get fiscal year FinProf information
                        Path params: fiscalYear (required)
                        """
                        path_params = {
                            'fiscalYear': fiscal_year,
                        }
                        url = (service.BASE_PATH + '/v1/finprof-closure-dates/{fiscalYear}/information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            @staticmethod
            async def get_find_all_finprof_closure_dates_for_all_fiscal_years(client, data=None) -> dict:
                """
                GET /v1/finprof-closure-dates
                Summary: Find all finprof closure dates for all fiscal years
                """
                url = service.BASE_PATH + '/v1/finprof-closure-dates'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class finprof_bundles:
            class by_id:
                class uploaded:
                    @staticmethod
                    async def put_register__finprof_bundle_as_uploaded(client, id, data=None) -> dict:
                        """
                        PUT /v1/finprof-bundles/{id}/uploaded
                        Summary: Register Finprof bundle as uploaded
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/finprof-bundles/{id}/uploaded').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class register_feedback:
                    @staticmethod
                    async def put_register_feedback_for__finprof_bundle(client, id, data=None) -> dict:
                        """
                        PUT /v1/finprof-bundles/{id}/register-feedback
                        Summary: Register feedback for Finprof bundle
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/finprof-bundles/{id}/register-feedback').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "rejectionReasonsByRejectedFinProfDeclarationNumber": {}
                        # }

                class accepted:
                    @staticmethod
                    async def put_accept__finprof_bundle(client, id, data=None) -> dict:
                        """
                        PUT /v1/finprof-bundles/{id}/accepted
                        Summary: Accept Finprof bundle
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/finprof-bundles/{id}/accepted').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                @staticmethod
                async def get_get__finprof_bundle__x_m_l_by_id(client, id, data=None) -> dict:
                    """
                    GET /v1/finprof-bundles/{id}
                    Summary: Get Finprof bundle XML by id
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/v1/finprof-bundles/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            @staticmethod
            async def get_find_all__finprof_bundles(client, pageable, data=None) -> dict:
                """
                GET /v1/finprof-bundles
                Summary: Find all Finprof bundles
                Query params: pageable (required)
                """
                url = service.BASE_PATH + '/v1/finprof-bundles'
                query_params = {
                    'pageable': pageable,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if pageable is None:
                    raise ValueError('Query parameter "pageable" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            @staticmethod
            async def post_create__finprof_bundle_for_a_specific_period(client, data=None) -> dict:
                """
                POST /v1/finprof-bundles
                Summary: Create Finprof bundle for a specific period
                """
                url = service.BASE_PATH + '/v1/finprof-bundles'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "year": 2021,
                #     "month": "JANUARY"
                # }

            class declarations:
                class by_declaration_number:
                    @staticmethod
                    async def get_get_company_number_by__finprof_declaration_number(client, declaration_number, data=None) -> dict:
                        """
                        GET /v1/finprof-bundles/declarations/{declarationNumber}
                        Summary: Get company number by Finprof declaration number
                        Path params: declarationNumber (required)
                        """
                        path_params = {
                            'declarationNumber': declaration_number,
                        }
                        url = (service.BASE_PATH + '/v1/finprof-bundles/declarations/{declarationNumber}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class finprof_after_closure_declarations:
            class by_id:
                class in_progress:
                    @staticmethod
                    async def put_register__fin_prof_after_closure_declaration_as_in_progress(client, id, data=None) -> dict:
                        """
                        PUT /v1/finprof-after-closure-declarations/{id}/in-progress
                        Summary: Register FinProf after closure declaration as in progress
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/finprof-after-closure-declarations/{id}/in-progress').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class completed:
                    @staticmethod
                    async def put_complete__fin_prof_after_closure_declaration(client, id, data=None) -> dict:
                        """
                        PUT /v1/finprof-after-closure-declarations/{id}/completed
                        Summary: Complete FinProf after closure declaration
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/finprof-after-closure-declarations/{id}/completed').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

            @staticmethod
            async def get_find_all__fin_prof_after_closure_declaration_overviews_by_fiscal_period__company_ess_reference__nature_and_statuses(client, pageable, year=None, month=None, company_ess_reference=None, nature=None, statuses=None, data=None) -> dict:
                """
                GET /v1/finprof-after-closure-declarations
                Summary: Find all FinProf after closure declaration overviews by fiscal period, company ess reference, nature and statuses
                Query params: year (optional), month (optional), companyEssReference (optional), nature (optional), statuses (optional), pageable (required)
                """
                url = service.BASE_PATH + '/v1/finprof-after-closure-declarations'
                query_params = {
                    'year': year,
                    'month': month,
                    'companyEssReference': company_ess_reference,
                    'nature': nature,
                    'statuses': statuses,
                    'pageable': pageable,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if pageable is None:
                    raise ValueError('Query parameter "pageable" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_fin_prof_after_closure_declaration_id:
                class justification:
                    @staticmethod
                    async def get_retreive__finprof_after_closure_declaration_justification_by_finprof_after_closure_declaration_id(client, fin_prof_after_closure_declaration_id, data=None) -> dict:
                        """
                        GET /v1/finprof-after-closure-declarations/{finProfAfterClosureDeclarationId}/justification
                        Summary: Retreive Finprof after closure declaration justification by finprof after closure declaration id
                        Path params: finProfAfterClosureDeclarationId (required)
                        """
                        path_params = {
                            'finProfAfterClosureDeclarationId': fin_prof_after_closure_declaration_id,
                        }
                        url = (service.BASE_PATH + '/v1/finprof-after-closure-declarations/{finProfAfterClosureDeclarationId}/justification').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class belcotax_interpretations:
            @staticmethod
            async def put_retrigger__belcotax_interpretations_for_a_fiscal_year(client, data=None) -> dict:
                """
                PUT /v1/belcotax-interpretations
                Summary: Retrigger Belcotax interpretations for a fiscal year
                """
                url = service.BASE_PATH + '/v1/belcotax-interpretations'
                query_params = None
                return await client.request(
                    'PUT', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "fiscalYear": 2021
                # }

        class belcotax_declarations:
            class pro_forma_fiscal_slips_sent:
                @staticmethod
                async def put_send_pro_forma_fiscal_slip_information_for_all_non_bundled_original__belcotax_declarations_of_a_person_for_a_fiscal_year(client, data=None) -> dict:
                    """
                    PUT /v1/belcotax-declarations/pro-forma-fiscal-slips-sent
                    Summary: Send pro forma fiscal slip information for all non-bundled original Belcotax declarations of a person for a fiscal year
                    """
                    url = service.BASE_PATH + '/v1/belcotax-declarations/pro-forma-fiscal-slips-sent'
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyEssReference": "CompanyNV",
                    #     "ssin": 93060425667,
                    #     "fiscalYear": 2025
                    # }

            @staticmethod
            async def get_find_all__belcotax_declaration_overviews_by_fiscal_year__company_ess_reference__nature__ssin__zone_errors_present_and_statuses(client, pageable, year=None, company_ess_reference=None, nature=None, ssin=None, zone_errors_present=None, statuses=None, data=None) -> dict:
                """
                GET /v1/belcotax-declarations
                Summary: Find all Belcotax declaration overviews by fiscal year, company ess reference, nature, ssin, zone errors present and statuses
                Query params: year (optional), companyEssReference (optional), nature (optional), ssin (optional), zoneErrorsPresent (optional), statuses (optional), pageable (required)
                """
                url = service.BASE_PATH + '/v1/belcotax-declarations'
                query_params = {
                    'year': year,
                    'companyEssReference': company_ess_reference,
                    'nature': nature,
                    'ssin': ssin,
                    'zoneErrorsPresent': zone_errors_present,
                    'statuses': statuses,
                    'pageable': pageable,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if pageable is None:
                    raise ValueError('Query parameter "pageable" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_person_id:
                class by_fiscal_year:
                    class zone_errors:
                        @staticmethod
                        async def get_find_all_nature_zone_errors_by_fiscal_year_and_person_id(client, person_id, fiscal_year, data=None) -> dict:
                            """
                            GET /v1/belcotax-declarations/{personId}/{fiscalYear}/zone-errors
                            Summary: Find all nature zone errors by fiscal year and personId
                            Path params: personId (required), fiscalYear (required)
                            """
                            path_params = {
                                'personId': person_id,
                                'fiscalYear': fiscal_year,
                            }
                            url = (service.BASE_PATH + '/v1/belcotax-declarations/{personId}/{fiscalYear}/zone-errors').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

            class by_belcotax_declaration_id:
                class reassignment_information:
                    @staticmethod
                    async def get_retrieve__reassignment__information_by_declaration_id(client, belcotax_declaration_id, data=None) -> dict:
                        """
                        GET /v1/belcotax-declarations/{belcotaxDeclarationId}/reassignmentInformation
                        Summary: Retrieve Reassignment Information by declaration id
                        Path params: belcotaxDeclarationId (required)
                        """
                        path_params = {
                            'belcotaxDeclarationId': belcotax_declaration_id,
                        }
                        url = (service.BASE_PATH + '/v1/belcotax-declarations/{belcotaxDeclarationId}/reassignmentInformation').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class justification:
                    @staticmethod
                    async def get_retrieve__belcotax_declaration_justification_by_declaration_id(client, belcotax_declaration_id, data=None) -> dict:
                        """
                        GET /v1/belcotax-declarations/{belcotaxDeclarationId}/justification
                        Summary: Retrieve Belcotax declaration justification by declaration id
                        Path params: belcotaxDeclarationId (required)
                        """
                        path_params = {
                            'belcotaxDeclarationId': belcotax_declaration_id,
                        }
                        url = (service.BASE_PATH + '/v1/belcotax-declarations/{belcotaxDeclarationId}/justification').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class belcotax_closure_dates:
            class by_fiscal_year:
                @staticmethod
                async def put_register__belcotax_closure_date_for_a_given_year(client, fiscal_year, data=None) -> dict:
                    """
                    PUT /v1/belcotax-closure-dates/{fiscalYear}
                    Summary: Register Belcotax closure date for a given year
                    Path params: fiscalYear (required)
                    """
                    path_params = {
                        'fiscalYear': fiscal_year,
                    }
                    url = (service.BASE_PATH + '/v1/belcotax-closure-dates/{fiscalYear}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "belcotaxClosureDate": "2023-09-30"
                    # }

            @staticmethod
            async def get_find_all__belcotax_closure_dates_for_all_fiscal_years(client, data=None) -> dict:
                """
                GET /v1/belcotax-closure-dates
                Summary: Find all Belcotax closure dates for all fiscal years
                """
                url = service.BASE_PATH + '/v1/belcotax-closure-dates'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class belcotax_bundles:
            class by_id:
                @staticmethod
                async def get_get__belcotax_bundle__x_m_l__j_s_o_n_line_by_id(client, id, data=None) -> dict:
                    """
                    GET /v1/belcotax-bundles/{id}
                    Summary: Get Belcotax bundle XML/JSONLine by id
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/v1/belcotax-bundles/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                @staticmethod
                async def put_update_government_reference_number(client, id, data=None) -> dict:
                    """
                    PUT /v1/belcotax-bundles/{id}
                    Summary: Update government reference number
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/v1/belcotax-bundles/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "governmentReferenceNumber": 123456
                    # }

                class uploaded:
                    @staticmethod
                    async def put_register__belcotax_bundle_as_uploaded(client, id, data=None) -> dict:
                        """
                        PUT /v1/belcotax-bundles/{id}/uploaded
                        Summary: Register Belcotax bundle as uploaded
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/belcotax-bundles/{id}/uploaded').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "governmentReferenceNumber": 123456
                        # }

                class fiscal_slips_sent:
                    @staticmethod
                    async def put_send_fiscal_slips_for_a__belcotax_bundle(client, id, data=None) -> dict:
                        """
                        PUT /v1/belcotax-bundles/{id}/fiscal-slips-sent
                        Summary: Send fiscal slips for a Belcotax bundle
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/belcotax-bundles/{id}/fiscal-slips-sent').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class accepted:
                    @staticmethod
                    async def put_accept__belcotax_bundle(client, id, data=None) -> dict:
                        """
                        PUT /v1/belcotax-bundles/{id}/accepted
                        Summary: Accept Belcotax bundle
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/belcotax-bundles/{id}/accepted').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

            @staticmethod
            async def get_find_all__belcotax_bundles(client, pageable, data=None) -> dict:
                """
                GET /v1/belcotax-bundles
                Summary: Find all Belcotax bundles
                Query params: pageable (required)
                """
                url = service.BASE_PATH + '/v1/belcotax-bundles'
                query_params = {
                    'pageable': pageable,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if pageable is None:
                    raise ValueError('Query parameter "pageable" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            @staticmethod
            async def post_create_original_and_replacement__belcotax_bundles_for_a_specific_fiscal_year(client, data=None) -> dict:
                """
                POST /v1/belcotax-bundles
                Summary: Create original and replacement Belcotax bundles for a specific fiscal year
                """
                url = service.BASE_PATH + '/v1/belcotax-bundles'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "year": 2021
                # }

        class wage_calculations_reassignments:
            class person:
                @staticmethod
                async def post_reassign__wage__calculations_for_a_person_and_fiscal_year(client, data=None) -> dict:
                    """
                    POST /v1/wage-calculations-reassignments/person
                    Summary: Reassign Wage Calculations for a person and fiscal year
                    """
                    url = service.BASE_PATH + '/v1/wage-calculations-reassignments/person'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "personId": "a8e75d45-8d1e-426b-af5a-395c88d958c6",
                    #     "fiscalYear": 2021,
                    #     "reassignedWageCalculations": {}
                    # }

            class company:
                @staticmethod
                async def post_reassign__wage__calculations_for_a_company(client, data=None) -> dict:
                    """
                    POST /v1/wage-calculations-reassignments/company
                    Summary: Reassign Wage Calculations for a company
                    """
                    url = service.BASE_PATH + '/v1/wage-calculations-reassignments/company'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyId": "b7c45d89-3a2f-4e1b-9d5c-8f6e2a1b3c4d",
                    #     "originalFiscalYear": 2023,
                    #     "designatedFiscalYear": 2021,
                    #     "essReference": "CompanyNV",
                    #     "excludedEssAgreements": [
                    #         "string"
                    #     ],
                    #     "agreementTypes": [
                    #         "string"
                    #     ],
                    #     "wageFinalizationIds": [
                    #         "string"
                    #     ]
                    # }

        class fiscal_periods:
            class completeness_check:
                @staticmethod
                async def post_check_fiscal_period_completeness(client, data=None) -> dict:
                    """
                    POST /v1/fiscal-periods/completeness-check
                    Summary: Check fiscal period completeness
                    """
                    url = service.BASE_PATH + '/v1/fiscal-periods/completeness-check'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "year": 2021,
                    #     "month": "JANUARY"
                    # }

            class closure:
                @staticmethod
                async def get_find_all_company_fiscal_period_closure_overviews_by_fiscal_period__company_ess_reference_and_fiscal_period_closure_status(client, pageable, year=None, month=None, company_ess_reference=None, company_fiscal_period_closure_status=None, data=None) -> dict:
                    """
                    GET /v1/fiscal-periods/closure
                    Summary: Find all company fiscal period closure overviews by fiscal period, company ess reference and fiscal period closure status
                    Query params: year (optional), month (optional), companyEssReference (optional), companyFiscalPeriodClosureStatus (optional), pageable (required)
                    """
                    url = service.BASE_PATH + '/v1/fiscal-periods/closure'
                    query_params = {
                        'year': year,
                        'month': month,
                        'companyEssReference': company_ess_reference,
                        'companyFiscalPeriodClosureStatus': company_fiscal_period_closure_status,
                        'pageable': pageable,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if pageable is None:
                        raise ValueError('Query parameter "pageable" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                @staticmethod
                async def post_close__fiscal_period(client, data=None) -> dict:
                    """
                    POST /v1/fiscal-periods/closure
                    Summary: Close Fiscal period
                    """
                    url = service.BASE_PATH + '/v1/fiscal-periods/closure'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "year": 2021,
                    #     "month": "JANUARY"
                    # }

        class default_fiscal_year_closure_date:
            class synchronize:
                @staticmethod
                async def post_synchronize_the_default_fiscal_year_closure_date_by_publishing_a_synchronization_event(client, data=None) -> dict:
                    """
                    POST /v1/default-fiscal-year-closure-date/synchronize
                    Summary: Synchronize the default fiscal year closure date by publishing a synchronization event
                    """
                    url = service.BASE_PATH + '/v1/default-fiscal-year-closure-date/synchronize'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class companybankruptcy:
            class by_company_id:
                class unpaid_wage_calculations:
                    @staticmethod
                    async def post(client, company_id, data=None) -> dict:
                        """
                        POST /v1/companybankruptcy/{companyId}/unpaid-wage-calculations
                        Path params: companyId (required)
                        """
                        path_params = {
                            'companyId': company_id,
                        }
                        url = (service.BASE_PATH + '/v1/companybankruptcy/{companyId}/unpaid-wage-calculations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "unpaidWageCalculationIds": [
                        #         "string"
                        #     ]
                        # }

                class paid_wage_calculations:
                    @staticmethod
                    async def post(client, company_id, data=None) -> dict:
                        """
                        POST /v1/companybankruptcy/{companyId}/paid-wage-calculations
                        Path params: companyId (required)
                        """
                        path_params = {
                            'companyId': company_id,
                        }
                        url = (service.BASE_PATH + '/v1/companybankruptcy/{companyId}/paid-wage-calculations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paidWageCalculationIds": [
                        #         "string"
                        #     ]
                        # }

        class agreement_exemption_deltas:
            class synchronize:
                @staticmethod
                async def post_synchronize_all_agreement_exemption_deltas_by_publishing_a_synchronization_event_for_each_of_them(client, data=None) -> dict:
                    """
                    POST /v1/agreement-exemption-deltas/synchronize
                    Summary: Synchronize all agreement exemption deltas by publishing a synchronization event for each of them
                    """
                    url = service.BASE_PATH + '/v1/agreement-exemption-deltas/synchronize'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class wage_calculations:
            class by_person_id:
                class by_fiscal_year:
                    @staticmethod
                    async def get_get_wage_calculations_by_fiscal_year_and_person_id_applicable_for_reassignment(client, person_id, fiscal_year, pageable, data=None) -> dict:
                        """
                        GET /v1/wage-calculations/{personId}/{fiscalYear}
                        Summary: Get wage calculations by fiscal year and person id applicable for reassignment
                        Path params: personId (required), fiscalYear (required)
                        Query params: pageable (required)
                        """
                        path_params = {
                            'personId': person_id,
                            'fiscalYear': fiscal_year,
                        }
                        url = (service.BASE_PATH + '/v1/wage-calculations/{personId}/{fiscalYear}').format(**path_params)
                        query_params = {
                            'pageable': pageable,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        if pageable is None:
                            raise ValueError('Query parameter "pageable" is required')
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class company_reassignment:
                @staticmethod
                async def get_get_wage_calculations_by_fiscal_year__company_ess_reference__agreement_types__wage_finalization_ids_and_without_excluded_ess_agreements_applicable_for_reassignment(client, company_ess_reference, year, pageable, excluded_ess_agreements=None, agreement_types=None, wage_finalization_ids=None, data=None) -> dict:
                    """
                    GET /v1/wage-calculations/company-reassignment
                    Summary: Get wage calculations by fiscal year, company ess reference, agreement types, wage finalization ids and without excluded ess agreements applicable for reassignment
                    Query params: companyEssReference (required), year (required), excludedEssAgreements (optional), agreementTypes (optional), wageFinalizationIds (optional), pageable (required)
                    """
                    url = service.BASE_PATH + '/v1/wage-calculations/company-reassignment'
                    query_params = {
                        'companyEssReference': company_ess_reference,
                        'year': year,
                        'excludedEssAgreements': excluded_ess_agreements,
                        'agreementTypes': agreement_types,
                        'wageFinalizationIds': wage_finalization_ids,
                        'pageable': pageable,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if company_ess_reference is None:
                        raise ValueError('Query parameter "companyEssReference" is required')
                    if year is None:
                        raise ValueError('Query parameter "year" is required')
                    if pageable is None:
                        raise ValueError('Query parameter "pageable" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class wage_finalizations:
                    @staticmethod
                    async def get_get_wage_finalizations_by_fiscal_year_and_company_ess_reference_applicable_for_reassignment(client, company_ess_reference, year, data=None) -> dict:
                        """
                        GET /v1/wage-calculations/company-reassignment/wage-finalizations
                        Summary: Get wage finalizations by fiscal year and company ess reference applicable for reassignment
                        Query params: companyEssReference (required), year (required)
                        """
                        url = service.BASE_PATH + '/v1/wage-calculations/company-reassignment/wage-finalizations'
                        query_params = {
                            'companyEssReference': company_ess_reference,
                            'year': year,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        if company_ess_reference is None:
                            raise ValueError('Query parameter "companyEssReference" is required')
                        if year is None:
                            raise ValueError('Query parameter "year" is required')
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class ess_agreements:
                    @staticmethod
                    async def get_get_ess_agreements_by_fiscal_year_and_company_ess_reference_applicable_for_reassignment(client, company_ess_reference, year, data=None) -> dict:
                        """
                        GET /v1/wage-calculations/company-reassignment/ess-agreements
                        Summary: Get ess agreements by fiscal year and company ess reference applicable for reassignment
                        Query params: companyEssReference (required), year (required)
                        """
                        url = service.BASE_PATH + '/v1/wage-calculations/company-reassignment/ess-agreements'
                        query_params = {
                            'companyEssReference': company_ess_reference,
                            'year': year,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        if company_ess_reference is None:
                            raise ValueError('Query parameter "companyEssReference" is required')
                        if year is None:
                            raise ValueError('Query parameter "year" is required')
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class wage_calculation_fiscal_impacts:
            class by_company_id:
                class by_fiscal_period:
                    class wage_calculations:
                        @staticmethod
                        async def get_get_wage_calculation_fiscal_impacts_by_fiscal_period_and_company_id(client, company_id, fiscal_period, pageable, data=None) -> dict:
                            """
                            GET /v1/wage-calculation-fiscal-impacts/{companyId}/{fiscalPeriod}/wage-calculations
                            Summary: Get wage calculation fiscal impacts by fiscal period and company id
                            Path params: companyId (required), fiscalPeriod (required)
                            Query params: pageable (required)
                            """
                            path_params = {
                                'companyId': company_id,
                                'fiscalPeriod': fiscal_period,
                            }
                            url = (service.BASE_PATH + '/v1/wage-calculation-fiscal-impacts/{companyId}/{fiscalPeriod}/wage-calculations').format(**path_params)
                            query_params = {
                                'pageable': pageable,
                            }
                            # Remove optional query params with None
                            query_params = {k: v for k, v in query_params.items() if v is not None} or None
                            if pageable is None:
                                raise ValueError('Query parameter "pageable" is required')
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

            class by_company_ess_reference:
                class wage_calculations:
                    @staticmethod
                    async def get_get_wage_calculation_fiscal_impacts_by_year__month_and_company_ess_reference(client, company_ess_reference, year, month, pageable, data=None) -> dict:
                        """
                        GET /v1/wage-calculation-fiscal-impacts/{companyEssReference}/wage-calculations
                        Summary: Get wage calculation fiscal impacts by year, month and company ess reference
                        Path params: companyEssReference (required)
                        Query params: year (required), month (required), pageable (required)
                        """
                        path_params = {
                            'companyEssReference': company_ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/wage-calculation-fiscal-impacts/{companyEssReference}/wage-calculations').format(**path_params)
                        query_params = {
                            'year': year,
                            'month': month,
                            'pageable': pageable,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        if year is None:
                            raise ValueError('Query parameter "year" is required')
                        if month is None:
                            raise ValueError('Query parameter "month" is required')
                        if pageable is None:
                            raise ValueError('Query parameter "pageable" is required')
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class fiscal_year_closure_dates:
            @staticmethod
            async def get_find_all_fiscal_year_closure_dates__optionally_filtered_by_company_ess_reference_and_or_fiscal_year(client, pageable, company_ess_reference=None, year=None, data=None) -> dict:
                """
                GET /v1/fiscal-year-closure-dates
                Summary: Find all fiscal year closure dates, optionally filtered by company ess reference and/or fiscal year
                Query params: companyEssReference (optional), year (optional), pageable (required)
                """
                url = service.BASE_PATH + '/v1/fiscal-year-closure-dates'
                query_params = {
                    'companyEssReference': company_ess_reference,
                    'year': year,
                    'pageable': pageable,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if pageable is None:
                    raise ValueError('Query parameter "pageable" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class company_fiscal_calculations_reassignments:
            @staticmethod
            async def get_find_all_company_fiscal_calculations_reassignments(client, pageable, data=None) -> dict:
                """
                GET /v1/company-fiscal-calculations-reassignments
                Summary: Find all company fiscal calculations reassignments
                Query params: pageable (required)
                """
                url = service.BASE_PATH + '/v1/company-fiscal-calculations-reassignments'
                query_params = {
                    'pageable': pageable,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if pageable is None:
                    raise ValueError('Query parameter "pageable" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

    class test_support:
        class events:
            @staticmethod
            async def post_add_a_new_event(client, data=None) -> dict:
                """
                POST /test-support/events
                Summary: Add a new event
                """
                url = service.BASE_PATH + '/test-support/events'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # "string"

            class public:
                @staticmethod
                async def get_get_all_public_events(client, data=None) -> dict:
                    """
                    GET /test-support/events/public
                    Summary: Get all public events
                    """
                    url = service.BASE_PATH + '/test-support/events/public'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class integration:
                @staticmethod
                async def get_get_all_integration_events(client, data=None) -> dict:
                    """
                    GET /test-support/events/integration
                    Summary: Get all integration events
                    """
                    url = service.BASE_PATH + '/test-support/events/integration'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class domainevents:
                @staticmethod
                async def get(client, event_type=None, max_amount_of_results=None, data=None) -> dict:
                    """
                    GET /test-support/events/domainevents
                    Query params: eventType (optional), maxAmountOfResults (optional)
                    """
                    url = service.BASE_PATH + '/test-support/events/domainevents'
                    query_params = {
                        'eventType': event_type,
                        'maxAmountOfResults': max_amount_of_results,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class wage_calculations:
            class by_id:
                @staticmethod
                async def get_get_wage_calculation_by_id(client, id, data=None) -> dict:
                    """
                    GET /test-support/wage-calculations/{id}
                    Summary: Get wage calculation by id
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/test-support/wage-calculations/{id}').format(**path_params)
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

        class gov_debt_codes:
            @staticmethod
            async def get_get_government_debt_codes(client, data=None) -> dict:
                """
                GET /test-support/gov-debt-codes
                Summary: Get government debt codes
                """
                url = service.BASE_PATH + '/test-support/gov-debt-codes'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class fiscal_configurations:
            @staticmethod
            async def get_get_fiscal_configuration(client, data=None) -> dict:
                """
                GET /test-support/fiscal-configurations
                Summary: Get fiscal configuration
                """
                url = service.BASE_PATH + '/test-support/fiscal-configurations'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class belcotax_declarations:
            class by_id:
                @staticmethod
                async def get_get__belcotax_declaration_by_id(client, id, data=None) -> dict:
                    """
                    GET /test-support/belcotax-declarations/{id}
                    Summary: Get Belcotax declaration by id
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/test-support/belcotax-declarations/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )
