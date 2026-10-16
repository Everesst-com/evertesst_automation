class service:
    BASE_PATH = '/contributions-deductions-component'
    class v1:
        class nsso_contribution_rates:
            class upload:
                @staticmethod
                async def put(client, data=None) -> dict:
                    """
                    PUT /v1/nsso-contribution-rates/upload
                    """
                    url = service.BASE_PATH + '/v1/nsso-contribution-rates/upload'
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )

            class by_quarter:
                @staticmethod
                async def get(client, quarter, employer_class_code=None, contribution_worker_code=None, data=None) -> dict:
                    """
                    GET /v1/nsso-contribution-rates/{quarter}
                    Path params: quarter (required)
                    Query params: employerClassCode (optional), contributionWorkerCode (optional)
                    """
                    path_params = {
                        'quarter': quarter,
                    }
                    url = (service.BASE_PATH + '/v1/nsso-contribution-rates/{quarter}').format(**path_params)
                    query_params = {
                        'employerClassCode': employer_class_code,
                        'contributionWorkerCode': contribution_worker_code,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class nsso_contribution_combinations:
            class upload:
                @staticmethod
                async def put(client, data=None) -> dict:
                    """
                    PUT /v1/nsso-contribution-combinations/upload
                    """
                    url = service.BASE_PATH + '/v1/nsso-contribution-combinations/upload'
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )

        class joint_committee_indexations:
            class upload:
                @staticmethod
                async def put(client, data=None) -> dict:
                    """
                    PUT /v1/joint-committee-indexations/upload
                    """
                    url = service.BASE_PATH + '/v1/joint-committee-indexations/upload'
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )

        class employer_target_group_deduction_rights:
            @staticmethod
            async def get(client, quarter_year, quarter_ordinal, ess_reference, data=None) -> dict:
                """
                GET /v1/employer-target-group-deduction-rights
                Query params: quarterYear (required), quarterOrdinal (required), essReference (required)
                """
                url = service.BASE_PATH + '/v1/employer-target-group-deduction-rights'
                query_params = {
                    'quarterYear': quarter_year,
                    'quarterOrdinal': quarter_ordinal,
                    'essReference': ess_reference,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if quarter_year is None:
                    raise ValueError('Query parameter "quarterYear" is required')
                if quarter_ordinal is None:
                    raise ValueError('Query parameter "quarterOrdinal" is required')
                if ess_reference is None:
                    raise ValueError('Query parameter "essReference" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            @staticmethod
            async def put(client, data=None) -> dict:
                """
                PUT /v1/employer-target-group-deduction-rights
                """
                url = service.BASE_PATH + '/v1/employer-target-group-deduction-rights'
                query_params = None
                return await client.request(
                    'PUT', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "quarter": 20201,
                #     "essReference": "Employer123",
                #     "editedRights": [
                #         {
                #             "rightType": 1,
                #             "actionRight": "APPLY",
                #             "startDate": "2020-01-01",
                #             "startQuarter": 20201,
                #             "endQuarter": 20202,
                #             "numberOfQuartersAppliedBeforeOnboarding": 1,
                #             "numberOfQuartersApplied": 1
                #         }
                #     ]
                # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/employer-target-group-deduction-rights
                """
                url = service.BASE_PATH + '/v1/employer-target-group-deduction-rights'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "quarter": 20201,
                #     "essReference": "Employer123"
                # }

            class transferred_rights:
                @staticmethod
                async def get(client, ess_reference, data=None) -> dict:
                    """
                    GET /v1/employer-target-group-deduction-rights/transferred-rights
                    Query params: essReference (required)
                    """
                    url = service.BASE_PATH + '/v1/employer-target-group-deduction-rights/transferred-rights'
                    query_params = {
                        'essReference': ess_reference,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if ess_reference is None:
                        raise ValueError('Query parameter "essReference" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class manual_employer_social_security_calculation_recalculation:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/manual-employer-social-security-calculation-recalculation
                """
                url = service.BASE_PATH + '/v1/manual-employer-social-security-calculation-recalculation'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "fromDate": "2024-08-13",
                #     "employerEmployeeAgreements": {}
                # }

            class employee_agreements:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /v1/manual-employer-social-security-calculation-recalculation/employeeAgreements
                    """
                    url = service.BASE_PATH + '/v1/manual-employer-social-security-calculation-recalculation/employeeAgreements'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class group_insurance_contributions:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/group-insurance-contributions
                """
                url = service.BASE_PATH + '/v1/group-insurance-contributions'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "quarter": 20201,
                #     "essReference": "Employer123",
                #     "nssoEmployerClassCode": "010",
                #     "amount": 2000.0,
                #     "accountingOrganisation": "A"
                # }

        class nsso_employer_class_codes:
            @staticmethod
            async def get(client, nsso_employer_class_codes_request, data=None) -> dict:
                """
                GET /v1/nsso-employer-class-codes
                Query params: nssoEmployerClassCodesRequest (required)
                """
                url = service.BASE_PATH + '/v1/nsso-employer-class-codes'
                query_params = {
                    'nssoEmployerClassCodesRequest': nsso_employer_class_codes_request,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if nsso_employer_class_codes_request is None:
                    raise ValueError('Query parameter "nssoEmployerClassCodesRequest" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

    class test_support:
        class employer_process:
            class latest_process:
                class employer:
                    class by_employer_id:
                        @staticmethod
                        async def get(client, employer_id, data=None) -> dict:
                            """
                            GET /test-support/employer-process/latest-process/employer/{employerId}
                            Path params: employerId (required)
                            """
                            path_params = {
                                'employerId': employer_id,
                            }
                            url = (service.BASE_PATH + '/test-support/employer-process/latest-process/employer/{employerId}').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

                        @staticmethod
                        async def put(client, employer_id, data=None) -> dict:
                            """
                            PUT /test-support/employer-process/latest-process/employer/{employerId}
                            Path params: employerId (required)
                            """
                            path_params = {
                                'employerId': employer_id,
                            }
                            url = (service.BASE_PATH + '/test-support/employer-process/latest-process/employer/{employerId}').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )

            class process:
                class by_process_id:
                    @staticmethod
                    async def get(client, process_id, data=None) -> dict:
                        """
                        GET /test-support/employer-process/process/{processId}
                        Path params: processId (required)
                        """
                        path_params = {
                            'processId': process_id,
                        }
                        url = (service.BASE_PATH + '/test-support/employer-process/process/{processId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class trigger_event:
            class wage_finalization_for_person_created_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/wage-finalization-for-person-created-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/wage-finalization-for-person-created-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "wageFinalizationId": "string",
                    #     "wageFinalizationForPersonId": "string",
                    #     "companyId": "string",
                    #     "personId": "string",
                    #     "finalizationTime": "string",
                    #     "finalizedWageCalculations": [
                    #         {
                    #             "wageCalculationId": "string",
                    #             "agreementId": "string",
                    #             "wagePeriod": {
                    #                 "startDate": "string",
                    #                 "endDate": "string"
                    #             }
                    #         }
                    #     ]
                    # }

            class wage_finalization_created_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/wage-finalization-created-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/wage-finalization-created-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "wageFinalizationId": "string",
                    #     "companyId": "string",
                    #     "wageFinalizationForPersonIds": [
                    #         "string"
                    #     ]
                    # }

            class wage_calculation_superseded_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/wage-calculation-superseded-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/wage-calculation-superseded-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "wageCalculationForPersonId": "string",
                    #     "wageCalculationId": "string"
                    # }

            class wage_calculated_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/wage-calculated-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/wage-calculated-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "wageCalculationForPersonId": "string",
                    #     "personId": "string",
                    #     "wagePeriod": {
                    #         "startDate": "string",
                    #         "endDate": "string"
                    #     },
                    #     "validWageCalculations": {
                    #         "wageCalculations": [
                    #             null
                    #         ]
                    #     },
                    #     "cancellingWageCalculations": {
                    #         "wageCalculations": [
                    #             null
                    #         ]
                    #     }
                    # }

            class structural_employment_period_changed_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/structural-employment-period-changed-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/structural-employment-period-changed-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "agreementId": "string",
                    #     "definedStructuralEmploymentPeriod": {
                    #         "effectivePeriod": {
                    #             "startDate": "string",
                    #             "endDate": "string"
                    #         }
                    #     },
                    #     "undefinedStructuralEmploymentPeriod": null
                    # }

            class structural_employee_agreement_created_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/structural-employee-agreement-created-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/structural-employee-agreement-created-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "agreementId": "string",
                    #     "personId": "string",
                    #     "definedStructuralEmploymentPeriod": {
                    #         "effectivePeriod": {
                    #             "startDate": "string",
                    #             "endDate": "string"
                    #         }
                    #     },
                    #     "undefinedStructuralEmploymentPeriod": null,
                    #     "essAgreement": "string",
                    #     "essReference": "string",
                    #     "employmentInformation": {
                    #         "nssoWorkerCode": "string",
                    #         "nssoRiskClasses": [
                    #             {
                    #                 "period": null,
                    #                 "code": "string"
                    #             }
                    #         ],
                    #         "reasonRefusedOccasionalEmploymentPeriodByDimona": "string"
                    #     },
                    #     "establishmentUnits": [
                    #         {
                    #             "period": null,
                    #             "establishmentUnitNumber": "string",
                    #             "region": "string"
                    #         }
                    #     ]
                    # }

            class structural_employee_agreement_cancelled_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/structural-employee-agreement-cancelled-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/structural-employee-agreement-cancelled-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "agreementId": "string"
                    # }

            class social_security_for_employer_created_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/social-security-for-employer-created-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/social-security-for-employer-created-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "socialSecurityEmployerId": "string",
                    #     "companyId": "string",
                    #     "nssoReference": "string",
                    #     "nssoNumber": {
                    #         "value": "string"
                    #     },
                    #     "socialSecurityEmployerInformation": {
                    #         "socialSecurityEmployerClasses": [
                    #             {
                    #                 "code": "string",
                    #                 "fsoCodes": [
                    #                     {
                    #                         "period": {
                    #                             "startDate": "string",
                    #                             "endDate": "string"
                    #                         },
                    #                         "fsoCode": "string"
                    #                     }
                    #                 ]
                    #             }
                    #         ],
                    #         "importancyCodes": [
                    #             {
                    #                 "period": null,
                    #                 "importancyCode": "string"
                    #             }
                    #         ]
                    #     }
                    # }

            class social_security_configuration:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/social-security-configuration
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/social-security-configuration'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "configurationId": "string",
                    #     "configurationEventData": [
                    #         {
                    #             "startDate": "string",
                    #             "endDate": "string",
                    #             "legalWageElementTypes": {}
                    #         }
                    #     ]
                    # }

            class person_created_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/person-created-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/person-created-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "personId": "string",
                    #     "companyId": "string",
                    #     "essReference": "string",
                    #     "ssin": "string",
                    #     "birthDate": "string",
                    #     "firstName": "string",
                    #     "lastName": "string"
                    # }

            class occasional_employment_period_changed_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/occasional-employment-period-changed-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/occasional-employment-period-changed-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "agreementId": "string",
                    #     "employmentPeriods": [
                    #         {
                    #             "effectivePeriod": {
                    #                 "startDate": "string",
                    #                 "endDate": "string"
                    #             }
                    #         }
                    #     ],
                    #     "impactedPeriod": null
                    # }

            class occasional_employee_agreement_created_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/occasional-employee-agreement-created-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/occasional-employee-agreement-created-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "agreementId": "string",
                    #     "personId": "string",
                    #     "employmentPeriods": [
                    #         {
                    #             "effectivePeriod": {
                    #                 "startDate": "string",
                    #                 "endDate": "string"
                    #             }
                    #         }
                    #     ],
                    #     "essAgreement": "string",
                    #     "essReference": "string",
                    #     "employmentInformation": {
                    #         "nssoWorkerCode": "string",
                    #         "nssoRiskClasses": [
                    #             {
                    #                 "period": null,
                    #                 "code": "string"
                    #             }
                    #         ]
                    #     },
                    #     "establishmentUnits": [
                    #         {
                    #             "period": null,
                    #             "establishmentUnitNumber": "string",
                    #             "region": "string"
                    #         }
                    #     ]
                    # }

            class no_recent_sustainable_work_experience_flanders_employment_target_group_deduction_registered_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/no-recent-sustainable-work-experience-flanders-employment-target-group-deduction-registered-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/no-recent-sustainable-work-experience-flanders-employment-target-group-deduction-registered-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "employmentTargetGroupDeductionsId": "string",
                    #     "agreementId": "string",
                    #     "employmentTargetGroup": {
                    #         "startDate": "string"
                    #     },
                    #     "validationErrors": [
                    #         {
                    #             "startDate": "string"
                    #         }
                    #     ]
                    # }

            class mu_global_recalculations_finished_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/mu-global-recalculations-finished-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/mu-global-recalculations-finished-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "muGlobalRecalculationsFinishedId": "string",
                    #     "employerId": "string",
                    #     "year": 0,
                    #     "quarter": 0,
                    #     "processMetadata": {
                    #         "processName": "string",
                    #         "processId": "string"
                    #     }
                    # }

            class establishment_units_changed_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/establishment-units-changed-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/establishment-units-changed-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "agreementId": "string",
                    #     "impactedPeriod": {
                    #         "startDate": "string",
                    #         "endDate": "string"
                    #     },
                    #     "establishmentUnits": [
                    #         {
                    #             "period": null,
                    #             "establishmentUnitNumber": "string",
                    #             "region": "string"
                    #         }
                    #     ]
                    # }

            class employer_target_group_deduction_rights_transferred_data_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/employer-target-group-deduction-rights-transferred-data-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/employer-target-group-deduction-rights-transferred-data-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyId": "string",
                    #     "rights": {
                    #         "firstEmployeeTargetGroupDeductionRight": {
                    #             "actionRight": "string",
                    #             "startDate": "string",
                    #             "startQuarter": "string",
                    #             "endQuarter": "string",
                    #             "numberOfQuartersAppliedAtStart": 0
                    #         },
                    #         "secondEmployeeTargetGroupDeductionRight": null,
                    #         "thirdEmployeeTargetGroupDeductionRight": null,
                    #         "fourthEmployeeTargetGroupDeductionRight": null,
                    #         "fifthEmployeeTargetGroupDeductionRight": null,
                    #         "sixthEmployeeTargetGroupDeductionRight": null
                    #     },
                    #     "numberOfEmployees": [
                    #         {
                    #             "period": {
                    #                 "startDate": "string",
                    #                 "endDate": "string"
                    #             },
                    #             "numberOfEmployees": 0
                    #         }
                    #     ]
                    # }

            class contract_end_information_changed_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/contract-end-information-changed-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/contract-end-information-changed-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "contractId": "string",
                    #     "contractEndInformation": {
                    #         "endDate": "string",
                    #         "bankruptcy": true
                    #     },
                    #     "validationErrors": [
                    #         {
                    #             "valueByField": {},
                    #             "startDate": "string",
                    #             "endDate": "string"
                    #         }
                    #     ]
                    # }

            class contract_created_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/contract-created-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/contract-created-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "contractId": "string",
                    #     "companyId": "string",
                    #     "contractEndInformation": {
                    #         "endDate": "string",
                    #         "bankruptcy": true
                    #     },
                    #     "validationErrors": [
                    #         {
                    #             "valueByField": {},
                    #             "startDate": "string",
                    #             "endDate": "string"
                    #         }
                    #     ]
                    # }

            class completeness_check_executed_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/completeness-check-executed-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/completeness-check-executed-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "completenessCheckId": "string",
                    #     "employerId": "string",
                    #     "year": 0,
                    #     "quarter": 0,
                    #     "passed": true,
                    #     "processMetadata": {
                    #         "processName": "string",
                    #         "processId": "string"
                    #     }
                    # }

            class complete_wage_finalization_for_person_validated_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/complete-wage-finalization-for-person-validated-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/complete-wage-finalization-for-person-validated-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "completeWageFinalizationForPersonId": "string",
                    #     "completeWageFinalizationId": "string",
                    #     "personId": "string",
                    #     "wageCalculations": [
                    #         null
                    #     ]
                    # }

            class complete_wage_finalization_for_person_finalized_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/complete-wage-finalization-for-person-finalized-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/complete-wage-finalization-for-person-finalized-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "completeWageFinalizationForPersonId": "string",
                    #     "completeWageFinalizationId": "string",
                    #     "personId": "string"
                    # }

            class complete_wage_finalization_for_person_cancelled_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/complete-wage-finalization-for-person-cancelled-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/complete-wage-finalization-for-person-cancelled-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "completeWageFinalizationForPersonId": "string",
                    #     "completeWageFinalizationId": "string",
                    #     "personId": "string"
                    # }

            class company_onboarding_approved_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/company-onboarding-approved-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/company-onboarding-approved-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyId": "string"
                    # }

            class company_onboarding_aborted_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/company-onboarding-aborted-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/company-onboarding-aborted-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyId": "string"
                    # }

            class company_number_changed_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/company-number-changed-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/company-number-changed-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyId": "string",
                    #     "companyNumber": "string"
                    # }

            class company_created_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/company-created-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/company-created-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyId": "string",
                    #     "name": "string",
                    #     "essReference": "string",
                    #     "companyNumber": "string",
                    #     "everesstStartDate": "string"
                    # }

            class company_car_created_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/company-car-created-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/company-car-created-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyCarId": "string",
                    #     "companyId": "string",
                    #     "licensePlate": "string",
                    #     "carbonDioxide": 0.0,
                    #     "fuelType": "string",
                    #     "period": {
                    #         "startDate": "string",
                    #         "endDate": "string"
                    #     },
                    #     "poolCar": true,
                    #     "purchaseDate": "string",
                    #     "validationErrors": [
                    #         {
                    #             "creationTime": "string",
                    #             "startDate": "string",
                    #             "endDate": "string",
                    #             "valueByField": {}
                    #         }
                    #     ]
                    # }

            class company_car_changed_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/company-car-changed-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/company-car-changed-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "companyCarId": "string",
                    #     "licensePlate": "string",
                    #     "carbonDioxide": 0.0,
                    #     "fuelType": "string",
                    #     "period": {
                    #         "startDate": "string",
                    #         "endDate": "string"
                    #     },
                    #     "poolCar": true,
                    #     "purchaseDate": "string",
                    #     "validationErrors": [
                    #         {
                    #             "creationTime": "string",
                    #             "startDate": "string",
                    #             "endDate": "string",
                    #             "valueByField": {}
                    #         }
                    #     ]
                    # }

            class co2_contribution_calculations_optimized_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/co2-contribution-calculations-optimized-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/co2-contribution-calculations-optimized-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "co2ContributionOptimizedId": "string",
                    #     "employerId": "string",
                    #     "year": 0,
                    #     "quarter": 0,
                    #     "completenessCheckPassed": true,
                    #     "targetGroupDeductionsAlreadyOptimized": true,
                    #     "processMetadata": {
                    #         "processName": "string",
                    #         "processId": "string"
                    #     }
                    # }

            class birth_date_changed_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/trigger-event/birth-date-changed-event
                    """
                    url = service.BASE_PATH + '/test-support/trigger-event/birth-date-changed-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "personId": "string",
                    #     "birthDate": "string"
                    # }

        class worker_record_quarter_deductions:
            class employee:
                class by_employee_id:
                    class quarter:
                        class by_quarter:
                            @staticmethod
                            async def get(client, employee_id, quarter, data=None) -> dict:
                                """
                                GET /test-support/worker-record-quarter-deductions/employee/{employeeId}/quarter/{quarter}
                                Path params: employeeId (required), quarter (required)
                                """
                                path_params = {
                                    'employeeId': employee_id,
                                    'quarter': quarter,
                                }
                                url = (service.BASE_PATH + '/test-support/worker-record-quarter-deductions/employee/{employeeId}/quarter/{quarter}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

                            class wage_period_deductions:
                                @staticmethod
                                async def get(client, employee_id, quarter, data=None) -> dict:
                                    """
                                    GET /test-support/worker-record-quarter-deductions/employee/{employeeId}/quarter/{quarter}/wage-period-deductions
                                    Path params: employeeId (required), quarter (required)
                                    """
                                    path_params = {
                                        'employeeId': employee_id,
                                        'quarter': quarter,
                                    }
                                    url = (service.BASE_PATH + '/test-support/worker-record-quarter-deductions/employee/{employeeId}/quarter/{quarter}/wage-period-deductions').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'GET', url, json=data, params=query_params,
                                    )

        class worker_record_quarter_contributions:
            class employee_agreement:
                class by_employee_agreement_id:
                    class quarter:
                        class by_quarter:
                            @staticmethod
                            async def get(client, employee_agreement_id, quarter, data=None) -> dict:
                                """
                                GET /test-support/worker-record-quarter-contributions/employeeAgreement/{employeeAgreementId}/quarter/{quarter}
                                Path params: employeeAgreementId (required), quarter (required)
                                """
                                path_params = {
                                    'employeeAgreementId': employee_agreement_id,
                                    'quarter': quarter,
                                }
                                url = (service.BASE_PATH + '/test-support/worker-record-quarter-contributions/employeeAgreement/{employeeAgreementId}/quarter/{quarter}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

            class employee:
                class by_employee_id:
                    class quarter:
                        class by_quarter:
                            @staticmethod
                            async def get(client, employee_id, quarter, data=None) -> dict:
                                """
                                GET /test-support/worker-record-quarter-contributions/employee/{employeeId}/quarter/{quarter}
                                Path params: employeeId (required), quarter (required)
                                """
                                path_params = {
                                    'employeeId': employee_id,
                                    'quarter': quarter,
                                }
                                url = (service.BASE_PATH + '/test-support/worker-record-quarter-contributions/employee/{employeeId}/quarter/{quarter}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

        class tgd_prognosis_calculation:
            class employer_id:
                class by_employer_id:
                    @staticmethod
                    async def get(client, employer_id, quarter, data=None) -> dict:
                        """
                        GET /test-support/tgd-prognosis-calculation/employerId/{employerId}
                        Path params: employerId (required)
                        Query params: quarter (required)
                        """
                        path_params = {
                            'employerId': employer_id,
                        }
                        url = (service.BASE_PATH + '/test-support/tgd-prognosis-calculation/employerId/{employerId}').format(**path_params)
                        query_params = {
                            'quarter': quarter,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        if quarter is None:
                            raise ValueError('Query parameter "quarter" is required')
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class target_group_deductions_prognosis_calculations:
            class employer:
                class by_employer_id:
                    class quarter:
                        class by_quarter:
                            @staticmethod
                            async def get(client, employer_id, quarter, data=None) -> dict:
                                """
                                GET /test-support/target-group-deductions-prognosis-calculations/employer/{employerId}/quarter/{quarter}
                                Path params: employerId (required), quarter (required)
                                """
                                path_params = {
                                    'employerId': employer_id,
                                    'quarter': quarter,
                                }
                                url = (service.BASE_PATH + '/test-support/target-group-deductions-prognosis-calculations/employer/{employerId}/quarter/{quarter}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

        class target_group_deductions_employer_rights:
            class by_employer_id:
                @staticmethod
                async def get(client, employer_id, data=None) -> dict:
                    """
                    GET /test-support/target-group-deductions-employer-rights/{employerId}
                    Path params: employerId (required)
                    """
                    path_params = {
                        'employerId': employer_id,
                    }
                    url = (service.BASE_PATH + '/test-support/target-group-deductions-employer-rights/{employerId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class quarter_worker_record_internal_checks:
            class quarter:
                class by_quarter:
                    class employee_id:
                        class by_employee_id:
                            class worker_code:
                                class by_worker_code:
                                    class employer_class_code:
                                        class by_employer_class_code:
                                            @staticmethod
                                            async def get(client, quarter, employee_id, worker_code, employer_class_code, data=None) -> dict:
                                                """
                                                GET /test-support/quarter-worker-record-internal-checks/quarter/{quarter}/employee-id/{employeeId}/worker-code/{workerCode}/employer-class-code/{employerClassCode}
                                                Path params: quarter (required), employeeId (required), workerCode (required), employerClassCode (required)
                                                """
                                                path_params = {
                                                    'quarter': quarter,
                                                    'employeeId': employee_id,
                                                    'workerCode': worker_code,
                                                    'employerClassCode': employer_class_code,
                                                }
                                                url = (service.BASE_PATH + '/test-support/quarter-worker-record-internal-checks/quarter/{quarter}/employee-id/{employeeId}/worker-code/{workerCode}/employer-class-code/{employerClassCode}').format(**path_params)
                                                query_params = None
                                                return await client.request(
                                                    'GET', url, json=data, params=query_params,
                                                )

                                            class validation_errors:
                                                @staticmethod
                                                async def get(client, quarter, employee_id, worker_code, employer_class_code, data=None) -> dict:
                                                    """
                                                    GET /test-support/quarter-worker-record-internal-checks/quarter/{quarter}/employee-id/{employeeId}/worker-code/{workerCode}/employer-class-code/{employerClassCode}/validation-errors
                                                    Path params: quarter (required), employeeId (required), workerCode (required), employerClassCode (required)
                                                    """
                                                    path_params = {
                                                        'quarter': quarter,
                                                        'employeeId': employee_id,
                                                        'workerCode': worker_code,
                                                        'employerClassCode': employer_class_code,
                                                    }
                                                    url = (service.BASE_PATH + '/test-support/quarter-worker-record-internal-checks/quarter/{quarter}/employee-id/{employeeId}/worker-code/{workerCode}/employer-class-code/{employerClassCode}/validation-errors').format(**path_params)
                                                    query_params = None
                                                    return await client.request(
                                                        'GET', url, json=data, params=query_params,
                                                    )

        class projections:
            class nsso_information:
                class by_employer_id:
                    @staticmethod
                    async def get(client, employer_id, data=None) -> dict:
                        """
                        GET /test-support/projections/nsso-information/{employerId}
                        Path params: employerId (required)
                        """
                        path_params = {
                            'employerId': employer_id,
                        }
                        url = (service.BASE_PATH + '/test-support/projections/nsso-information/{employerId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class employers:
                class by_employer_id:
                    @staticmethod
                    async def get(client, employer_id, data=None) -> dict:
                        """
                        GET /test-support/projections/employers/{employerId}
                        Path params: employerId (required)
                        """
                        path_params = {
                            'employerId': employer_id,
                        }
                        url = (service.BASE_PATH + '/test-support/projections/employers/{employerId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class employee_agreement:
                class by_employee_agreement_id:
                    @staticmethod
                    async def get(client, employee_agreement_id, data=None) -> dict:
                        """
                        GET /test-support/projections/employeeAgreement/{employeeAgreementId}
                        Path params: employeeAgreementId (required)
                        """
                        path_params = {
                            'employeeAgreementId': employee_agreement_id,
                        }
                        url = (service.BASE_PATH + '/test-support/projections/employeeAgreement/{employeeAgreementId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class nsso_contribution_combinations:
            class by_quarter:
                @staticmethod
                async def get(client, quarter, data=None) -> dict:
                    """
                    GET /test-support/nsso-contribution-combinations/{quarter}
                    Path params: quarter (required)
                    """
                    path_params = {
                        'quarter': quarter,
                    }
                    url = (service.BASE_PATH + '/test-support/nsso-contribution-combinations/{quarter}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class by_employer_class:
                    class by_worker_code:
                        @staticmethod
                        async def get(client, quarter, employer_class, worker_code, data=None) -> dict:
                            """
                            GET /test-support/nsso-contribution-combinations/{quarter}/{employerClass}/{workerCode}
                            Path params: quarter (required), employerClass (required), workerCode (required)
                            """
                            path_params = {
                                'quarter': quarter,
                                'employerClass': employer_class,
                                'workerCode': worker_code,
                            }
                            url = (service.BASE_PATH + '/test-support/nsso-contribution-combinations/{quarter}/{employerClass}/{workerCode}').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

        class employer_target_group_deductions_rights_transferred_data:
            class employer_id:
                class by_employer_id:
                    @staticmethod
                    async def get(client, employer_id, data=None) -> dict:
                        """
                        GET /test-support/employer-target-group-deductions-rights-transferred-data/employerId/{employerId}
                        Path params: employerId (required)
                        """
                        path_params = {
                            'employerId': employer_id,
                        }
                        url = (service.BASE_PATH + '/test-support/employer-target-group-deductions-rights-transferred-data/employerId/{employerId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                    class quarter:
                        class by_quarter:
                            @staticmethod
                            async def get(client, employer_id, quarter, data=None) -> dict:
                                """
                                GET /test-support/employer-target-group-deductions-rights-transferred-data/employerId/{employerId}/quarter/{quarter}
                                Path params: employerId (required), quarter (required)
                                """
                                path_params = {
                                    'employerId': employer_id,
                                    'quarter': quarter,
                                }
                                url = (service.BASE_PATH + '/test-support/employer-target-group-deductions-rights-transferred-data/employerId/{employerId}/quarter/{quarter}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

        class employer_social_security_calculations:
            class employer:
                class by_employer_id:
                    class quarter:
                        class by_quarter:
                            @staticmethod
                            async def get(client, employer_id, quarter, data=None) -> dict:
                                """
                                GET /test-support/employer-social-security-calculations/employer/{employerId}/quarter/{quarter}
                                Path params: employerId (required), quarter (required)
                                """
                                path_params = {
                                    'employerId': employer_id,
                                    'quarter': quarter,
                                }
                                url = (service.BASE_PATH + '/test-support/employer-social-security-calculations/employer/{employerId}/quarter/{quarter}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

        class employer_process_queue:
            class employer:
                class by_employer_id:
                    @staticmethod
                    async def get(client, employer_id, data=None) -> dict:
                        """
                        GET /test-support/employer-process-queue/employer/{employerId}
                        Path params: employerId (required)
                        """
                        path_params = {
                            'employerId': employer_id,
                        }
                        url = (service.BASE_PATH + '/test-support/employer-process-queue/employer/{employerId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class employer_monthly_co2_calculation_contributions:
            class employer:
                class by_employer_id:
                    class month:
                        class by_month:
                            @staticmethod
                            async def get(client, employer_id, month, data=None) -> dict:
                                """
                                GET /test-support/employer-monthly-co2-calculation-contributions/employer/{employerId}/month/{month}
                                Path params: employerId (required), month (required)
                                """
                                path_params = {
                                    'employerId': employer_id,
                                    'month': month,
                                }
                                url = (service.BASE_PATH + '/test-support/employer-monthly-co2-calculation-contributions/employer/{employerId}/month/{month}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

        class eligible_employees_history:
            class by_employer_id:
                class quarter:
                    class by_quarter:
                        @staticmethod
                        async def get(client, employer_id, quarter, data=None) -> dict:
                            """
                            GET /test-support/eligible-employees-history/{employerId}/quarter/{quarter}
                            Path params: employerId (required), quarter (required)
                            """
                            path_params = {
                                'employerId': employer_id,
                                'quarter': quarter,
                            }
                            url = (service.BASE_PATH + '/test-support/eligible-employees-history/{employerId}/quarter/{quarter}').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

        class domain_events:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/domain-events
                """
                url = service.BASE_PATH + '/test-support/domain-events'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class delta_target_group_deductions_prognosis_rectification_calculation:
            class by_target_group_deductions_prognosis_rectification_id:
                @staticmethod
                async def get(client, target_group_deductions_prognosis_rectification_id, data=None) -> dict:
                    """
                    GET /test-support/delta-target-group-deductions-prognosis-rectification-calculation/{targetGroupDeductionsPrognosisRectificationId}
                    Path params: targetGroupDeductionsPrognosisRectificationId (required)
                    """
                    path_params = {
                        'targetGroupDeductionsPrognosisRectificationId': target_group_deductions_prognosis_rectification_id,
                    }
                    url = (service.BASE_PATH + '/test-support/delta-target-group-deductions-prognosis-rectification-calculation/{targetGroupDeductionsPrognosisRectificationId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class employer:
                class by_employer_id:
                    class quarter:
                        class by_quarter:
                            @staticmethod
                            async def get(client, employer_id, quarter, data=None) -> dict:
                                """
                                GET /test-support/delta-target-group-deductions-prognosis-rectification-calculation/employer/{employerId}/quarter/{quarter}
                                Path params: employerId (required), quarter (required)
                                """
                                path_params = {
                                    'employerId': employer_id,
                                    'quarter': quarter,
                                }
                                url = (service.BASE_PATH + '/test-support/delta-target-group-deductions-prognosis-rectification-calculation/employer/{employerId}/quarter/{quarter}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

        class delta_target_group_deductions_optimization_calculation:
            class by_target_group_deductions_optimization_id:
                @staticmethod
                async def get(client, target_group_deductions_optimization_id, data=None) -> dict:
                    """
                    GET /test-support/delta-target-group-deductions-optimization-calculation/{targetGroupDeductionsOptimizationId}
                    Path params: targetGroupDeductionsOptimizationId (required)
                    """
                    path_params = {
                        'targetGroupDeductionsOptimizationId': target_group_deductions_optimization_id,
                    }
                    url = (service.BASE_PATH + '/test-support/delta-target-group-deductions-optimization-calculation/{targetGroupDeductionsOptimizationId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class employer:
                class by_employer_id:
                    class quarter:
                        class by_quarter:
                            @staticmethod
                            async def get(client, employer_id, quarter, data=None) -> dict:
                                """
                                GET /test-support/delta-target-group-deductions-optimization-calculation/employer/{employerId}/quarter/{quarter}
                                Path params: employerId (required), quarter (required)
                                """
                                path_params = {
                                    'employerId': employer_id,
                                    'quarter': quarter,
                                }
                                url = (service.BASE_PATH + '/test-support/delta-target-group-deductions-optimization-calculation/employer/{employerId}/quarter/{quarter}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

        class delta_social_security_calculation:
            class employer_social_security_calculation:
                class by_employer_social_security_calculation_id:
                    @staticmethod
                    async def get(client, employer_social_security_calculation_id, data=None) -> dict:
                        """
                        GET /test-support/delta-social-security-calculation/employer-social-security-calculation/{employerSocialSecurityCalculationId}
                        Path params: employerSocialSecurityCalculationId (required)
                        """
                        path_params = {
                            'employerSocialSecurityCalculationId': employer_social_security_calculation_id,
                        }
                        url = (service.BASE_PATH + '/test-support/delta-social-security-calculation/employer-social-security-calculation/{employerSocialSecurityCalculationId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class employee_agreement_id:
                class by_employee_agreement_id:
                    class wage_period_start_date:
                        class by_start_date:
                            class wage_period_end_date:
                                class by_end_date:
                                    @staticmethod
                                    async def get(client, employee_agreement_id, start_date, end_date, data=None) -> dict:
                                        """
                                        GET /test-support/delta-social-security-calculation/employeeAgreementId/{employeeAgreementId}/wagePeriodStartDate/{startDate}/wagePeriodEndDate/{endDate}
                                        Path params: employeeAgreementId (required), startDate (required), endDate (required)
                                        """
                                        path_params = {
                                            'employeeAgreementId': employee_agreement_id,
                                            'startDate': start_date,
                                            'endDate': end_date,
                                        }
                                        url = (service.BASE_PATH + '/test-support/delta-social-security-calculation/employeeAgreementId/{employeeAgreementId}/wagePeriodStartDate/{startDate}/wagePeriodEndDate/{endDate}').format(**path_params)
                                        query_params = None
                                        return await client.request(
                                            'GET', url, json=data, params=query_params,
                                        )

        class delta_group_insurance_contribution_calculation:
            class group_insurance_contribution_calculation:
                class by_group_insurance_contribution_calculation_id:
                    @staticmethod
                    async def get(client, group_insurance_contribution_calculation_id, data=None) -> dict:
                        """
                        GET /test-support/delta-group-insurance-contribution-calculation/group-insurance-contribution-calculation/{groupInsuranceContributionCalculationId}
                        Path params: groupInsuranceContributionCalculationId (required)
                        """
                        path_params = {
                            'groupInsuranceContributionCalculationId': group_insurance_contribution_calculation_id,
                        }
                        url = (service.BASE_PATH + '/test-support/delta-group-insurance-contribution-calculation/group-insurance-contribution-calculation/{groupInsuranceContributionCalculationId}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class employer:
                class by_employer_id:
                    class quarter:
                        class by_quarter:
                            class employer_class:
                                class by_employer_class_code:
                                    @staticmethod
                                    async def get(client, employer_id, quarter, employer_class_code, data=None) -> dict:
                                        """
                                        GET /test-support/delta-group-insurance-contribution-calculation/employer/{employerId}/quarter/{quarter}/employer-class/{employerClassCode}
                                        Path params: employerId (required), quarter (required), employerClassCode (required)
                                        """
                                        path_params = {
                                            'employerId': employer_id,
                                            'quarter': quarter,
                                            'employerClassCode': employer_class_code,
                                        }
                                        url = (service.BASE_PATH + '/test-support/delta-group-insurance-contribution-calculation/employer/{employerId}/quarter/{quarter}/employer-class/{employerClassCode}').format(**path_params)
                                        query_params = None
                                        return await client.request(
                                            'GET', url, json=data, params=query_params,
                                        )

        class delta_employer_monthly_co2_contribution_calculation:
            class by_employer_monthly_c_o2_contribution_calculation_id:
                @staticmethod
                async def get(client, employer_monthly_c_o2_contribution_calculation_id, data=None) -> dict:
                    """
                    GET /test-support/delta-employer-monthly-co2-contribution-calculation/{employerMonthlyCO2ContributionCalculationId}
                    Path params: employerMonthlyCO2ContributionCalculationId (required)
                    """
                    path_params = {
                        'employerMonthlyCO2ContributionCalculationId': employer_monthly_c_o2_contribution_calculation_id,
                    }
                    url = (service.BASE_PATH + '/test-support/delta-employer-monthly-co2-contribution-calculation/{employerMonthlyCO2ContributionCalculationId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class employer:
                class by_employer_id:
                    class year_month:
                        class by_year_month:
                            @staticmethod
                            async def get(client, employer_id, year_month, data=None) -> dict:
                                """
                                GET /test-support/delta-employer-monthly-co2-contribution-calculation/employer/{employerId}/year-month/{yearMonth}
                                Path params: employerId (required), yearMonth (required)
                                """
                                path_params = {
                                    'employerId': employer_id,
                                    'yearMonth': year_month,
                                }
                                url = (service.BASE_PATH + '/test-support/delta-employer-monthly-co2-contribution-calculation/employer/{employerId}/year-month/{yearMonth}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

        class contribution_deduction_calculations:
            class employer:
                class by_employer_id:
                    class quarter:
                        class by_quarter:
                            @staticmethod
                            async def get(client, employer_id, quarter, data=None) -> dict:
                                """
                                GET /test-support/contribution-deduction-calculations/employer/{employerId}/quarter/{quarter}
                                Path params: employerId (required), quarter (required)
                                """
                                path_params = {
                                    'employerId': employer_id,
                                    'quarter': quarter,
                                }
                                url = (service.BASE_PATH + '/test-support/contribution-deduction-calculations/employer/{employerId}/quarter/{quarter}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

        class co2_contribution_calculations:
            @staticmethod
            async def get(client, employee_agreement_id, year_month, data=None) -> dict:
                """
                GET /test-support/co2-contribution-calculations
                Query params: employeeAgreementId (required), yearMonth (required)
                """
                url = service.BASE_PATH + '/test-support/co2-contribution-calculations'
                query_params = {
                    'employeeAgreementId': employee_agreement_id,
                    'yearMonth': year_month,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if employee_agreement_id is None:
                    raise ValueError('Query parameter "employeeAgreementId" is required')
                if year_month is None:
                    raise ValueError('Query parameter "yearMonth" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )
