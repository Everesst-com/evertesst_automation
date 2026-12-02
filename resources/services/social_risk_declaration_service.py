class service:
    BASE_PATH = '/social-risk-declaration-service'
    class v1:
        class zima001:
            class by_declaration_to_link_id:
                class link_invalid_zima001s:
                    @staticmethod
                    async def post(client, declaration_to_link_id, data=None) -> dict:
                        """
                        POST /v1/zima001/{declarationToLinkId}/link-invalid-zima001s
                        Path params: declarationToLinkId (required)
                        """
                        path_params = {
                            'declarationToLinkId': declaration_to_link_id,
                        }
                        url = (service.BASE_PATH + '/v1/zima001/{declarationToLinkId}/link-invalid-zima001s').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "invalidZima001Ids": [
                        #         "string"
                        #     ]
                        # }

            @staticmethod
            async def patch(client, data=None) -> dict:
                """
                PATCH /v1/zima001
                """
                url = service.BASE_PATH + '/v1/zima001'
                query_params = None
                return await client.request(
                    'PATCH', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "id": "string",
                #     "declarationBaseData": {
                #         "officialLanguage": "string",
                #         "trusteeship": true
                #     },
                #     "workerRecords": [
                #         {
                #             "workerRecordId": "string",
                #             "workerCode": "string",
                #             "employerClassCode": "string",
                #             "firstDayOfQuarter": "string",
                #             "lastDayOfQuarter": "string",
                #             "occupations": [
                #                 {
                #                     "occupationId": "string",
                #                     "employmentId": "string",
                #                     "apprenticeship": true,
                #                     "contractType": "string",
                #                     "employmentFraction": {
                #                         "numerator": 0.0,
                #                         "denominator": 0.0
                #                     },
                #                     "essAgreement": "string",
                #                     "jointCommissionNbr": "string",
                #                     "period": {
                #                         "startDate": "string",
                #                         "endDate": "string"
                #                     },
                #                     "remunerationMethod": 0,
                #                     "retired": true,
                #                     "severancePayment": {
                #                         "startDate": "string",
                #                         "endDate": "string",
                #                         "remuneration": 0.0
                #                     },
                #                     "workerStatus": "string",
                #                     "workingDaysSystem": 0.0,
                #                     "calculBaseRefPeriod": {
                #                         "startDate": "string",
                #                         "endDate": "string",
                #                         "exceptRemunMethodCalculBase": {
                #                             "remunerationBasisAmount": 0.0,
                #                             "assimilatedNumberOfDays": 0.0
                #                         },
                #                         "childsitterCalculBase": {
                #                             "assimilatedNumberOfHours": 0.0
                #                         }
                #                     },
                #                     "daysJustification": 0,
                #                     "localUnitId": "string",
                #                     "positionCode": 0,
                #                     "referencePeriod": {
                #                         "refStartingDate": "string",
                #                         "refEndingDate": "string",
                #                         "lastWorkingDate": "string",
                #                         "natureOfDayList": [
                #                             {
                #                                 "start": "string",
                #                                 "title": "string"
                #                             }
                #                         ]
                #                     },
                #                     "reorganisationMeasure": "string",
                #                     "theoreticalWage": {
                #                         "calculationBaseAllowance": {
                #                             "remunerationTimeUnit": "string",
                #                             "remunerationBasisAmount": 0.0,
                #                             "stableOccupationIndicator": true
                #                         },
                #                         "partTimeCalculBase": {
                #                             "remunerationTimeUnit": "string",
                #                             "partTimeGrossSalary": 0.0
                #                         },
                #                         "natureAdvantage": {
                #                             "dayAmount": 0.0,
                #                             "startingDate": "string"
                #                         },
                #                         "horecaSupplHoursCalculBase": {
                #                             "remunerationTimeUnit": "string",
                #                             "amount": 0.0,
                #                             "period": null
                #                         },
                #                         "nonHorecaSupplHoursCalculBase": null,
                #                         "exceptSituationCalculBase": {
                #                             "workingDaysSystem": 0.0,
                #                             "meanWorkingHours": 0.0
                #                         }
                #                     }
                #                 }
                #             ]
                #         }
                #     ],
                #     "comment": "string"
                # }

            class invalid:
                class by_declaration_to_link_id:
                    @staticmethod
                    async def get(client, declaration_to_link_id, data=None) -> dict:
                        """
                        GET /v1/zima001/invalid/{declarationToLinkId}
                        Path params: declarationToLinkId (required)
                        """
                        path_params = {
                            'declarationToLinkId': declaration_to_link_id,
                        }
                        url = (service.BASE_PATH + '/v1/zima001/invalid/{declarationToLinkId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class xsd_configurations:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /v1/xsd-configurations
                """
                url = service.BASE_PATH + '/v1/xsd-configurations'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/xsd-configurations
                """
                url = service.BASE_PATH + '/v1/xsd-configurations'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "version": 20231,
                #     "startDate": "2023-01-01"
                # }

            class by_date:
                @staticmethod
                async def get(client, date, data=None) -> dict:
                    """
                    GET /v1/xsd-configurations/{date}
                    Path params: date (required)
                    """
                    path_params = {
                        'date': date,
                    }
                    url = (service.BASE_PATH + '/v1/xsd-configurations/{date}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class wech010:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/wech010
                """
                url = service.BASE_PATH + '/v1/wech010'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "companyEssReference": "COMPANY_FEGEKA",
                #     "ssin": 93051822361,
                #     "revisionStartPeriod": "2010-01",
                #     "revisionEndPeriod": "2010-05"
                # }

            @staticmethod
            async def patch(client, data=None) -> dict:
                """
                PATCH /v1/wech010
                """
                url = service.BASE_PATH + '/v1/wech010'
                query_params = None
                return await client.request(
                    'PATCH', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "id": "b2352915-55e8-4b45-a838-3fbb87d83530",
                #     "declarationBaseData": {
                #         "trusteeship": true,
                #         "officialLanguage": "DUTCH"
                #     },
                #     "workerRecord": {
                #         "employerClassCode": "string",
                #         "workerCode": "string",
                #         "occupation": {
                #             "startDate": "string",
                #             "endDate": "string",
                #             "occupationalEmploymentFraction": {
                #                 "numerator": 0.0,
                #                 "denominator": 0.0
                #             },
                #             "agreementDetails": {
                #                 "jointCommissionNbr": 200,
                #                 "workingDaysSystem": 5.0,
                #                 "contractType": "PART_TIME",
                #                 "workerStatus": "T",
                #                 "remunerationMethod": "COMMISSION",
                #                 "apprenticeship": 0,
                #                 "occupationInterrupted": "OCCUPATION_WITH_SAME_Q_FOR_FULL_MONTH",
                #                 "workScheduleCode": 99,
                #                 "progressiveReturnToWorkNumerator": 0.0
                #             },
                #             "theoreticalWage": {
                #                 "baseAllowance": {
                #                     "timeUnit": "MONTH",
                #                     "amount": 2000
                #                 }
                #             },
                #             "referencePeriod": {
                #                 "startDate": "string",
                #                 "endDate": "string",
                #                 "exactWage": 0.0,
                #                 "calendarFields": [
                #                     {
                #                         "date": "string",
                #                         "firstCalendarEntry": {
                #                             "amount": 0.0,
                #                             "code": "string"
                #                         },
                #                         "secondCalendarEntry": null
                #                     }
                #                 ]
                #             },
                #             "specificDeclarationDetails": {
                #                 "holidayCode": 12,
                #                 "holidayHours": 30.0
                #             }
                #         }
                #     },
                #     "comment": "An edited comment"
                # }

        class wech008:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/wech008
                """
                url = service.BASE_PATH + '/v1/wech008'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "companyEssReference": "COMPANY_FEGEKA",
                #     "ssin": 93051822361,
                #     "revisionStartPeriod": "2010-01",
                #     "revisionEndPeriod": "2010-05"
                # }

            @staticmethod
            async def patch(client, data=None) -> dict:
                """
                PATCH /v1/wech008
                """
                url = service.BASE_PATH + '/v1/wech008'
                query_params = None
                return await client.request(
                    'PATCH', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "id": "b2352915-55e8-4b45-a838-3fbb87d83530",
                #     "declarationBaseData": {
                #         "trusteeship": true,
                #         "officialLanguage": "DUTCH"
                #     },
                #     "workerRecord": {
                #         "employerClassCode": "string",
                #         "workerCode": "string",
                #         "occupation": {
                #             "startDate": "string",
                #             "endDate": "string",
                #             "occupationalEmploymentFraction": {
                #                 "numerator": 0.0,
                #                 "denominator": 0.0
                #             },
                #             "agreementDetails": {
                #                 "jointCommissionNbr": 200,
                #                 "workingDaysSystem": 5.0,
                #                 "contractType": "PART_TIME",
                #                 "workerStatus": "T",
                #                 "remunerationMethod": "COMMISSION",
                #                 "apprenticeship": 0,
                #                 "occupationInterrupted": "OCCUPATION_WITH_SAME_Q_FOR_FULL_MONTH",
                #                 "workScheduleCode": 99
                #             },
                #             "theoreticalWage": {
                #                 "baseAllowance": {
                #                     "timeUnit": "MONTH",
                #                     "amount": 2000
                #                 }
                #             },
                #             "referencePeriod": {
                #                 "startDate": "string",
                #                 "endDate": "string",
                #                 "exactWage": 0.0,
                #                 "calendarFields": [
                #                     {
                #                         "date": "string",
                #                         "firstCalendarEntry": {
                #                             "amount": 0.0,
                #                             "code": "string"
                #                         },
                #                         "secondCalendarEntry": null
                #                     }
                #                 ]
                #             },
                #             "specificDeclarationDetails": {
                #                 "workAccidentIndicator": true,
                #                 "uninterruptedOccupationStartDate": "string",
                #                 "numberOfHoursWageDue": 0.0,
                #                 "workAllowanceAmount": 0.0
                #             }
                #         }
                #     },
                #     "comment": "An updated comment"
                # }

        class wech006:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/wech006
                """
                url = service.BASE_PATH + '/v1/wech006'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "companyEssReference": "COMPANY_FEGEKA",
                #     "ssin": 93051822361,
                #     "revisionStartPeriod": "2010-01",
                #     "revisionEndPeriod": "2010-05"
                # }

            @staticmethod
            async def patch(client, data=None) -> dict:
                """
                PATCH /v1/wech006
                """
                url = service.BASE_PATH + '/v1/wech006'
                query_params = None
                return await client.request(
                    'PATCH', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "id": "b2352915-55e8-4b45-a838-3fbb87d83530",
                #     "declarationBaseData": {
                #         "trusteeship": true,
                #         "officialLanguage": "DUTCH"
                #     },
                #     "workerRecord": {
                #         "employerClassCode": "string",
                #         "workerCode": "string",
                #         "occupation": {
                #             "startDate": "string",
                #             "endDate": "string",
                #             "occupationalEmploymentFraction": {
                #                 "numerator": 0.0,
                #                 "denominator": 0.0
                #             },
                #             "agreementDetails": {
                #                 "jointCommissionNbr": 200,
                #                 "workingDaysSystem": 5.0,
                #                 "contractType": "PART_TIME",
                #                 "workerStatus": "T",
                #                 "remunerationMethod": "COMMISSION",
                #                 "apprenticeship": 0,
                #                 "occupationInterrupted": "OCCUPATION_WITH_SAME_Q_FOR_FULL_MONTH",
                #                 "workScheduleCode": 99
                #             },
                #             "theoreticalWage": {
                #                 "baseAllowance": {
                #                     "timeUnit": "MONTH",
                #                     "amount": 2000
                #                 }
                #             },
                #             "referencePeriod": {
                #                 "startDate": "string",
                #                 "endDate": "string",
                #                 "exactWage": 0.0,
                #                 "calendarFields": [
                #                     {
                #                         "date": "string",
                #                         "firstCalendarEntry": {
                #                             "amount": 0.0,
                #                             "code": "string"
                #                         },
                #                         "secondCalendarEntry": null
                #                     }
                #                 ]
                #             },
                #             "specificDeclarationDetails": {
                #                 "occupationRefused": true,
                #                 "holidaySectorIndicator": "string"
                #             }
                #         }
                #     },
                #     "comment": "An updated comment"
                # }

        class wech005:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/wech005
                """
                url = service.BASE_PATH + '/v1/wech005'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "companyEssReference": "COMPANY_FEGEKA",
                #     "ssin": 93051822361,
                #     "revisionStartPeriod": "2010-01",
                #     "revisionEndPeriod": "2010-05"
                # }

            @staticmethod
            async def patch(client, data=None) -> dict:
                """
                PATCH /v1/wech005
                """
                url = service.BASE_PATH + '/v1/wech005'
                query_params = None
                return await client.request(
                    'PATCH', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "id": "b2352915-55e8-4b45-a838-3fbb87d83530",
                #     "declarationBaseData": {
                #         "trusteeship": true,
                #         "officialLanguage": "DUTCH"
                #     },
                #     "workerRecord": {
                #         "employerClassCode": "string",
                #         "workerCode": "string",
                #         "occupation": {
                #             "startDate": "string",
                #             "endDate": "string",
                #             "occupationalEmploymentFraction": {
                #                 "numerator": 0.0,
                #                 "denominator": 0.0
                #             },
                #             "agreementDetails": {
                #                 "jointCommissionNbr": 200,
                #                 "workingDaysSystem": 5.0,
                #                 "contractType": "PART_TIME",
                #                 "workerStatus": "T",
                #                 "remunerationMethod": "COMMISSION",
                #                 "apprenticeship": 0,
                #                 "occupationInterrupted": "OCCUPATION_WITH_SAME_Q_FOR_FULL_MONTH",
                #                 "workScheduleCode": 99,
                #                 "progressiveReturnToWorkNumerator": 0.0
                #             },
                #             "theoreticalWage": {
                #                 "baseAllowance": {
                #                     "timeUnit": "MONTH",
                #                     "amount": 2000
                #                 }
                #             },
                #             "referencePeriod": {
                #                 "startDate": "string",
                #                 "endDate": "string",
                #                 "exactWage": 0.0,
                #                 "calendarFields": [
                #                     {
                #                         "date": "string",
                #                         "firstCalendarEntry": {
                #                             "amount": 0.0,
                #                             "code": "string"
                #                         },
                #                         "secondCalendarEntry": null
                #                     }
                #                 ]
                #             },
                #             "specificDeclarationDetails": {
                #                 "clientCompanyNumber": "string",
                #                 "reason": "string",
                #                 "daysNotEntitledToCompensation": [
                #                     {
                #                         "publicHolidayIndicator": "string",
                #                         "publicHolidayReplacementDay": "string"
                #                     }
                #                 ],
                #                 "winterFormations": [
                #                     {
                #                         "startDate": "string",
                #                         "endDate": "string"
                #                     }
                #                 ],
                #                 "closingPeriods": [
                #                     null
                #                 ],
                #                 "departments": [
                #                     {
                #                         "name": "string",
                #                         "receptionNumber": "string"
                #                     }
                #                 ]
                #             }
                #         }
                #     },
                #     "comment": "An updated comment"
                # }

        class web_declaration:
            @staticmethod
            async def get(client, ssin=None, scenario_subrisks=None, page=None, size=None, data=None) -> dict:
                """
                GET /v1/web-declaration
                Query params: ssin (optional), scenarioSubrisks (optional), page (optional), size (optional)
                """
                url = service.BASE_PATH + '/v1/web-declaration'
                query_params = {
                    'ssin': ssin,
                    'scenarioSubrisks': scenario_subrisks,
                    'page': page,
                    'size': size,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/web-declaration
                """
                url = service.BASE_PATH + '/v1/web-declaration'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "companyEssReference": "COMPANY_ESS_REF",
                #     "ssin": 93051822361,
                #     "startDate": "2010-01-10",
                #     "scenario": "WECH006",
                #     "subRisk": "001"
                # }

            class follow_up:
                @staticmethod
                async def patch(client, data=None) -> dict:
                    """
                    PATCH /v1/web-declaration/follow-up
                    """
                    url = service.BASE_PATH + '/v1/web-declaration/follow-up'
                    query_params = None
                    return await client.request(
                        'PATCH', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "webDeclarationId": "14309b89-f4c0-4b18-bd83-b6cf4126a24c",
                    #     "ticketNumber": "0340002J028PZ",
                    #     "comments": "the theoretical wage was 100% correct"
                    # }

            class by_id:
                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /v1/web-declaration/{id}
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/v1/web-declaration/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class push_requests:
            class by_id:
                class cancel:
                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v1/push-requests/{id}/cancel
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/push-requests/{id}/cancel').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "technicalNumber": "90059-272"
                        # }

                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /v1/push-requests/{id}
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/v1/push-requests/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class statuses:
                    @staticmethod
                    async def get(client, id, data=None) -> dict:
                        """
                        GET /v1/push-requests/{id}/statuses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/push-requests/{id}/statuses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class follow_up:
                @staticmethod
                async def patch(client, data=None) -> dict:
                    """
                    PATCH /v1/push-requests/follow-up
                    """
                    url = service.BASE_PATH + '/v1/push-requests/follow-up'
                    query_params = None
                    return await client.request(
                        'PATCH', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "id": "dcc520cf-f52c-4061-8a03-8711d14cd1e1",
                    #     "ticketNumber": 93051822361,
                    #     "comments": "Requires investigation"
                    # }

            class risk:
                class by_declaration_id:
                    @staticmethod
                    async def get(client, declaration_id, data=None) -> dict:
                        """
                        GET /v1/push-requests/risk/{declarationId}
                        Path params: declarationId (required)
                        """
                        path_params = {
                            'declarationId': declaration_id,
                        }
                        url = (service.BASE_PATH + '/v1/push-requests/risk/{declarationId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class declarations:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/declarations
                """
                url = service.BASE_PATH + '/v1/declarations'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "scenario": "ZIMA001",
                #     "subRisk": [
                #         "string"
                #     ],
                #     "startDate": "2010-01-10",
                #     "companyEssReference": "COMPANY_ONE",
                #     "ssin": 93051822361
                # }

            class by_id:
                class rebuild:
                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v1/declarations/{id}/rebuild
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/declarations/{id}/rebuild').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

                class refuse:
                    @staticmethod
                    async def patch(client, id, data=None) -> dict:
                        """
                        PATCH /v1/declarations/{id}/refuse
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/declarations/{id}/refuse').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PATCH', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "reasonRefused": "The declaration is not relevant"
                        # }

                class handle_noti_nok:
                    @staticmethod
                    async def patch(client, id, data=None) -> dict:
                        """
                        PATCH /v1/declarations/{id}/handle-noti-nok
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/declarations/{id}/handle-noti-nok').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PATCH', url, json=data, params=query_params,
                        )

                class edit_follow_up_allowed:
                    @staticmethod
                    async def get(client, id, data=None) -> dict:
                        """
                        GET /v1/declarations/{id}/edit-follow-up-allowed
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/declarations/{id}/edit-follow-up-allowed').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class by_declaration_id:
                class by_scenario:
                    class create_modifying_declaration:
                        @staticmethod
                        async def post(client, declaration_id, scenario, data=None) -> dict:
                            """
                            POST /v1/declarations/{declarationId}/{scenario}/create-modifying-declaration
                            Path params: declarationId (required), scenario (required)
                            """
                            path_params = {
                                'declarationId': declaration_id,
                                'scenario': scenario,
                            }
                            url = (service.BASE_PATH + '/v1/declarations/{declarationId}/{scenario}/create-modifying-declaration').format(**path_params)
                            query_params = None
                            return await client.request(
                                'POST', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "declarationStartDate": "2024-01-01"
                            # }

                    class validate:
                        @staticmethod
                        async def patch(client, declaration_id, scenario, data=None) -> dict:
                            """
                            PATCH /v1/declarations/{declarationId}/{scenario}/validate
                            Path params: declarationId (required), scenario (required)
                            """
                            path_params = {
                                'declarationId': declaration_id,
                                'scenario': scenario,
                            }
                            url = (service.BASE_PATH + '/v1/declarations/{declarationId}/{scenario}/validate').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PATCH', url, json=data, params=query_params,
                            )

            class follow_up:
                @staticmethod
                async def patch(client, data=None) -> dict:
                    """
                    PATCH /v1/declarations/follow-up
                    """
                    url = service.BASE_PATH + '/v1/declarations/follow-up'
                    query_params = None
                    return await client.request(
                        'PATCH', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "id": "dcc520cf-f52c-4061-8a03-8711d14cd1e1",
                    #     "ticketNumber": 93051822361,
                    #     "comments": "Requires investigation"
                    # }

        class bundles:
            @staticmethod
            async def get(client, bundle_id, data=None) -> dict:
                """
                GET /v1/bundles
                Query params: bundleId (required)
                """
                url = service.BASE_PATH + '/v1/bundles'
                query_params = {
                    'bundleId': bundle_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if bundle_id is None:
                    raise ValueError('Query parameter "bundleId" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/bundles
                """
                url = service.BASE_PATH + '/v1/bundles'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )

            class resend_acrf_nok:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/bundles/resend-acrf-nok
                    """
                    url = service.BASE_PATH + '/v1/bundles/resend-acrf-nok'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class absences:
            class process:
                class by_absence_id:
                    @staticmethod
                    async def post(client, absence_id, data=None) -> dict:
                        """
                        POST /v1/absences/process/{absenceId}
                        Path params: absenceId (required)
                        """
                        path_params = {
                            'absenceId': absence_id,
                        }
                        url = (service.BASE_PATH + '/v1/absences/process/{absenceId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

            @staticmethod
            async def get(client, page, size, data=None) -> dict:
                """
                GET /v1/absences
                Query params: page (required), size (required)
                """
                url = service.BASE_PATH + '/v1/absences'
                query_params = {
                    'page': page,
                    'size': size,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if page is None:
                    raise ValueError('Query parameter "page" is required')
                if size is None:
                    raise ValueError('Query parameter "size" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_absence_type:
                class declarations:
                    class history:
                        class by_employment_id:
                            @staticmethod
                            async def get(client, absence_type, employment_id, data=None) -> dict:
                                """
                                GET /v1/absences/{absenceType}/declarations/history/{employmentId}
                                Path params: absenceType (required), employmentId (required)
                                """
                                path_params = {
                                    'absenceType': absence_type,
                                    'employmentId': employment_id,
                                }
                                url = (service.BASE_PATH + '/v1/absences/{absenceType}/declarations/history/{employmentId}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

            class by_absence_id:
                @staticmethod
                async def get(client, absence_id, data=None) -> dict:
                    """
                    GET /v1/absences/{absenceId}
                    Path params: absenceId (required)
                    """
                    path_params = {
                        'absenceId': absence_id,
                    }
                    url = (service.BASE_PATH + '/v1/absences/{absenceId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class zima006:
            @staticmethod
            async def patch(client, data=None) -> dict:
                """
                PATCH /v1/zima006
                """
                url = service.BASE_PATH + '/v1/zima006'
                query_params = None
                return await client.request(
                    'PATCH', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "id": "string",
                #     "declarationBaseData": {
                #         "officialLanguage": "string",
                #         "trusteeship": true
                #     }
                # }

        class zima002:
            @staticmethod
            async def patch(client, data=None) -> dict:
                """
                PATCH /v1/zima002
                """
                url = service.BASE_PATH + '/v1/zima002'
                query_params = None
                return await client.request(
                    'PATCH', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "id": "string",
                #     "declarationBaseData": {
                #         "officialLanguage": "string",
                #         "trusteeship": true
                #     },
                #     "workerRecords": [
                #         {
                #             "workerRecordId": "string",
                #             "workerCode": "string",
                #             "employerClassCode": "string",
                #             "occupations": [
                #                 {
                #                     "occupationId": "string",
                #                     "initialPeriod": {
                #                         "startDate": "string",
                #                         "endDate": "string"
                #                     },
                #                     "period": null,
                #                     "jointCommissionNbr": "string",
                #                     "workingDaysSystem": 0.0,
                #                     "occupationalEmploymentFraction": {
                #                         "numerator": 0.0,
                #                         "denominator": 0.0
                #                     },
                #                     "contractType": "string",
                #                     "workerStatus": "string",
                #                     "remunerationMethod": 0,
                #                     "retired": true,
                #                     "apprenticeship": true,
                #                     "referencePeriod": {
                #                         "refStartingDate": "string",
                #                         "refEndingDate": "string",
                #                         "calendarFields": [
                #                             {
                #                                 "date": "string",
                #                                 "firstCalendarEntry": {
                #                                     "amount": 0.0,
                #                                     "code": "string"
                #                                 },
                #                                 "secondCalendarEntry": null
                #                             }
                #                         ]
                #                     },
                #                     "initialReferencePeriod": null,
                #                     "essAgreement": "string",
                #                     "severancePayment": {
                #                         "startDate": "string",
                #                         "endDate": "string",
                #                         "remuneration": 0.0
                #                     },
                #                     "exceptSituationCalculBase": {
                #                         "workingDaysSystem": 0.0,
                #                         "meanWorkingHours": 0.0
                #                     }
                #                 }
                #             ]
                #         }
                #     ],
                #     "comment": "string"
                # }

        class wech009:
            @staticmethod
            async def patch(client, data=None) -> dict:
                """
                PATCH /v1/wech009
                """
                url = service.BASE_PATH + '/v1/wech009'
                query_params = None
                return await client.request(
                    'PATCH', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "id": "b2352915-55e8-4b45-a838-3fbb87d83530",
                #     "declarationBaseData": {
                #         "trusteeship": true,
                #         "officialLanguage": "DUTCH"
                #     },
                #     "workerRecord": {
                #         "employerClassCode": "string",
                #         "workerCode": "string",
                #         "occupation": {
                #             "startDate": "string",
                #             "occupationalEmploymentFraction": {
                #                 "numerator": 0.0,
                #                 "denominator": 0.0
                #             },
                #             "agreementDetails": {
                #                 "jointCommissionNbr": 200,
                #                 "workingDaysSystem": 5.0,
                #                 "contractType": "PART_TIME",
                #                 "workerStatus": "T",
                #                 "remunerationMethod": "COMMISSION",
                #                 "apprenticeship": 0
                #             },
                #             "theoreticalWage": {
                #                 "baseAllowance": {
                #                     "timeUnit": "MONTH",
                #                     "amount": 2000
                #                 }
                #             },
                #             "specificDeclarationDetails": {
                #                 "holidaySectorIndicator": "PRIVATE",
                #                 "holidayCode": 7,
                #                 "holidayHours": 30.0,
                #                 "monthWithFirstYouthSeniorVacationDay": "2020-01"
                #             }
                #         }
                #     },
                #     "comment": "An edited comment"
                # }

        class wech003:
            @staticmethod
            async def patch(client, data=None) -> dict:
                """
                PATCH /v1/wech003
                """
                url = service.BASE_PATH + '/v1/wech003'
                query_params = None
                return await client.request(
                    'PATCH', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "id": "b2352915-55e8-4b45-a838-3fbb87d83530",
                #     "declarationBaseData": {
                #         "trusteeship": true,
                #         "officialLanguage": "DUTCH"
                #     },
                #     "workerRecord": {
                #         "employerClassCode": "010",
                #         "workerCode": 495,
                #         "occupation": {
                #             "startDate": "2023-05-01",
                #             "occupationalEmploymentFraction": {
                #                 "numerator": 0.0,
                #                 "denominator": 0.0
                #             },
                #             "agreementDetails": {
                #                 "jointCommissionNbr": 200,
                #                 "workingDaysSystem": 5.0,
                #                 "contractType": "PART_TIME",
                #                 "workerStatus": "T",
                #                 "remunerationMethod": "COMMISSION",
                #                 "apprenticeship": 0
                #             },
                #             "theoreticalWage": {
                #                 "baseAllowance": {
                #                     "timeUnit": "MONTH",
                #                     "amount": 2000
                #                 }
                #             },
                #             "specificDetails": {
                #                 "fullTimeOccupationRequestCode": "string"
                #             }
                #         }
                #     },
                #     "comment": "An updated comment"
                # }

        class wech002:
            @staticmethod
            async def patch(client, data=None) -> dict:
                """
                PATCH /v1/wech002
                """
                url = service.BASE_PATH + '/v1/wech002'
                query_params = None
                return await client.request(
                    'PATCH', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "id": "b2352915-55e8-4b45-a838-3fbb87d83530",
                #     "declarationBaseData": {
                #         "trusteeship": true,
                #         "officialLanguage": "DUTCH"
                #     },
                #     "workerRecord": {
                #         "employerClassCode": "010",
                #         "workerCode": 495,
                #         "occupation": {
                #             "startDate": "2023-05-01",
                #             "occupationalEmploymentFraction": {
                #                 "numerator": 0.0,
                #                 "denominator": 0.0
                #             },
                #             "agreementDetails": {
                #                 "jointCommissionNbr": 200,
                #                 "workingDaysSystem": 5.0,
                #                 "contractType": "PART_TIME",
                #                 "workerStatus": "T",
                #                 "remunerationMethod": "COMMISSION",
                #                 "apprenticeship": 0
                #             },
                #             "theoreticalWage": {
                #                 "baseAllowance": {
                #                     "timeUnit": "MONTH",
                #                     "amount": 2000
                #                 }
                #             },
                #             "specificDetails": {
                #                 "fullTimeOccupationRequestCode": "string"
                #             }
                #         }
                #     },
                #     "comment": "An updated comment"
                # }

        class zima:
            class by_scenario:
                class by_id:
                    @staticmethod
                    async def get(client, scenario, id, data=None) -> dict:
                        """
                        GET /v1/zima/{scenario}/{id}
                        Path params: scenario (required), id (required)
                        """
                        path_params = {
                            'scenario': scenario,
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/zima/{scenario}/{id}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class wech:
            class by_scenario:
                class by_id:
                    @staticmethod
                    async def get(client, scenario, id, data=None) -> dict:
                        """
                        GET /v1/wech/{scenario}/{id}
                        Path params: scenario (required), id (required)
                        """
                        path_params = {
                            'scenario': scenario,
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/wech/{scenario}/{id}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class occupations:
            class changes:
                class by_employment_id:
                    @staticmethod
                    async def get(client, employment_id, data=None) -> dict:
                        """
                        GET /v1/occupations/changes/{employmentId}
                        Path params: employmentId (required)
                        """
                        path_params = {
                            'employmentId': employment_id,
                        }
                        url = (service.BASE_PATH + '/v1/occupations/changes/{employmentId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class feature_flags:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /v1/feature-flags
                """
                url = service.BASE_PATH + '/v1/feature-flags'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class declaration_overviews:
            @staticmethod
            async def get(client, error_filter, ssin=None, company_ess_reference=None, scenario_subrisks=None, status=None, page=None, size=None, data=None) -> dict:
                """
                GET /v1/declaration-overviews
                Query params: ssin (optional), companyEssReference (optional), scenarioSubrisks (optional), status (optional), errorFilter (required), page (optional), size (optional)
                """
                url = service.BASE_PATH + '/v1/declaration-overviews'
                query_params = {
                    'ssin': ssin,
                    'companyEssReference': company_ess_reference,
                    'scenarioSubrisks': scenario_subrisks,
                    'status': status,
                    'errorFilter': error_filter,
                    'page': page,
                    'size': size,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if error_filter is None:
                    raise ValueError('Query parameter "errorFilter" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class internal_error_reasons:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /v1/declaration-overviews/internal-error-reasons
                    """
                    url = service.BASE_PATH + '/v1/declaration-overviews/internal-error-reasons'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class chain_predecessors:
                class by_chain_id:
                    @staticmethod
                    async def get(client, chain_id, data=None) -> dict:
                        """
                        GET /v1/declaration-overviews/chain-predecessors/{chainId}
                        Path params: chainId (required)
                        """
                        path_params = {
                            'chainId': chain_id,
                        }
                        url = (service.BASE_PATH + '/v1/declaration-overviews/chain-predecessors/{chainId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

    class test_support:
        class push_requests:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /test-support/push-requests
                """
                url = service.BASE_PATH + '/test-support/push-requests'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "companyNumber": "0448621832",
                #     "ssin": 93051822361,
                #     "startDate": "2020-12-31",
                #     "scenario": "ZIMA001",
                #     "subRiskType": "001",
                #     "referenceNumber": "340000JEDB00M",
                #     "nssoNumber": "021090515"
                # }

            class by_reference_number:
                @staticmethod
                async def get(client, reference_number, data=None) -> dict:
                    """
                    GET /test-support/push-requests/{referenceNumber}
                    Path params: referenceNumber (required)
                    """
                    path_params = {
                        'referenceNumber': reference_number,
                    }
                    url = (service.BASE_PATH + '/test-support/push-requests/{referenceNumber}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class xml:
                class by_nsso_message_id:
                    @staticmethod
                    async def get(client, nsso_message_id, data=None) -> dict:
                        """
                        GET /test-support/push-requests/xml/{nssoMessageId}
                        Path params: nssoMessageId (required)
                        """
                        path_params = {
                            'nssoMessageId': nsso_message_id,
                        }
                        url = (service.BASE_PATH + '/test-support/push-requests/xml/{nssoMessageId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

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

        class declaration:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /test-support/declaration
                """
                url = service.BASE_PATH + '/test-support/declaration'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "totalNumberOfDeclarations": 10000,
                #     "startDate": "2020-01-01",
                #     "totalNumberOfDeclarationsToGeneratePerScenario": {}
                # }

        class bundle:
            class by_bundle_type:
                @staticmethod
                async def post(client, bundle_type, data=None) -> dict:
                    """
                    POST /test-support/bundle/{bundleType}
                    Path params: bundleType (required)
                    """
                    path_params = {
                        'bundleType': bundle_type,
                    }
                    url = (service.BASE_PATH + '/test-support/bundle/{bundleType}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class bundles:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/bundle/bundles
                    """
                    url = service.BASE_PATH + '/test-support/bundle/bundles'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class transferred_worker_record:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/transferred-worker-record
                """
                url = service.BASE_PATH + '/test-support/transferred-worker-record'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_employment_id:
                @staticmethod
                async def get(client, employment_id, data=None) -> dict:
                    """
                    GET /test-support/transferred-worker-record/{employmentId}
                    Path params: employmentId (required)
                    """
                    path_params = {
                        'employmentId': employment_id,
                    }
                    url = (service.BASE_PATH + '/test-support/transferred-worker-record/{employmentId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class transferred_wages_performances:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/transferred-wages-performances
                """
                url = service.BASE_PATH + '/test-support/transferred-wages-performances'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_employment_id:
                @staticmethod
                async def get(client, employment_id, data=None) -> dict:
                    """
                    GET /test-support/transferred-wages-performances/{employmentId}
                    Path params: employmentId (required)
                    """
                    path_params = {
                        'employmentId': employment_id,
                    }
                    url = (service.BASE_PATH + '/test-support/transferred-wages-performances/{employmentId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class period:
                class by_employment_id:
                    @staticmethod
                    async def get(client, employment_id, data=None) -> dict:
                        """
                        GET /test-support/transferred-wages-performances/period/{employmentId}
                        Path params: employmentId (required)
                        """
                        path_params = {
                            'employmentId': employment_id,
                        }
                        url = (service.BASE_PATH + '/test-support/transferred-wages-performances/period/{employmentId}').format(**path_params)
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

        class configuration_links:
            @staticmethod
            async def get(client, date, data=None) -> dict:
                """
                GET /test-support/configuration-links
                Query params: date (required)
                """
                url = service.BASE_PATH + '/test-support/configuration-links'
                query_params = {
                    'date': date,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if date is None:
                    raise ValueError('Query parameter "date" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )
