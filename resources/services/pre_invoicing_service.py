class service:
    BASE_PATH = '/pre-invoicing-service'
    class test_support:
        class refinalize:
            class trigger:
                @staticmethod
                async def post(client, company_id, finalization_id, data=None) -> dict:
                    """
                    POST /test-support/refinalize/trigger
                    Query params: companyId (required), finalizationId (required)
                    """
                    url = service.BASE_PATH + '/test-support/refinalize/trigger'
                    query_params = {
                        'companyId': company_id,
                        'finalizationId': finalization_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if company_id is None:
                        raise ValueError('Query parameter "companyId" is required')
                    if finalization_id is None:
                        raise ValueError('Query parameter "finalizationId" is required')
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class public_events:
            class publish:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/public-events/publish
                    """
                    url = service.BASE_PATH + '/test-support/public-events/publish'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class list:
                @staticmethod
                async def get(client, max_amount_of_results=None, data=None) -> dict:
                    """
                    GET /test-support/public-events/list
                    Query params: maxAmountOfResults (optional)
                    """
                    url = service.BASE_PATH + '/test-support/public-events/list'
                    query_params = {
                        'maxAmountOfResults': max_amount_of_results,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class integration_events:
            class publish:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/integration-events/publish
                    """
                    url = service.BASE_PATH + '/test-support/integration-events/publish'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

    class refinalize:
        class trigger:
            @staticmethod
            async def post(client, company_id, finalization_id, data=None) -> dict:
                """
                POST /refinalize/trigger
                Query params: companyId (required), finalizationId (required)
                """
                url = service.BASE_PATH + '/refinalize/trigger'
                query_params = {
                    'companyId': company_id,
                    'finalizationId': finalization_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if company_id is None:
                    raise ValueError('Query parameter "companyId" is required')
                if finalization_id is None:
                    raise ValueError('Query parameter "finalizationId" is required')
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )

    class migration:
        class pre_invoice:
            class by_accounting_reference:
                class force_publish:
                    @staticmethod
                    async def post(client, accounting_reference, data=None) -> dict:
                        """
                        POST /migration/pre-invoice/{accountingReference}/force-publish
                        Path params: accountingReference (required)
                        """
                        path_params = {
                            'accountingReference': accounting_reference,
                        }
                        url = (service.BASE_PATH + '/migration/pre-invoice/{accountingReference}/force-publish').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

        class migrate_allocation_rules:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /migration/migrate-allocation-rules
                """
                url = service.BASE_PATH + '/migration/migrate-allocation-rules'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )

        class dry_run_rollback:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /migration/dry-run-rollback
                """
                url = service.BASE_PATH + '/migration/dry-run-rollback'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )

        class dry_run_migration:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /migration/dry-run-migration
                """
                url = service.BASE_PATH + '/migration/dry-run-migration'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )

        class dry_run_allocation_rules:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /migration/dry-run-allocation-rules
                """
                url = service.BASE_PATH + '/migration/dry-run-allocation-rules'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )

        class dmno:
            class by_dmno_reference:
                class force_publish:
                    @staticmethod
                    async def post(client, dmno_reference, data=None) -> dict:
                        """
                        POST /migration/dmno/{dmnoReference}/force-publish
                        Path params: dmnoReference (required)
                        """
                        path_params = {
                            'dmnoReference': dmno_reference,
                        }
                        url = (service.BASE_PATH + '/migration/dmno/{dmnoReference}/force-publish').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

        class bulk_rollback:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /migration/bulk-rollback
                """
                url = service.BASE_PATH + '/migration/bulk-rollback'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )

        class bulk_migration:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /migration/bulk-migration
                """
                url = service.BASE_PATH + '/migration/bulk-migration'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )

        class beware:
            class by_beware_reference:
                class force_publish:
                    @staticmethod
                    async def post(client, beware_reference, data=None) -> dict:
                        """
                        POST /migration/beware/{bewareReference}/force-publish
                        Path params: bewareReference (required)
                        """
                        path_params = {
                            'bewareReference': beware_reference,
                        }
                        url = (service.BASE_PATH + '/migration/beware/{bewareReference}/force-publish').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

        class pre_invoices:
            @staticmethod
            async def get(client, company_ess_reference, data=None) -> dict:
                """
                GET /migration/pre-invoices
                Query params: companyEssReference (required)
                """
                url = service.BASE_PATH + '/migration/pre-invoices'
                query_params = {
                    'companyEssReference': company_ess_reference,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if company_ess_reference is None:
                    raise ValueError('Query parameter "companyEssReference" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class migrate_all_empty_wage_calculations:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /migration/migrate-all-empty-wage-calculations
                """
                url = service.BASE_PATH + '/migration/migrate-all-empty-wage-calculations'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class full_dry_run_migration:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /migration/full-dry-run-migration
                """
                url = service.BASE_PATH + '/migration/full-dry-run-migration'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class companies:
            @staticmethod
            async def get(client, pageable, migration_name=None, not_migrated=None, data=None) -> dict:
                """
                GET /migration/companies
                Query params: migrationName (optional), not-migrated (optional), pageable (required)
                """
                url = service.BASE_PATH + '/migration/companies'
                query_params = {
                    'migrationName': migration_name,
                    'not-migrated': not_migrated,
                    'pageable': pageable,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if pageable is None:
                    raise ValueError('Query parameter "pageable" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )
