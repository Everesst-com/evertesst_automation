class service:
    BASE_PATH = '/vouchers-component'
    class v1:
        class vouchers:
            class sport_and_culture:
                class bundles:
                    @staticmethod
                    async def get_get_all_sport_and_culture_vouchers_bundles_of_last_365_days(client, pageable, data=None) -> dict:
                        """
                        GET /v1/vouchers/sport-and-culture/bundles
                        Summary: get all sport and culture vouchers bundles of last 365 days
                        Query params: pageable (required)
                        """
                        url = service.BASE_PATH + '/v1/vouchers/sport-and-culture/bundles'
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
                    async def post_make_sport_and_culture_voucher_bundles__one_bundle_per_provider_with_all_available_sport_and_culture_voucher_orders_(client, data=None) -> dict:
                        """
                        POST /v1/vouchers/sport-and-culture/bundles
                        Summary: Make sport and culture voucher bundles (one bundle per provider with all available sport and culture voucher orders)
                        """
                        url = service.BASE_PATH + '/v1/vouchers/sport-and-culture/bundles'
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

                    class send:
                        class by_provider:
                            @staticmethod
                            async def post_send_all_unsent_sport_and_culture_vouchers_bundles_for_a_certain_provider(client, provider, data=None) -> dict:
                                """
                                POST /v1/vouchers/sport-and-culture/bundles/send/{provider}
                                Summary: Send all unsent sport and culture vouchers bundles for a certain provider
                                Path params: provider (required)
                                """
                                path_params = {
                                    'provider': provider,
                                }
                                url = (service.BASE_PATH + '/v1/vouchers/sport-and-culture/bundles/send/{provider}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'POST', url, json=data, params=query_params,
                                )

                    class by_sport_and_culture_vouchers_bundle_id:
                        class content:
                            @staticmethod
                            async def get_get_content_of_sport_and_culture_vouchers_bundle(client, sport_and_culture_vouchers_bundle_id, data=None) -> dict:
                                """
                                GET /v1/vouchers/sport-and-culture/bundles/{sportAndCultureVouchersBundleId}/content
                                Summary: get content of sport and culture vouchers bundle
                                Path params: sportAndCultureVouchersBundleId (required)
                                """
                                path_params = {
                                    'sportAndCultureVouchersBundleId': sport_and_culture_vouchers_bundle_id,
                                }
                                url = (service.BASE_PATH + '/v1/vouchers/sport-and-culture/bundles/{sportAndCultureVouchersBundleId}/content').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

            class meal:
                class bundles:
                    @staticmethod
                    async def get_get_all_meal_vouchers_bundles_of_last_60_days(client, pageable, data=None) -> dict:
                        """
                        GET /v1/vouchers/meal/bundles
                        Summary: get all meal vouchers bundles of last 60 days
                        Query params: pageable (required)
                        """
                        url = service.BASE_PATH + '/v1/vouchers/meal/bundles'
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
                    async def post_make_meal_voucher_bundles__one_bundle_per_provider_with_all_available_meal_voucher_orders_(client, data=None) -> dict:
                        """
                        POST /v1/vouchers/meal/bundles
                        Summary: Make meal voucher bundles (one bundle per provider with all available meal voucher orders)
                        """
                        url = service.BASE_PATH + '/v1/vouchers/meal/bundles'
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

                    class send:
                        class by_provider:
                            @staticmethod
                            async def post_send_all_unsent_meal_vouchers_bundles_for_a_certain_provider(client, provider, data=None) -> dict:
                                """
                                POST /v1/vouchers/meal/bundles/send/{provider}
                                Summary: Send all unsent meal vouchers bundles for a certain provider
                                Path params: provider (required)
                                """
                                path_params = {
                                    'provider': provider,
                                }
                                url = (service.BASE_PATH + '/v1/vouchers/meal/bundles/send/{provider}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'POST', url, json=data, params=query_params,
                                )

                    class by_meal_vouchers_bundle_id:
                        class content:
                            @staticmethod
                            async def get_get_content_of_meal_vouchers_bundle(client, meal_vouchers_bundle_id, data=None) -> dict:
                                """
                                GET /v1/vouchers/meal/bundles/{mealVouchersBundleId}/content
                                Summary: get content of meal vouchers bundle
                                Path params: mealVouchersBundleId (required)
                                """
                                path_params = {
                                    'mealVouchersBundleId': meal_vouchers_bundle_id,
                                }
                                url = (service.BASE_PATH + '/v1/vouchers/meal/bundles/{mealVouchersBundleId}/content').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

            class gift:
                class bundles:
                    @staticmethod
                    async def get_get_all_gift_vouchers_bundles_of_last_365_days(client, pageable, data=None) -> dict:
                        """
                        GET /v1/vouchers/gift/bundles
                        Summary: get all gift vouchers bundles of last 365 days
                        Query params: pageable (required)
                        """
                        url = service.BASE_PATH + '/v1/vouchers/gift/bundles'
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
                    async def post_make_gift_voucher_bundles__one_bundle_per_provider_with_all_available_gift_voucher_orders_(client, data=None) -> dict:
                        """
                        POST /v1/vouchers/gift/bundles
                        Summary: Make gift voucher bundles (one bundle per provider with all available gift voucher orders)
                        """
                        url = service.BASE_PATH + '/v1/vouchers/gift/bundles'
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

                    class send:
                        class by_provider:
                            @staticmethod
                            async def post_send_all_unsent_gift_vouchers_bundles_for_a_certain_provider(client, provider, data=None) -> dict:
                                """
                                POST /v1/vouchers/gift/bundles/send/{provider}
                                Summary: Send all unsent gift vouchers bundles for a certain provider
                                Path params: provider (required)
                                """
                                path_params = {
                                    'provider': provider,
                                }
                                url = (service.BASE_PATH + '/v1/vouchers/gift/bundles/send/{provider}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'POST', url, json=data, params=query_params,
                                )

                    class by_gift_vouchers_bundle_id:
                        class content:
                            @staticmethod
                            async def get_get_content_of_gift_vouchers_bundle(client, gift_vouchers_bundle_id, data=None) -> dict:
                                """
                                GET /v1/vouchers/gift/bundles/{giftVouchersBundleId}/content
                                Summary: get content of gift vouchers bundle
                                Path params: giftVouchersBundleId (required)
                                """
                                path_params = {
                                    'giftVouchersBundleId': gift_vouchers_bundle_id,
                                }
                                url = (service.BASE_PATH + '/v1/vouchers/gift/bundles/{giftVouchersBundleId}/content').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

            class eco:
                class bundles:
                    @staticmethod
                    async def get_get_all_eco_vouchers_bundles_of_last_365_days(client, pageable, data=None) -> dict:
                        """
                        GET /v1/vouchers/eco/bundles
                        Summary: get all eco vouchers bundles of last 365 days
                        Query params: pageable (required)
                        """
                        url = service.BASE_PATH + '/v1/vouchers/eco/bundles'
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
                    async def post_make_eco_voucher_bundles__one_bundle_per_provider_with_all_available_eco_voucher_orders_(client, data=None) -> dict:
                        """
                        POST /v1/vouchers/eco/bundles
                        Summary: Make eco voucher bundles (one bundle per provider with all available eco voucher orders)
                        """
                        url = service.BASE_PATH + '/v1/vouchers/eco/bundles'
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

                    class send:
                        class by_provider:
                            @staticmethod
                            async def post_send_all_unsent_eco_vouchers_bundles_for_a_certain_provider(client, provider, data=None) -> dict:
                                """
                                POST /v1/vouchers/eco/bundles/send/{provider}
                                Summary: Send all unsent eco vouchers bundles for a certain provider
                                Path params: provider (required)
                                """
                                path_params = {
                                    'provider': provider,
                                }
                                url = (service.BASE_PATH + '/v1/vouchers/eco/bundles/send/{provider}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'POST', url, json=data, params=query_params,
                                )

                    class by_eco_vouchers_bundle_id:
                        class content:
                            @staticmethod
                            async def get_get_content_of_eco_vouchers_bundle(client, eco_vouchers_bundle_id, data=None) -> dict:
                                """
                                GET /v1/vouchers/eco/bundles/{ecoVouchersBundleId}/content
                                Summary: get content of eco vouchers bundle
                                Path params: ecoVouchersBundleId (required)
                                """
                                path_params = {
                                    'ecoVouchersBundleId': eco_vouchers_bundle_id,
                                }
                                url = (service.BASE_PATH + '/v1/vouchers/eco/bundles/{ecoVouchersBundleId}/content').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

            class consumption:
                class bundles:
                    @staticmethod
                    async def get_get_all_consumption_vouchers_bundles_of_last_365_days(client, pageable, data=None) -> dict:
                        """
                        GET /v1/vouchers/consumption/bundles
                        Summary: get all consumption vouchers bundles of last 365 days
                        Query params: pageable (required)
                        """
                        url = service.BASE_PATH + '/v1/vouchers/consumption/bundles'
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
                    async def post_make_consumption_voucher_bundles__one_bundle_per_provider_with_all_available_consumption_voucher_orders_(client, data=None) -> dict:
                        """
                        POST /v1/vouchers/consumption/bundles
                        Summary: Make consumption voucher bundles (one bundle per provider with all available consumption voucher orders)
                        """
                        url = service.BASE_PATH + '/v1/vouchers/consumption/bundles'
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

                    class send:
                        class by_provider:
                            @staticmethod
                            async def post_send_all_unsent_consumption_vouchers_bundles_for_a_certain_provider(client, provider, data=None) -> dict:
                                """
                                POST /v1/vouchers/consumption/bundles/send/{provider}
                                Summary: Send all unsent consumption vouchers bundles for a certain provider
                                Path params: provider (required)
                                """
                                path_params = {
                                    'provider': provider,
                                }
                                url = (service.BASE_PATH + '/v1/vouchers/consumption/bundles/send/{provider}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'POST', url, json=data, params=query_params,
                                )

                    class by_consumption_vouchers_bundle_id:
                        class content:
                            @staticmethod
                            async def get_get_content_of_consumption_vouchers_bundle(client, consumption_vouchers_bundle_id, data=None) -> dict:
                                """
                                GET /v1/vouchers/consumption/bundles/{consumptionVouchersBundleId}/content
                                Summary: get content of consumption vouchers bundle
                                Path params: consumptionVouchersBundleId (required)
                                """
                                path_params = {
                                    'consumptionVouchersBundleId': consumption_vouchers_bundle_id,
                                }
                                url = (service.BASE_PATH + '/v1/vouchers/consumption/bundles/{consumptionVouchersBundleId}/content').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

    class test_support:
        class vouchers:
            class meal:
                class meal_vouchers_to_order:
                    @staticmethod
                    async def get_retrieve_all_company_meal_vouchers_to_order(client, max_amount_of_results=None, data=None) -> dict:
                        """
                        GET /test-support/vouchers/meal/meal-vouchers-to-order
                        Summary: Retrieve all company meal vouchers to order
                        Query params: maxAmountOfResults (optional)
                        """
                        url = service.BASE_PATH + '/test-support/vouchers/meal/meal-vouchers-to-order'
                        query_params = {
                            'maxAmountOfResults': max_amount_of_results,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class company_meal_voucher_orders:
                    @staticmethod
                    async def get_retrieve_all_company_meal_voucher_orders(client, max_amount_of_results=None, data=None) -> dict:
                        """
                        GET /test-support/vouchers/meal/company-meal-voucher-orders
                        Summary: Retrieve all company meal voucher orders
                        Query params: maxAmountOfResults (optional)
                        """
                        url = service.BASE_PATH + '/test-support/vouchers/meal/company-meal-voucher-orders'
                        query_params = {
                            'maxAmountOfResults': max_amount_of_results,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class eco:
                class eco_vouchers_to_order:
                    @staticmethod
                    async def get_retrieve_all_company_eco_vouchers_to_order(client, max_amount_of_results=None, data=None) -> dict:
                        """
                        GET /test-support/vouchers/eco/eco-vouchers-to-order
                        Summary: Retrieve all company eco vouchers to order
                        Query params: maxAmountOfResults (optional)
                        """
                        url = service.BASE_PATH + '/test-support/vouchers/eco/eco-vouchers-to-order'
                        query_params = {
                            'maxAmountOfResults': max_amount_of_results,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class company_eco_voucher_orders:
                    @staticmethod
                    async def get_retrieve_all_company_eco_voucher_orders(client, max_amount_of_results=None, data=None) -> dict:
                        """
                        GET /test-support/vouchers/eco/company-eco-voucher-orders
                        Summary: Retrieve all company eco voucher orders
                        Query params: maxAmountOfResults (optional)
                        """
                        url = service.BASE_PATH + '/test-support/vouchers/eco/company-eco-voucher-orders'
                        query_params = {
                            'maxAmountOfResults': max_amount_of_results,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class sftp:
            class by_provider:
                @staticmethod
                async def get_get_all_meal_voucher_filenames(client, provider, data=None) -> dict:
                    """
                    GET /test-support/sftp/{provider}
                    Summary: get all meal voucher filenames
                    Path params: provider (required)
                    """
                    path_params = {
                        'provider': provider,
                    }
                    url = (service.BASE_PATH + '/test-support/sftp/{provider}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class by_file_name:
                    @staticmethod
                    async def get_get_xml_by_file_name(client, provider, file_name, data=None) -> dict:
                        """
                        GET /test-support/sftp/{provider}/{fileName}
                        Summary: get xml by fileName
                        Path params: provider (required), fileName (required)
                        """
                        path_params = {
                            'provider': provider,
                            'fileName': file_name,
                        }
                        url = (service.BASE_PATH + '/test-support/sftp/{provider}/{fileName}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )
