class service:
    BASE_PATH = '/wage-government-reporting-service'
    class test_support:
        class egov3:
            class calculation_results:
                class by_calculation_result_id:
                    @staticmethod
                    async def put(client, calculation_result_id, data=None) -> dict:
                        """
                        PUT /test-support/egov3/calculationResults/{calculationResultId}
                        Path params: calculationResultId (required)
                        """
                        path_params = {
                            'calculationResultId': calculation_result_id,
                        }
                        url = (service.BASE_PATH + '/test-support/egov3/calculationResults/{calculationResultId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "id": "string",
                        #     "startDate": "string",
                        #     "endDate": "string",
                        #     "calculationDate": "string",
                        #     "frequency": 1,
                        #     "relation": {
                        #         "declarantReference": "string",
                        #         "type": 1
                        #     },
                        #     "enterprise": {
                        #         "enterpriseNumber": "string",
                        #         "nssoNumber": 0
                        #     },
                        #     "naturalPerson": {
                        #         "ssin": "string"
                        #     },
                        #     "services": [
                        #         {
                        #             "externalReference": "string",
                        #             "type": "string",
                        #             "startDate": "string",
                        #             "endDate": "string",
                        #             "numberOfHours": 0,
                        #             "serviceFeatures": {
                        #                 "externalReference": "string",
                        #                 "overtimeType": 1,
                        #                 "subjectionToSocialSecurityContribution": 1,
                        #                 "overtimeIncludedInCalendar": 1,
                        #                 "seafarerServiceType": 1,
                        #                 "legalVacationOrigin": 1,
                        #                 "nonAssimilationLegalVacationRights": 1
                        #             },
                        #             "usingEmployer": {
                        #                 "enterpriseNumber": "string",
                        #                 "externalReference": "string"
                        #             }
                        #         }
                        #     ],
                        #     "identifyingSocialFeatures": [
                        #         {
                        #             "externalReference": "string",
                        #             "startDate": "string",
                        #             "endDate": "string",
                        #             "employmentStatus": "string",
                        #             "employerClass": "string",
                        #             "workerCode": "string",
                        #             "flatRateCode": "string",
                        #             "operationalSocialFeatures": [
                        #                 {
                        #                     "externalReference": "string",
                        #                     "startDate": "string",
                        #                     "endDate": "string",
                        #                     "contractType": 1,
                        #                     "establishmentUnitNumber": "string",
                        #                     "jointCommissionNumber": "string",
                        #                     "economicActivity": "string",
                        #                     "educationSectorPaymentMethod": 10,
                        #                     "operationalSocialFeaturesDetail": {
                        #                         "gradualWorkResumption": {
                        #                             "weeklyMaxNumberOfHoursAllowed": 0,
                        #                             "externalReference": "string",
                        #                             "startDate": "string",
                        #                             "endDate": "string"
                        #                         }
                        #                     },
                        #                     "weeklyHours": [
                        #                         {
                        #                             "externalReference": "string",
                        #                             "type": "s",
                        #                             "effectiveAverageWeeklyWorkingHours": 0,
                        #                             "annualAverageWeeklyPaidWorkingHours": 0,
                        #                             "reorganisationMeasures": [
                        #                                 {
                        #                                     "externalReference": "string",
                        #                                     "type": "string",
                        #                                     "percentage": 0
                        #                                 }
                        #                             ]
                        #                         }
                        #                     ],
                        #                     "financialElements": [
                        #                         {
                        #                             "externalReference": "string",
                        #                             "code": "string",
                        #                             "amount": 0,
                        #                             "roles": [
                        #                                 1
                        #                             ],
                        #                             "bonusFeatures": {
                        #                                 "externalReference": "string",
                        #                                 "allocationFrequency": 0
                        #                             },
                        #                             "voucherFeatures": [
                        #                                 {
                        #                                     "externalReference": "string",
                        #                                     "numberOfUnits": 0,
                        #                                     "amountPerUnit": 0
                        #                                 }
                        #                             ],
                        #                             "severancePayFeatures": {
                        #                                 "externalReference": "string",
                        #                                 "startDate": "string",
                        #                                 "endDate": "string",
                        #                                 "numberOfDaysReductionByOutplacement": 0
                        #                             },
                        #                             "holidayAfterSeveranceFeatures": [
                        #                                 {
                        #                                     "externalReference": "string",
                        #                                     "date": "string"
                        #                                 }
                        #                             ],
                        #                             "paidRightBalanceFeatures": {
                        #                                 "externalReference": "string",
                        #                                 "numberOfPaidHours": 0,
                        #                                 "serviceType": "string"
                        #                             },
                        #                             "vacationPayFeatures": {
                        #                                 "externalReference": "string",
                        #                                 "vacationHoursBalance": 0,
                        #                                 "initialVacationHours": 0
                        #                             }
                        #                         }
                        #                     ]
                        #                 }
                        #             ],
                        #             "identifyingSocialFeaturesDetail": {
                        #                 "jobs": [
                        #                     {
                        #                         "title": "string",
                        #                         "professionalClassificationSectoralCla": "string",
                        #                         "professionalClassificationEnterprise": "string",
                        #                         "externalReference": "string",
                        #                         "startDate": "string",
                        #                         "endDate": "string"
                        #                     }
                        #                 ],
                        #                 "dismissal": {
                        #                     "noticePeriodStartDate": "string",
                        #                     "noticePeriodMonths": 0,
                        #                     "noticePeriodWeeks": 0,
                        #                     "noticePeriodDays": 0,
                        #                     "externalReference": "string",
                        #                     "startDate": "string",
                        #                     "endDate": "string"
                        #                 },
                        #                 "starterJobs": [
                        #                     {
                        #                         "type": 1,
                        #                         "remunerationPercentageForStarterTraining": 0,
                        #                         "externalReference": "string",
                        #                         "startDate": "string",
                        #                         "endDate": "string"
                        #                     }
                        #                 ]
                        #             },
                        #             "financialElements": [
                        #                 null
                        #             ]
                        #         }
                        #     ],
                        #     "fiscalFeatures": [
                        #         {
                        #             "externalReference": "string",
                        #             "startDate": "string",
                        #             "endDate": "string",
                        #             "employmentStatus": "string",
                        #             "civilStatusType": 1,
                        #             "numberOfDependentChildren": 0,
                        #             "numberOfDependentDisabledChildren": 0,
                        #             "numberOfDependents": 0,
                        #             "numberOfDisabledDependents": 0,
                        #             "disabilityIndicator": 1,
                        #             "crossBorderWorker": 1,
                        #             "belgianResident": 1,
                        #             "incomeOfPartner": 1,
                        #             "disabilityOfPartner": 1,
                        #             "numberOfDependentsNeedingCare": 0,
                        #             "retired": 1,
                        #             "financialElements": [
                        #                 null
                        #             ]
                        #         }
                        #     ],
                        #     "channel": "web",
                        #     "receivedDate": "string",
                        #     "validation": {
                        #         "processingStatus": "inProgress",
                        #         "type": "creation",
                        #         "date": "string",
                        #         "issues": [
                        #             {
                        #                 "externalReference": "string",
                        #                 "severity": "blocking",
                        #                 "type": "string",
                        #                 "href": "string",
                        #                 "title": "string",
                        #                 "status": 0,
                        #                 "detail": "string",
                        #                 "instance": "string",
                        #                 "in": "body",
                        #                 "name": "string",
                        #                 "value": null
                        #             }
                        #         ]
                        #     }
                        # }

                    @staticmethod
                    async def delete(client, calculation_result_id, data=None) -> dict:
                        """
                        DELETE /test-support/egov3/calculationResults/{calculationResultId}
                        Path params: calculationResultId (required)
                        """
                        path_params = {
                            'calculationResultId': calculation_result_id,
                        }
                        url = (service.BASE_PATH + '/test-support/egov3/calculationResults/{calculationResultId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'DELETE', url, json=data, params=query_params,
                        )

                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/egov3/calculationResults
                    """
                    url = service.BASE_PATH + '/test-support/egov3/calculationResults'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "id": "string",
                    #     "startDate": "string",
                    #     "endDate": "string",
                    #     "calculationDate": "string",
                    #     "frequency": 1,
                    #     "relation": {
                    #         "declarantReference": "string",
                    #         "type": 1
                    #     },
                    #     "enterprise": {
                    #         "enterpriseNumber": "string",
                    #         "nssoNumber": 0
                    #     },
                    #     "naturalPerson": {
                    #         "ssin": "string"
                    #     },
                    #     "services": [
                    #         {
                    #             "externalReference": "string",
                    #             "type": "string",
                    #             "startDate": "string",
                    #             "endDate": "string",
                    #             "numberOfHours": 0,
                    #             "serviceFeatures": {
                    #                 "externalReference": "string",
                    #                 "overtimeType": 1,
                    #                 "subjectionToSocialSecurityContribution": 1,
                    #                 "overtimeIncludedInCalendar": 1,
                    #                 "seafarerServiceType": 1,
                    #                 "legalVacationOrigin": 1,
                    #                 "nonAssimilationLegalVacationRights": 1
                    #             },
                    #             "usingEmployer": {
                    #                 "enterpriseNumber": "string",
                    #                 "externalReference": "string"
                    #             }
                    #         }
                    #     ],
                    #     "identifyingSocialFeatures": [
                    #         {
                    #             "externalReference": "string",
                    #             "startDate": "string",
                    #             "endDate": "string",
                    #             "employmentStatus": "string",
                    #             "employerClass": "string",
                    #             "workerCode": "string",
                    #             "flatRateCode": "string",
                    #             "operationalSocialFeatures": [
                    #                 {
                    #                     "externalReference": "string",
                    #                     "startDate": "string",
                    #                     "endDate": "string",
                    #                     "contractType": 1,
                    #                     "establishmentUnitNumber": "string",
                    #                     "jointCommissionNumber": "string",
                    #                     "economicActivity": "string",
                    #                     "educationSectorPaymentMethod": 10,
                    #                     "operationalSocialFeaturesDetail": {
                    #                         "gradualWorkResumption": {
                    #                             "weeklyMaxNumberOfHoursAllowed": 0,
                    #                             "externalReference": "string",
                    #                             "startDate": "string",
                    #                             "endDate": "string"
                    #                         }
                    #                     },
                    #                     "weeklyHours": [
                    #                         {
                    #                             "externalReference": "string",
                    #                             "type": "s",
                    #                             "effectiveAverageWeeklyWorkingHours": 0,
                    #                             "annualAverageWeeklyPaidWorkingHours": 0,
                    #                             "reorganisationMeasures": [
                    #                                 {
                    #                                     "externalReference": "string",
                    #                                     "type": "string",
                    #                                     "percentage": 0
                    #                                 }
                    #                             ]
                    #                         }
                    #                     ],
                    #                     "financialElements": [
                    #                         {
                    #                             "externalReference": "string",
                    #                             "code": "string",
                    #                             "amount": 0,
                    #                             "roles": [
                    #                                 1
                    #                             ],
                    #                             "bonusFeatures": {
                    #                                 "externalReference": "string",
                    #                                 "allocationFrequency": 0
                    #                             },
                    #                             "voucherFeatures": [
                    #                                 {
                    #                                     "externalReference": "string",
                    #                                     "numberOfUnits": 0,
                    #                                     "amountPerUnit": 0
                    #                                 }
                    #                             ],
                    #                             "severancePayFeatures": {
                    #                                 "externalReference": "string",
                    #                                 "startDate": "string",
                    #                                 "endDate": "string",
                    #                                 "numberOfDaysReductionByOutplacement": 0
                    #                             },
                    #                             "holidayAfterSeveranceFeatures": [
                    #                                 {
                    #                                     "externalReference": "string",
                    #                                     "date": "string"
                    #                                 }
                    #                             ],
                    #                             "paidRightBalanceFeatures": {
                    #                                 "externalReference": "string",
                    #                                 "numberOfPaidHours": 0,
                    #                                 "serviceType": "string"
                    #                             },
                    #                             "vacationPayFeatures": {
                    #                                 "externalReference": "string",
                    #                                 "vacationHoursBalance": 0,
                    #                                 "initialVacationHours": 0
                    #                             }
                    #                         }
                    #                     ]
                    #                 }
                    #             ],
                    #             "identifyingSocialFeaturesDetail": {
                    #                 "jobs": [
                    #                     {
                    #                         "title": "string",
                    #                         "professionalClassificationSectoralCla": "string",
                    #                         "professionalClassificationEnterprise": "string",
                    #                         "externalReference": "string",
                    #                         "startDate": "string",
                    #                         "endDate": "string"
                    #                     }
                    #                 ],
                    #                 "dismissal": {
                    #                     "noticePeriodStartDate": "string",
                    #                     "noticePeriodMonths": 0,
                    #                     "noticePeriodWeeks": 0,
                    #                     "noticePeriodDays": 0,
                    #                     "externalReference": "string",
                    #                     "startDate": "string",
                    #                     "endDate": "string"
                    #                 },
                    #                 "starterJobs": [
                    #                     {
                    #                         "type": 1,
                    #                         "remunerationPercentageForStarterTraining": 0,
                    #                         "externalReference": "string",
                    #                         "startDate": "string",
                    #                         "endDate": "string"
                    #                     }
                    #                 ]
                    #             },
                    #             "financialElements": [
                    #                 null
                    #             ]
                    #         }
                    #     ],
                    #     "fiscalFeatures": [
                    #         {
                    #             "externalReference": "string",
                    #             "startDate": "string",
                    #             "endDate": "string",
                    #             "employmentStatus": "string",
                    #             "civilStatusType": 1,
                    #             "numberOfDependentChildren": 0,
                    #             "numberOfDependentDisabledChildren": 0,
                    #             "numberOfDependents": 0,
                    #             "numberOfDisabledDependents": 0,
                    #             "disabilityIndicator": 1,
                    #             "crossBorderWorker": 1,
                    #             "belgianResident": 1,
                    #             "incomeOfPartner": 1,
                    #             "disabilityOfPartner": 1,
                    #             "numberOfDependentsNeedingCare": 0,
                    #             "retired": 1,
                    #             "financialElements": [
                    #                 null
                    #             ]
                    #         }
                    #     ],
                    #     "channel": "web",
                    #     "receivedDate": "string",
                    #     "validation": {
                    #         "processingStatus": "inProgress",
                    #         "type": "creation",
                    #         "date": "string",
                    #         "issues": [
                    #             {
                    #                 "externalReference": "string",
                    #                 "severity": "blocking",
                    #                 "type": "string",
                    #                 "href": "string",
                    #                 "title": "string",
                    #                 "status": 0,
                    #                 "detail": "string",
                    #                 "instance": "string",
                    #                 "in": "body",
                    #                 "name": "string",
                    #                 "value": null
                    #             }
                    #         ]
                    #     }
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

    class wage_declarations:
        @staticmethod
        async def get(client, page, page_size, wage_period=None, agreement_ess_reference=None, company_ess_reference=None, ssin=None, data=None) -> dict:
            """
            GET /wage-declarations
            Query params: page (required), pageSize (required), wagePeriod (optional), agreementEssReference (optional), companyEssReference (optional), ssin (optional)
            """
            url = service.BASE_PATH + '/wage-declarations'
            query_params = {
                'page': page,
                'pageSize': page_size,
                'wagePeriod': wage_period,
                'agreementEssReference': agreement_ess_reference,
                'companyEssReference': company_ess_reference,
                'ssin': ssin,
            }
            # Remove optional query params with None
            query_params = {k: v for k, v in query_params.items() if v is not None} or None
            if page is None:
                raise ValueError('Query parameter "page" is required')
            if page_size is None:
                raise ValueError('Query parameter "pageSize" is required')
            return await client.request(
                'GET', url, json=data, params=query_params,
            )

        class by_wage_declaration_id:
            class sent_content:
                @staticmethod
                async def get(client, wage_declaration_id, index, data=None) -> dict:
                    """
                    GET /wage-declarations/{wageDeclarationId}/sent-content
                    Path params: wageDeclarationId (required)
                    Query params: index (required)
                    """
                    path_params = {
                        'wageDeclarationId': wage_declaration_id,
                    }
                    url = (service.BASE_PATH + '/wage-declarations/{wageDeclarationId}/sent-content').format(**path_params)
                    query_params = {
                        'index': index,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if index is None:
                        raise ValueError('Query parameter "index" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class wage_periods:
            @staticmethod
            async def get(client, agreement_ess_reference=None, company_ess_reference=None, ssin=None, data=None) -> dict:
                """
                GET /wage-declarations/wage-periods
                Query params: agreementEssReference (optional), companyEssReference (optional), ssin (optional)
                """
                url = service.BASE_PATH + '/wage-declarations/wage-periods'
                query_params = {
                    'agreementEssReference': agreement_ess_reference,
                    'companyEssReference': company_ess_reference,
                    'ssin': ssin,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class filter_options:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /wage-declarations/filter-options
                """
                url = service.BASE_PATH + '/wage-declarations/filter-options'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )
