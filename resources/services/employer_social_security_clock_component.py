class service:
    BASE_PATH = '/employer-social-security-clock-component'
    class clock:
        class years:
            class subtract:
                @staticmethod
                async def post_hey__everesst__put_your_clock_x_number_of_years_in_the_past_(client, years_in_the_past, data=None) -> dict:
                    """
                    POST /clock/years/subtract
                    Summary: Hey Everesst, put your clock x number of years in the past.
                    Query params: yearsInThePast (required)
                    """
                    url = service.BASE_PATH + '/clock/years/subtract'
                    query_params = {
                        'yearsInThePast': years_in_the_past,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if years_in_the_past is None:
                        raise ValueError('Query parameter "yearsInThePast" is required')
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class add:
                @staticmethod
                async def post_hey__everesst__put_your_clock_x_number_of_years_in_the_future_(client, years_in_the_future, data=None) -> dict:
                    """
                    POST /clock/years/add
                    Summary: Hey Everesst, put your clock x number of years in the future.
                    Query params: yearsInTheFuture (required)
                    """
                    url = service.BASE_PATH + '/clock/years/add'
                    query_params = {
                        'yearsInTheFuture': years_in_the_future,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if years_in_the_future is None:
                        raise ValueError('Query parameter "yearsInTheFuture" is required')
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class reset:
            @staticmethod
            async def post_hey__everesst__reset_your_time_(client, data=None) -> dict:
                """
                POST /clock/reset
                Summary: Hey Everesst, reset your time!
                """
                url = service.BASE_PATH + '/clock/reset'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )

        class months:
            class subtract:
                @staticmethod
                async def post_hey__everesst__put_your_clock_x_number_of_months_in_the_past_(client, months_in_the_past, data=None) -> dict:
                    """
                    POST /clock/months/subtract
                    Summary: Hey Everesst, put your clock x number of months in the past.
                    Query params: monthsInThePast (required)
                    """
                    url = service.BASE_PATH + '/clock/months/subtract'
                    query_params = {
                        'monthsInThePast': months_in_the_past,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if months_in_the_past is None:
                        raise ValueError('Query parameter "monthsInThePast" is required')
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class add:
                @staticmethod
                async def post_hey__everesst__put_your_clock_x_number_of_months_in_the_future_(client, months_in_the_future, data=None) -> dict:
                    """
                    POST /clock/months/add
                    Summary: Hey Everesst, put your clock x number of months in the future.
                    Query params: monthsInTheFuture (required)
                    """
                    url = service.BASE_PATH + '/clock/months/add'
                    query_params = {
                        'monthsInTheFuture': months_in_the_future,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if months_in_the_future is None:
                        raise ValueError('Query parameter "monthsInTheFuture" is required')
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class days:
            class subtract:
                @staticmethod
                async def post_hey__everesst__put_your_clock_x_number_of_days_in_the_past_(client, days_in_the_past, data=None) -> dict:
                    """
                    POST /clock/days/subtract
                    Summary: Hey Everesst, put your clock x number of days in the past.
                    Query params: daysInThePast (required)
                    """
                    url = service.BASE_PATH + '/clock/days/subtract'
                    query_params = {
                        'daysInThePast': days_in_the_past,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if days_in_the_past is None:
                        raise ValueError('Query parameter "daysInThePast" is required')
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class add:
                @staticmethod
                async def post_hey__everesst__put_your_clock_x_number_of_days_in_the_future_(client, days_in_the_future, data=None) -> dict:
                    """
                    POST /clock/days/add
                    Summary: Hey Everesst, put your clock x number of days in the future.
                    Query params: daysInTheFuture (required)
                    """
                    url = service.BASE_PATH + '/clock/days/add'
                    query_params = {
                        'daysInTheFuture': days_in_the_future,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if days_in_the_future is None:
                        raise ValueError('Query parameter "daysInTheFuture" is required')
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        @staticmethod
        async def get_hey__everesst__what_s_your_current_time_(client, data=None) -> dict:
            """
            GET /clock
            Summary: Hey Everesst, what's your current time?
            """
            url = service.BASE_PATH + '/clock'
            query_params = None
            return await client.request(
                'GET', url, json=data, params=query_params,
            )
