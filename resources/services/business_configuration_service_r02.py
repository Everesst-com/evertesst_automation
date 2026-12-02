class service:
    BASE_PATH = '/business-configuration-service-r02'
    class v1:
        class wage_concept:
            class vacation_pay:
                class by_id:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v1/wage-concept/vacation-pay/{id}
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/wage-concept/vacation-pay/{id}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "baseVersionId": {
                        #         "value": "string"
                        #     },
                        #     "period": {
                        #         "startDate": "string",
                        #         "endDate": "string",
                        #         "open": true,
                        #         "closed": true,
                        #         "openStarted": true,
                        #         "openEnded": true
                        #     },
                        #     "doubleVacationPay": {
                        #         "calculationMonth": 0,
                        #         "singleVacationPayPreviousYearFlatRatePercentage": 0,
                        #         "activeWorkTimeElements": [
                        #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #         ],
                        #         "assimilatedWorkTimeElements": [
                        #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #         ],
                        #         "notAssimilatedWorkTimeElements": [
                        #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #         ],
                        #         "activeWorkTimeElementsForRight": [
                        #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #         ],
                        #         "assimilatedWorkTimeElementsForRight": [
                        #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #         ],
                        #         "notAssimilatedWorkTimeElementsForRight": [
                        #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #         ],
                        #         "assimilatedWorkTimeElementsExceptForFictitiousWage": [
                        #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #         ],
                        #         "variableWageBaseAndFictWageElements": [
                        #             "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                        #         ],
                        #         "variableWageOnlyBaseWageElements": [
                        #             "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                        #         ],
                        #         "fixedWageBaseFullTimeWageElements": [
                        #             "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                        #         ],
                        #         "fixedWageBaseConvertToFullTimeWageElements": [
                        #             "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                        #         ],
                        #         "wageElements": [
                        #             "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                        #         ]
                        #     }
                        # }

                    class deviate:
                        @staticmethod
                        async def post(client, id, data=None) -> dict:
                            """
                            POST /v1/wage-concept/vacation-pay/{id}/deviate
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v1/wage-concept/vacation-pay/{id}/deviate').format(**path_params)
                            query_params = None
                            return await client.request(
                                'POST', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "baseVersionId": {
                            #         "value": "string"
                            #     },
                            #     "configurationLevel": {
                            #         "level": "string",
                            #         "jointCommittee": "string",
                            #         "companyId": "string"
                            #     },
                            #     "period": {
                            #         "startDate": "string",
                            #         "endDate": "string",
                            #         "open": true,
                            #         "closed": true,
                            #         "openStarted": true,
                            #         "openEnded": true
                            #     },
                            #     "doubleVacationPay": {
                            #         "calculationMonth": 0,
                            #         "singleVacationPayPreviousYearFlatRatePercentage": 0,
                            #         "activeWorkTimeElements": [
                            #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #         ],
                            #         "assimilatedWorkTimeElements": [
                            #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #         ],
                            #         "notAssimilatedWorkTimeElements": [
                            #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #         ],
                            #         "activeWorkTimeElementsForRight": [
                            #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #         ],
                            #         "assimilatedWorkTimeElementsForRight": [
                            #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #         ],
                            #         "notAssimilatedWorkTimeElementsForRight": [
                            #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #         ],
                            #         "assimilatedWorkTimeElementsExceptForFictitiousWage": [
                            #             "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #         ],
                            #         "variableWageBaseAndFictWageElements": [
                            #             "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                            #         ],
                            #         "variableWageOnlyBaseWageElements": [
                            #             "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                            #         ],
                            #         "fixedWageBaseFullTimeWageElements": [
                            #             "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                            #         ],
                            #         "fixedWageBaseConvertToFullTimeWageElements": [
                            #             "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                            #         ],
                            #         "wageElements": [
                            #             "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                            #         ]
                            #     }
                            # }

                @staticmethod
                async def get(client, level, joint_committee=None, company_id=None, data=None) -> dict:
                    """
                    GET /v1/wage-concept/vacation-pay
                    Query params: level (required), jointCommittee (optional), companyId (optional)
                    """
                    url = service.BASE_PATH + '/v1/wage-concept/vacation-pay'
                    query_params = {
                        'level': level,
                        'jointCommittee': joint_committee,
                        'companyId': company_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if level is None:
                        raise ValueError('Query parameter "level" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class transport_allowance:
                class by_id:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v1/wage-concept/transport-allowance/{id}
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/wage-concept/transport-allowance/{id}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "baseVersionId": {
                        #         "value": "string"
                        #     },
                        #     "period": {
                        #         "startDate": "string",
                        #         "endDate": "string",
                        #         "open": true,
                        #         "closed": true,
                        #         "openStarted": true,
                        #         "openEnded": true
                        #     },
                        #     "privateTransport": {
                        #         "minimumDistanceInKm": 0.0,
                        #         "transportTablePercentage": 0.0,
                        #         "table": "string",
                        #         "defaultRateType": "string",
                        #         "defaultCalculationMethod": "string"
                        #     },
                        #     "bicycleAllowance": {
                        #         "amountPerKm": 0.0,
                        #         "maxDailyDistanceInKm": 0.0,
                        #         "minDailyDistanceInKm": 0.0
                        #     },
                        #     "publicTransport": {
                        #         "defaultRateType": "string",
                        #         "defaultCalculationMethod": "string",
                        #         "publicTransportParameters": [
                        #             {
                        #                 "publicTransportType": "string",
                        #                 "table": "string",
                        #                 "transportTablePercentage": 0.0,
                        #                 "maxValue": "string"
                        #             }
                        #         ]
                        #     },
                        #     "applicableWorkTimeElementDefinitions": [
                        #         {
                        #             "definition": "string",
                        #             "context": {}
                        #         }
                        #     ]
                        # }

                    class deviate:
                        @staticmethod
                        async def post(client, id, data=None) -> dict:
                            """
                            POST /v1/wage-concept/transport-allowance/{id}/deviate
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v1/wage-concept/transport-allowance/{id}/deviate').format(**path_params)
                            query_params = None
                            return await client.request(
                                'POST', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "baseVersionId": {
                            #         "value": "string"
                            #     },
                            #     "configurationLevel": {
                            #         "level": "string",
                            #         "jointCommittee": "string",
                            #         "companyId": "string"
                            #     },
                            #     "period": {
                            #         "startDate": "string",
                            #         "endDate": "string",
                            #         "open": true,
                            #         "closed": true,
                            #         "openStarted": true,
                            #         "openEnded": true
                            #     },
                            #     "privateTransport": {
                            #         "minimumDistanceInKm": 0.0,
                            #         "transportTablePercentage": 0.0,
                            #         "table": "string",
                            #         "defaultRateType": "string",
                            #         "defaultCalculationMethod": "string"
                            #     },
                            #     "bicycleAllowance": {
                            #         "amountPerKm": 0.0,
                            #         "maxDailyDistanceInKm": 0.0,
                            #         "minDailyDistanceInKm": 0.0
                            #     },
                            #     "publicTransport": {
                            #         "defaultRateType": "string",
                            #         "defaultCalculationMethod": "string",
                            #         "publicTransportParameters": [
                            #             {
                            #                 "publicTransportType": "string",
                            #                 "table": "string",
                            #                 "transportTablePercentage": 0.0,
                            #                 "maxValue": "string"
                            #             }
                            #         ]
                            #     },
                            #     "applicableWorkTimeElementDefinitions": [
                            #         {
                            #             "definition": "string",
                            #             "context": {}
                            #         }
                            #     ]
                            # }

                @staticmethod
                async def get(client, level, joint_committee=None, company_id=None, data=None) -> dict:
                    """
                    GET /v1/wage-concept/transport-allowance
                    Query params: level (required), jointCommittee (optional), companyId (optional)
                    """
                    url = service.BASE_PATH + '/v1/wage-concept/transport-allowance'
                    query_params = {
                        'level': level,
                        'jointCommittee': joint_committee,
                        'companyId': company_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if level is None:
                        raise ValueError('Query parameter "level" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class sectoral_bonus:
                class by_id:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v1/wage-concept/sectoral-bonus/{id}
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/wage-concept/sectoral-bonus/{id}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "baseVersionId": {
                        #         "value": "string"
                        #     },
                        #     "period": {
                        #         "startDate": "string",
                        #         "endDate": "string",
                        #         "open": true,
                        #         "closed": true,
                        #         "openStarted": true,
                        #         "openEnded": true
                        #     },
                        #     "seniority": {
                        #         "minimumSeniorityMonths": 0,
                        #         "includeNonContiguousEmployments": true
                        #     },
                        #     "terminationReasonRights": [
                        #         {
                        #             "terminationReason": "string",
                        #             "minimumSeniorityMonths": 0,
                        #             "readOnly": true
                        #         }
                        #     ],
                        #     "dayLimitInService": 0,
                        #     "dayLimitOutOfService": 0,
                        #     "baseAmountAlgorithm": "ANNUAL_WAGE_PERCENTAGE",
                        #     "baseAmountMultiplier": 0.0,
                        #     "annualWagePercentage": 0.0,
                        #     "referencePeriodData": {
                        #         "frequency": "YEARLY",
                        #         "baseAmount": 0.0,
                        #         "referencePeriods": [
                        #             {
                        #                 "referencePeriodStartMonthOffset": 0,
                        #                 "referencePeriodLength": 0,
                        #                 "calculationMonth": 0
                        #             }
                        #         ]
                        #     },
                        #     "activeWorkTimeElements": [
                        #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #     ],
                        #     "unlimitedAssimilatedWorkTimeElements": [
                        #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #     ],
                        #     "notAssimilatedWorkTimeElements": [
                        #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #     ],
                        #     "applicableWageElementDefinitionsBasedOnHourlyAmount": [
                        #         "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                        #     ],
                        #     "applicableWageElementDefinitionsBasedOnResult": [
                        #         "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                        #     ],
                        #     "workTimeAssimilationLimits": [
                        #         {
                        #             "justificationIdentifier": "string",
                        #             "workTimeElementDefinitions": [
                        #                 "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #             ],
                        #             "maxNumberOfDays": 0,
                        #             "dayType": "WORK_DAY",
                        #             "alsoAppliesOnContiguousPeriodsCrossingReferencePeriods": true
                        #         }
                        #     ]
                        # }

                    class deviate:
                        @staticmethod
                        async def post(client, id, data=None) -> dict:
                            """
                            POST /v1/wage-concept/sectoral-bonus/{id}/deviate
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v1/wage-concept/sectoral-bonus/{id}/deviate').format(**path_params)
                            query_params = None
                            return await client.request(
                                'POST', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "baseVersionId": {
                            #         "value": "string"
                            #     },
                            #     "configurationLevel": {
                            #         "level": "string",
                            #         "jointCommittee": "string",
                            #         "companyId": "string"
                            #     },
                            #     "period": {
                            #         "startDate": "string",
                            #         "endDate": "string",
                            #         "open": true,
                            #         "closed": true,
                            #         "openStarted": true,
                            #         "openEnded": true
                            #     },
                            #     "seniority": {
                            #         "minimumSeniorityMonths": 0,
                            #         "includeNonContiguousEmployments": true
                            #     },
                            #     "terminationReasonRights": [
                            #         {
                            #             "terminationReason": "string",
                            #             "minimumSeniorityMonths": 0,
                            #             "readOnly": true
                            #         }
                            #     ],
                            #     "dayLimitInService": 0,
                            #     "dayLimitOutOfService": 0,
                            #     "baseAmountAlgorithm": "ANNUAL_WAGE_PERCENTAGE",
                            #     "baseAmountMultiplier": 0.0,
                            #     "annualWagePercentage": 0.0,
                            #     "referencePeriodData": {
                            #         "frequency": "YEARLY",
                            #         "baseAmount": 0.0,
                            #         "referencePeriods": [
                            #             {
                            #                 "referencePeriodStartMonthOffset": 0,
                            #                 "referencePeriodLength": 0,
                            #                 "calculationMonth": 0
                            #             }
                            #         ]
                            #     },
                            #     "activeWorkTimeElements": [
                            #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #     ],
                            #     "unlimitedAssimilatedWorkTimeElements": [
                            #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #     ],
                            #     "notAssimilatedWorkTimeElements": [
                            #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #     ],
                            #     "applicableWageElementDefinitionsBasedOnHourlyAmount": [
                            #         "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                            #     ],
                            #     "applicableWageElementDefinitionsBasedOnResult": [
                            #         "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                            #     ],
                            #     "workTimeAssimilationLimits": [
                            #         {
                            #             "justificationIdentifier": "string",
                            #             "workTimeElementDefinitions": [
                            #                 "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #             ],
                            #             "maxNumberOfDays": 0,
                            #             "dayType": "WORK_DAY",
                            #             "alsoAppliesOnContiguousPeriodsCrossingReferencePeriods": true
                            #         }
                            #     ]
                            # }

                @staticmethod
                async def get(client, level, joint_committee=None, company_id=None, data=None) -> dict:
                    """
                    GET /v1/wage-concept/sectoral-bonus
                    Query params: level (required), jointCommittee (optional), companyId (optional)
                    """
                    url = service.BASE_PATH + '/v1/wage-concept/sectoral-bonus'
                    query_params = {
                        'level': level,
                        'jointCommittee': joint_committee,
                        'companyId': company_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if level is None:
                        raise ValueError('Query parameter "level" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class meal_voucher:
                class by_id:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v1/wage-concept/meal-voucher/{id}
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/wage-concept/meal-voucher/{id}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "baseVersionId": {
                        #         "value": "string"
                        #     },
                        #     "period": {
                        #         "startDate": "string",
                        #         "endDate": "string",
                        #         "open": true,
                        #         "closed": true,
                        #         "openStarted": true,
                        #         "openEnded": true
                        #     },
                        #     "prorateAlgorithm": "BASIC_WAGE_PRORATE",
                        #     "mealVoucherEmployerContributionAmount": 0.0,
                        #     "mealVoucherEmployeeContributionAmount": 0.0,
                        #     "calculateAutomatically": true,
                        #     "fullyApplicableWorkTimeElementDefinitions": [
                        #         {
                        #             "definition": "string",
                        #             "context": {}
                        #         }
                        #     ]
                        # }

                    class deviate:
                        @staticmethod
                        async def post(client, id, data=None) -> dict:
                            """
                            POST /v1/wage-concept/meal-voucher/{id}/deviate
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v1/wage-concept/meal-voucher/{id}/deviate').format(**path_params)
                            query_params = None
                            return await client.request(
                                'POST', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "baseVersionId": {
                            #         "value": "string"
                            #     },
                            #     "configurationLevel": {
                            #         "level": "string",
                            #         "jointCommittee": "string",
                            #         "companyId": "string"
                            #     },
                            #     "period": {
                            #         "startDate": "string",
                            #         "endDate": "string",
                            #         "open": true,
                            #         "closed": true,
                            #         "openStarted": true,
                            #         "openEnded": true
                            #     },
                            #     "prorateAlgorithm": "BASIC_WAGE_PRORATE",
                            #     "mealVoucherEmployerContributionAmount": 0.0,
                            #     "mealVoucherEmployeeContributionAmount": 0.0,
                            #     "calculateAutomatically": true,
                            #     "fullyApplicableWorkTimeElementDefinitions": [
                            #         {
                            #             "definition": "string",
                            #             "context": {}
                            #         }
                            #     ]
                            # }

                @staticmethod
                async def get(client, level, joint_committee=None, company_id=None, data=None) -> dict:
                    """
                    GET /v1/wage-concept/meal-voucher
                    Query params: level (required), jointCommittee (optional), companyId (optional)
                    """
                    url = service.BASE_PATH + '/v1/wage-concept/meal-voucher'
                    query_params = {
                        'level': level,
                        'jointCommittee': joint_committee,
                        'companyId': company_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if level is None:
                        raise ValueError('Query parameter "level" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class expenses:
                class by_id:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v1/wage-concept/expenses/{id}
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/wage-concept/expenses/{id}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "baseVersionId": {
                        #         "value": "string"
                        #     },
                        #     "period": {
                        #         "startDate": "string",
                        #         "endDate": "string",
                        #         "open": true,
                        #         "closed": true,
                        #         "openStarted": true,
                        #         "openEnded": true
                        #     },
                        #     "travelCarIndexation": "YEARLY"
                        # }

                    class deviate:
                        @staticmethod
                        async def post(client, id, data=None) -> dict:
                            """
                            POST /v1/wage-concept/expenses/{id}/deviate
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v1/wage-concept/expenses/{id}/deviate').format(**path_params)
                            query_params = None
                            return await client.request(
                                'POST', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "baseVersionId": {
                            #         "value": "string"
                            #     },
                            #     "configurationLevel": {
                            #         "level": "string",
                            #         "jointCommittee": "string",
                            #         "companyId": "string"
                            #     },
                            #     "period": {
                            #         "startDate": "string",
                            #         "endDate": "string",
                            #         "open": true,
                            #         "closed": true,
                            #         "openStarted": true,
                            #         "openEnded": true
                            #     },
                            #     "travelCarIndexation": "YEARLY"
                            # }

                @staticmethod
                async def get(client, level, joint_committee=None, company_id=None, data=None) -> dict:
                    """
                    GET /v1/wage-concept/expenses
                    Query params: level (required), jointCommittee (optional), companyId (optional)
                    """
                    url = service.BASE_PATH + '/v1/wage-concept/expenses'
                    query_params = {
                        'level': level,
                        'jointCommittee': joint_committee,
                        'companyId': company_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if level is None:
                        raise ValueError('Query parameter "level" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class end_of_year_bonus:
                class by_id:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v1/wage-concept/end-of-year-bonus/{id}
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/wage-concept/end-of-year-bonus/{id}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "baseVersionId": {
                        #         "value": "string"
                        #     },
                        #     "period": {
                        #         "startDate": "string",
                        #         "endDate": "string",
                        #         "open": true,
                        #         "closed": true,
                        #         "openStarted": true,
                        #         "openEnded": true
                        #     },
                        #     "seniority": {
                        #         "minimumSeniorityMonths": 0,
                        #         "includeNonContiguousEmployments": true
                        #     },
                        #     "terminationReasonRights": [
                        #         {
                        #             "terminationReason": "string",
                        #             "minimumSeniorityMonths": 0,
                        #             "readOnly": true
                        #         }
                        #     ],
                        #     "dayLimitInService": 0,
                        #     "dayLimitOutOfService": 0,
                        #     "baseAmountAlgorithm": "ANNUAL_WAGE_PERCENTAGE",
                        #     "baseAmountPercentage": 0.0,
                        #     "annualWagePercentage": 0.0,
                        #     "baseAmountReferenceDate": {
                        #         "month": 0,
                        #         "day": 0
                        #     },
                        #     "referencePeriodData": {
                        #         "referencePeriodStartMonthOffset": 0,
                        #         "referencePeriodLength": 0,
                        #         "calculationMonth": 0
                        #     },
                        #     "activeWorkTimeElements": [
                        #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #     ],
                        #     "unlimitedAssimilatedWorkTimeElements": [
                        #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #     ],
                        #     "notAssimilatedWorkTimeElements": [
                        #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #     ],
                        #     "applicableWageElementDefinitionsBasedOnFullTimeAmount": [
                        #         "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                        #     ],
                        #     "applicableWageElementDefinitionsBasedOnResult": [
                        #         "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                        #     ],
                        #     "workTimeAssimilationLimits": [
                        #         {
                        #             "justificationIdentifier": "string",
                        #             "workTimeElementDefinitions": [
                        #                 "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #             ],
                        #             "maxNumberOfDays": 0,
                        #             "dayType": "WORK_DAY",
                        #             "alsoAppliesOnContiguousPeriodsCrossingReferencePeriods": true
                        #         }
                        #     ],
                        #     "excludedNssoWorkerCodes": [
                        #         "string"
                        #     ]
                        # }

                    class deviate:
                        @staticmethod
                        async def post(client, id, data=None) -> dict:
                            """
                            POST /v1/wage-concept/end-of-year-bonus/{id}/deviate
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v1/wage-concept/end-of-year-bonus/{id}/deviate').format(**path_params)
                            query_params = None
                            return await client.request(
                                'POST', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "baseVersionId": {
                            #         "value": "string"
                            #     },
                            #     "configurationLevel": {
                            #         "level": "string",
                            #         "jointCommittee": "string",
                            #         "companyId": "string"
                            #     },
                            #     "period": {
                            #         "startDate": "string",
                            #         "endDate": "string",
                            #         "open": true,
                            #         "closed": true,
                            #         "openStarted": true,
                            #         "openEnded": true
                            #     },
                            #     "seniority": {
                            #         "minimumSeniorityMonths": 0,
                            #         "includeNonContiguousEmployments": true
                            #     },
                            #     "terminationReasonRights": [
                            #         {
                            #             "terminationReason": "string",
                            #             "minimumSeniorityMonths": 0,
                            #             "readOnly": true
                            #         }
                            #     ],
                            #     "dayLimitInService": 0,
                            #     "dayLimitOutOfService": 0,
                            #     "baseAmountAlgorithm": "ANNUAL_WAGE_PERCENTAGE",
                            #     "baseAmountPercentage": 0.0,
                            #     "annualWagePercentage": 0.0,
                            #     "baseAmountReferenceDate": {
                            #         "month": 0,
                            #         "day": 0
                            #     },
                            #     "referencePeriodData": {
                            #         "referencePeriodStartMonthOffset": 0,
                            #         "referencePeriodLength": 0,
                            #         "calculationMonth": 0
                            #     },
                            #     "activeWorkTimeElements": [
                            #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #     ],
                            #     "unlimitedAssimilatedWorkTimeElements": [
                            #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #     ],
                            #     "notAssimilatedWorkTimeElements": [
                            #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #     ],
                            #     "applicableWageElementDefinitionsBasedOnFullTimeAmount": [
                            #         "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                            #     ],
                            #     "applicableWageElementDefinitionsBasedOnResult": [
                            #         "ADDITIONAL_SUPPLEMENT_CHILD_ALLOWANCE"
                            #     ],
                            #     "workTimeAssimilationLimits": [
                            #         {
                            #             "justificationIdentifier": "string",
                            #             "workTimeElementDefinitions": [
                            #                 "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #             ],
                            #             "maxNumberOfDays": 0,
                            #             "dayType": "WORK_DAY",
                            #             "alsoAppliesOnContiguousPeriodsCrossingReferencePeriods": true
                            #         }
                            #     ],
                            #     "excludedNssoWorkerCodes": [
                            #         "string"
                            #     ]
                            # }

                @staticmethod
                async def get(client, level, joint_committee=None, company_id=None, data=None) -> dict:
                    """
                    GET /v1/wage-concept/end-of-year-bonus
                    Query params: level (required), jointCommittee (optional), companyId (optional)
                    """
                    url = service.BASE_PATH + '/v1/wage-concept/end-of-year-bonus'
                    query_params = {
                        'level': level,
                        'jointCommittee': joint_committee,
                        'companyId': company_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if level is None:
                        raise ValueError('Query parameter "level" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class eco_voucher:
                class by_id:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v1/wage-concept/eco-voucher/{id}
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v1/wage-concept/eco-voucher/{id}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "baseVersionId": {
                        #         "value": "string"
                        #     },
                        #     "period": {
                        #         "startDate": "string",
                        #         "endDate": "string",
                        #         "open": true,
                        #         "closed": true,
                        #         "openStarted": true,
                        #         "openEnded": true
                        #     },
                        #     "referencePeriodData": {
                        #         "referencePeriodStartMonthOffset": 0,
                        #         "referencePeriodLength": 0,
                        #         "calculationMonth": 0
                        #     },
                        #     "activeWorkTimeElements": [
                        #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #     ],
                        #     "assimilatedWorkTimeElements": [
                        #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #     ],
                        #     "notAssimilatedWorkTimeElements": [
                        #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                        #     ],
                        #     "excludedNssoWorkerCodes": [
                        #         "string"
                        #     ]
                        # }

                    class deviate:
                        @staticmethod
                        async def post(client, id, data=None) -> dict:
                            """
                            POST /v1/wage-concept/eco-voucher/{id}/deviate
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v1/wage-concept/eco-voucher/{id}/deviate').format(**path_params)
                            query_params = None
                            return await client.request(
                                'POST', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "baseVersionId": {
                            #         "value": "string"
                            #     },
                            #     "configurationLevel": {
                            #         "level": "string",
                            #         "jointCommittee": "string",
                            #         "companyId": "string"
                            #     },
                            #     "period": {
                            #         "startDate": "string",
                            #         "endDate": "string",
                            #         "open": true,
                            #         "closed": true,
                            #         "openStarted": true,
                            #         "openEnded": true
                            #     },
                            #     "referencePeriodData": {
                            #         "referencePeriodStartMonthOffset": 0,
                            #         "referencePeriodLength": 0,
                            #         "calculationMonth": 0
                            #     },
                            #     "activeWorkTimeElements": [
                            #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #     ],
                            #     "assimilatedWorkTimeElements": [
                            #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #     ],
                            #     "notAssimilatedWorkTimeElements": [
                            #         "ADDITIONAL_HOURS_PARTTIME_WORK"
                            #     ],
                            #     "excludedNssoWorkerCodes": [
                            #         "string"
                            #     ]
                            # }

                @staticmethod
                async def get(client, level, joint_committee=None, company_id=None, data=None) -> dict:
                    """
                    GET /v1/wage-concept/eco-voucher
                    Query params: level (required), jointCommittee (optional), companyId (optional)
                    """
                    url = service.BASE_PATH + '/v1/wage-concept/eco-voucher'
                    query_params = {
                        'level': level,
                        'jointCommittee': joint_committee,
                        'companyId': company_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if level is None:
                        raise ValueError('Query parameter "level" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class basic_wage:
                @staticmethod
                async def get(client, level, joint_committee=None, company_id=None, data=None) -> dict:
                    """
                    GET /v1/wage-concept/basic-wage
                    Query params: level (required), jointCommittee (optional), companyId (optional)
                    """
                    url = service.BASE_PATH + '/v1/wage-concept/basic-wage'
                    query_params = {
                        'level': level,
                        'jointCommittee': joint_committee,
                        'companyId': company_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if level is None:
                        raise ValueError('Query parameter "level" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class companies:
            class by_company_ess_reference:
                class code_description_table:
                    @staticmethod
                    async def put(client, company_ess_reference, data=None) -> dict:
                        """
                        PUT /v1/companies/{companyEssReference}/code-description-table
                        Path params: companyEssReference (required)
                        """
                        path_params = {
                            'companyEssReference': company_ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/companies/{companyEssReference}/code-description-table').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "deviations": [
                        #         {
                        #             "essCode": "string",
                        #             "companyCode": "string"
                        #         }
                        #     ]
                        # }

            @staticmethod
            async def get(client, pageable, company_search_word=None, data=None) -> dict:
                """
                GET /v1/companies
                Query params: companySearchWord (optional), pageable (required)
                """
                url = service.BASE_PATH + '/v1/companies'
                query_params = {
                    'companySearchWord': company_search_word,
                    'pageable': pageable,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if pageable is None:
                    raise ValueError('Query parameter "pageable" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class code_description_table:
            class by_id:
                @staticmethod
                async def put(client, id, data=None) -> dict:
                    """
                    PUT /v1/code-description-table/{id}
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/v1/code-description-table/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "baseVersionId": "string",
                    #     "level": "string",
                    #     "levelSubjectId": "string",
                    #     "codeDescriptionTableElements": [
                    #         {
                    #             "id": "string",
                    #             "definition": "string",
                    #             "code": "string",
                    #             "description": {
                    #                 "description_EN": "string",
                    #                 "description_NL": "string",
                    #                 "description_FR": "string",
                    #                 "description_DE": "string"
                    #             },
                    #             "parentId": "string"
                    #         }
                    #     ]
                    # }

            @staticmethod
            async def get(client, company_id=None, data=None) -> dict:
                """
                GET /v1/code-description-table
                Query params: companyId (optional)
                """
                url = service.BASE_PATH + '/v1/code-description-table'
                query_params = {
                    'companyId': company_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class initialize_predefined_data:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/initialize-predefined-data
                """
                url = service.BASE_PATH + '/v1/initialize-predefined-data'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )

        class agreement_configuration:
            class by_agreement_id:
                class resend:
                    @staticmethod
                    async def post(client, agreement_id, data=None) -> dict:
                        """
                        POST /v1/agreement-configuration/{agreementId}/resend
                        Path params: agreementId (required)
                        """
                        path_params = {
                            'agreementId': agreement_id,
                        }
                        url = (service.BASE_PATH + '/v1/agreement-configuration/{agreementId}/resend').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

                class fix:
                    @staticmethod
                    async def post(client, agreement_id, data=None) -> dict:
                        """
                        POST /v1/agreement-configuration/{agreementId}/fix
                        Path params: agreementId (required)
                        """
                        path_params = {
                            'agreementId': agreement_id,
                        }
                        url = (service.BASE_PATH + '/v1/agreement-configuration/{agreementId}/fix').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

                @staticmethod
                async def get(client, agreement_id, data=None) -> dict:
                    """
                    GET /v1/agreement-configuration/{agreementId}
                    Path params: agreementId (required)
                    """
                    path_params = {
                        'agreementId': agreement_id,
                    }
                    url = (service.BASE_PATH + '/v1/agreement-configuration/{agreementId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class verify:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/agreement-configuration/verify
                    """
                    url = service.BASE_PATH + '/v1/agreement-configuration/verify'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class work_time:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /v1/work-time
                """
                url = service.BASE_PATH + '/v1/work-time'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class work_time_element_definitions:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /v1/work-time-element-definitions
                """
                url = service.BASE_PATH + '/v1/work-time-element-definitions'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class wage_element_definitions:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /v1/wage-element-definitions
                """
                url = service.BASE_PATH + '/v1/wage-element-definitions'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class predefined_run:
            class by_id:
                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /v1/predefined-run/{id}
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/v1/predefined-run/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class joint_committees:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /v1/joint-committees
                """
                url = service.BASE_PATH + '/v1/joint-committees'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class context_definitions:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /v1/context-definitions
                """
                url = service.BASE_PATH + '/v1/context-definitions'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class conflicts:
            @staticmethod
            async def get(client, pageable, data=None) -> dict:
                """
                GET /v1/conflicts
                Query params: pageable (required)
                """
                url = service.BASE_PATH + '/v1/conflicts'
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

        class archived_configuration:
            class by_version_id:
                @staticmethod
                async def get(client, version_id, data=None) -> dict:
                    """
                    GET /v1/archived-configuration/{versionId}
                    Path params: versionId (required)
                    """
                    path_params = {
                        'versionId': version_id,
                    }
                    url = (service.BASE_PATH + '/v1/archived-configuration/{versionId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class active_configuration:
            class by_policy_label:
                @staticmethod
                async def get(client, policy_label, data=None) -> dict:
                    """
                    GET /v1/active-configuration/{policyLabel}
                    Path params: policyLabel (required)
                    """
                    path_params = {
                        'policyLabel': policy_label,
                    }
                    url = (service.BASE_PATH + '/v1/active-configuration/{policyLabel}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

    class test_support:
        class predefined_migration:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /test-support/predefined-migration
                """
                url = service.BASE_PATH + '/test-support/predefined-migration'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # "string"

        class predefined_configuration:
            @staticmethod
            async def post(client, policy_label, data=None) -> dict:
                """
                POST /test-support/predefined-configuration
                Query params: policyLabel (required)
                """
                url = service.BASE_PATH + '/test-support/predefined-configuration'
                query_params = {
                    'policyLabel': policy_label,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if policy_label is None:
                    raise ValueError('Query parameter "policyLabel" is required')
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # "string"

            class change_ess:
                @staticmethod
                async def post(client, ess, data=None) -> dict:
                    """
                    POST /test-support/predefined-configuration/change-ess
                    Query params: ess (required)
                    """
                    url = service.BASE_PATH + '/test-support/predefined-configuration/change-ess'
                    query_params = {
                        'ess': ess,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if ess is None:
                        raise ValueError('Query parameter "ess" is required')
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class business_configuration:
            class events:
                class publish_integration_event:
                    @staticmethod
                    async def post(client, data=None) -> dict:
                        """
                        POST /test-support/business-configuration/events/publish-integration-event
                        """
                        url = service.BASE_PATH + '/test-support/business-configuration/events/publish-integration-event'
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # "string"

                class clear_all:
                    @staticmethod
                    async def post(client, data=None) -> dict:
                        """
                        POST /test-support/business-configuration/events/clear-all
                        """
                        url = service.BASE_PATH + '/test-support/business-configuration/events/clear-all'
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

                class list_integration_events:
                    @staticmethod
                    async def get(client, pageable, type=None, data=None) -> dict:
                        """
                        GET /test-support/business-configuration/events/list-integration-events
                        Query params: pageable (required), type (optional)
                        """
                        url = service.BASE_PATH + '/test-support/business-configuration/events/list-integration-events'
                        query_params = {
                            'pageable': pageable,
                            'type': type,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        if pageable is None:
                            raise ValueError('Query parameter "pageable" is required')
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class list_domain_events:
                    @staticmethod
                    async def get(client, page=None, size=None, data=None) -> dict:
                        """
                        GET /test-support/business-configuration/events/list-domain-events
                        Query params: page (optional), size (optional)
                        """
                        url = service.BASE_PATH + '/test-support/business-configuration/events/list-domain-events'
                        query_params = {
                            'page': page,
                            'size': size,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class work_time_element:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/work-time-element
                """
                url = service.BASE_PATH + '/test-support/work-time-element'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class wage_element:
            @staticmethod
            async def get(client, company_id=None, data=None) -> dict:
                """
                GET /test-support/wage-element
                Query params: companyId (optional)
                """
                url = service.BASE_PATH + '/test-support/wage-element'
                query_params = {
                    'companyId': company_id,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class retrigger_predefined:
            @staticmethod
            async def get(client, policy_label, data=None) -> dict:
                """
                GET /test-support/retrigger-predefined
                Query params: policyLabel (required)
                """
                url = service.BASE_PATH + '/test-support/retrigger-predefined'
                query_params = {
                    'policyLabel': policy_label,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if policy_label is None:
                    raise ValueError('Query parameter "policyLabel" is required')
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

        class configuration:
            class by_policy_label:
                @staticmethod
                async def get(client, policy_label, data=None) -> dict:
                    """
                    GET /test-support/configuration/{policyLabel}
                    Path params: policyLabel (required)
                    """
                    path_params = {
                        'policyLabel': policy_label,
                    }
                    url = (service.BASE_PATH + '/test-support/configuration/{policyLabel}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )
