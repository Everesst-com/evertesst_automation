class service:
    BASE_PATH = '/performances-component'
    class test_support:
        class vacation_credit_factor:
            class structural:
                class vacation_right:
                    @staticmethod
                    async def post(client, data=None) -> dict:
                        """
                        POST /test-support/vacation-credit-factor/structural/vacation-right
                        """
                        url = service.BASE_PATH + '/test-support/vacation-credit-factor/structural/vacation-right'
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "employeeAgreementId": "string",
                        #     "calculationDate": "string",
                        #     "currentCompanyVacationCreditYearCertificates": [
                        #         {
                        #             "certificateId": "string",
                        #             "natureOfWork": "string",
                        #             "period": {
                        #                 "startDate": "string",
                        #                 "endDate": "string"
                        #             },
                        #             "subperiods": [
                        #                 {
                        #                     "period": null,
                        #                     "employmentFraction": {
                        #                         "numerator": 0.0,
                        #                         "denominator": 0.0
                        #                     },
                        #                     "nonAssimilatedHours": 0.0,
                        #                     "youthAndSeniorVacationHours": 0.0
                        #                 }
                        #             ]
                        #         }
                        #     ]
                        # }

                class vacation_pay:
                    @staticmethod
                    async def post(client, data=None) -> dict:
                        """
                        POST /test-support/vacation-credit-factor/structural/vacation-pay
                        """
                        url = service.BASE_PATH + '/test-support/vacation-credit-factor/structural/vacation-pay'
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "employeeAgreementId": "string",
                        #     "calculationDate": "string",
                        #     "currentCompanyVacationCreditYearCertificates": [
                        #         {
                        #             "certificateId": "string",
                        #             "natureOfWork": "string",
                        #             "period": {
                        #                 "startDate": "string",
                        #                 "endDate": "string"
                        #             },
                        #             "subperiods": [
                        #                 {
                        #                     "period": null,
                        #                     "employmentFraction": {
                        #                         "numerator": 0.0,
                        #                         "denominator": 0.0
                        #                     },
                        #                     "nonAssimilatedHours": 0.0,
                        #                     "youthAndSeniorVacationHours": 0.0
                        #                 }
                        #             ]
                        #         }
                        #     ]
                        # }

            class occasional:
                class vacation_right:
                    @staticmethod
                    async def post(client, data=None) -> dict:
                        """
                        POST /test-support/vacation-credit-factor/occasional/vacation-right
                        """
                        url = service.BASE_PATH + '/test-support/vacation-credit-factor/occasional/vacation-right'
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "employeeAgreementId": "string",
                        #     "calculationDate": "string"
                        # }

        class vacation_balance_factor:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /test-support/vacation-balance-factor
                """
                url = service.BASE_PATH + '/test-support/vacation-balance-factor'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "employeeId": "string",
                #     "requestDate": "string",
                #     "certificatePeriods": [
                #         {
                #             "startDate": "string",
                #             "endDate": "string"
                #         }
                #     ]
                # }

        class rollout:
            class days:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/rollout/days
                    """
                    url = service.BASE_PATH + '/test-support/rollout/days'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "employeeAgreementId": "string",
                    #     "rolloutStartDate": "string",
                    #     "rolloutEndDate": "string",
                    #     "workScheduleValidOnDate": "string"
                    # }

        class prioritized_days:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /test-support/prioritized-days
                """
                url = service.BASE_PATH + '/test-support/prioritized-days'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "employeeAgreementId": "string",
                #     "prioritizationStartDate": "string",
                #     "prioritizationEndDate": "string"
                # }

        class external_events:
            class publish:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/external-events/publish
                    """
                    url = service.BASE_PATH + '/test-support/external-events/publish'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # "string"

        class yearcalendars:
            @staticmethod
            async def get(client, employee_agreement_id, data=None) -> dict:
                """
                GET /test-support/yearcalendars
                Query params: employeeAgreementId (required)
                """
                url = service.BASE_PATH + '/test-support/yearcalendars'
                query_params = {
                    'employeeAgreementId': employee_agreement_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if employee_agreement_id is None:
                    raise ValueError('Query parameter "employeeAgreementId" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class calendars:
            @staticmethod
            async def get(client, employee_agreement_id, data=None) -> dict:
                """
                GET /test-support/calendars
                Query params: employeeAgreementId (required)
                """
                url = service.BASE_PATH + '/test-support/calendars'
                query_params = {
                    'employeeAgreementId': employee_agreement_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if employee_agreement_id is None:
                    raise ValueError('Query parameter "employeeAgreementId" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class vacation_year_balance:
            @staticmethod
            async def get(client, employee_id, vacation_year, data=None) -> dict:
                """
                GET /test-support/vacation-year-balance
                Query params: employeeId (required), vacationYear (required)
                """
                url = service.BASE_PATH + '/test-support/vacation-year-balance'
                query_params = {
                    'employeeId': employee_id,
                    'vacationYear': vacation_year,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if employee_id is None:
                    raise ValueError('Query parameter "employeeId" is required')
                if vacation_year is None:
                    raise ValueError('Query parameter "vacationYear" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class vacation_balance:
            @staticmethod
            async def get(client, employee_agreement_id, request_date, data=None) -> dict:
                """
                GET /test-support/vacation-balance
                Query params: employeeAgreementId (required), requestDate (required)
                """
                url = service.BASE_PATH + '/test-support/vacation-balance'
                query_params = {
                    'employeeAgreementId': employee_agreement_id,
                    'requestDate': request_date,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if employee_agreement_id is None:
                    raise ValueError('Query parameter "employeeAgreementId" is required')
                if request_date is None:
                    raise ValueError('Query parameter "requestDate" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class transferred_legal_vacation_force_majeure_balance:
            @staticmethod
            async def get(client, employee_agreement_id, request_date, data=None) -> dict:
                """
                GET /test-support/transferred-legal-vacation-force-majeure-balance
                Query params: employeeAgreementId (required), requestDate (required)
                """
                url = service.BASE_PATH + '/test-support/transferred-legal-vacation-force-majeure-balance'
                query_params = {
                    'employeeAgreementId': employee_agreement_id,
                    'requestDate': request_date,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if employee_agreement_id is None:
                    raise ValueError('Query parameter "employeeAgreementId" is required')
                if request_date is None:
                    raise ValueError('Query parameter "requestDate" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class source_determination:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/source-determination
                """
                url = service.BASE_PATH + '/test-support/source-determination'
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

        class employments:
            @staticmethod
            async def get(client, employment_id_param, data=None) -> dict:
                """
                GET /test-support/employments
                Query params: employmentIdParam (required)
                """
                url = service.BASE_PATH + '/test-support/employments'
                query_params = {
                    'employmentIdParam': employment_id_param,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if employment_id_param is None:
                    raise ValueError('Query parameter "employmentIdParam" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class code_prioritization:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/code-prioritization
                """
                url = service.BASE_PATH + '/test-support/code-prioritization'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class class_prioritization:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/class-prioritization
                """
                url = service.BASE_PATH + '/test-support/class-prioritization'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )
