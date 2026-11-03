class service:
    BASE_PATH = '/dmfa-declaration-component'
    class test_support:
        class declarations_in_progress:
            @staticmethod
            async def get_find_all__declarations_in_progress(client, data=None) -> dict:
                """
                GET /test-support/declarations-in-progress
                Summary: Find all Declarations in progress
                """
                url = service.BASE_PATH + '/test-support/declarations-in-progress'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            @staticmethod
            async def put_close_declaration_in_progress(client, data=None) -> dict:
                """
                PUT /test-support/declarations-in-progress
                Summary: Close declaration in progress
                """
                url = service.BASE_PATH + '/test-support/declarations-in-progress'
                query_params = None
                return await client.request(
                    'PUT', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "declarationInProgressId": "string"
                # }

        class feedback_files:
            class pid:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/feedback-files/pid
                    """
                    url = service.BASE_PATH + '/test-support/feedback-files/pid'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class noti:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/feedback-files/noti
                    """
                    url = service.BASE_PATH + '/test-support/feedback-files/noti'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class dmno:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/feedback-files/dmno
                    """
                    url = service.BASE_PATH + '/test-support/feedback-files/dmno'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class beware:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/feedback-files/beware
                    """
                    url = service.BASE_PATH + '/test-support/feedback-files/beware'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class acrf:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/feedback-files/acrf
                    """
                    url = service.BASE_PATH + '/test-support/feedback-files/acrf'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class events:
            class target_group_deductions_calculated_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/target-group-deductions-calculated-event
                    """
                    url = service.BASE_PATH + '/test-support/events/target-group-deductions-calculated-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "targetGroupDeductionsCalculationId": "string",
                    #     "employerId": "string",
                    #     "year": 0,
                    #     "quarter": 0,
                    #     "processMetadata": {
                    #         "processName": "string",
                    #         "processId": "string"
                    #     }
                    # }

            class structural_employment_period_changed_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/structural-employment-period-changed-event
                    """
                    url = service.BASE_PATH + '/test-support/events/structural-employment-period-changed-event'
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

            class structural_employee_agreement_cancelled_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/structural-employee-agreement-cancelled-event
                    """
                    url = service.BASE_PATH + '/test-support/events/structural-employee-agreement-cancelled-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "agreementId": "string"
                    # }

            class ssin_changed_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/ssin-changed-event
                    """
                    url = service.BASE_PATH + '/test-support/events/ssin-changed-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "personId": "string",
                    #     "ssin": "string"
                    # }

            class positive_noti_feedback:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/positive-noti-feedback
                    """
                    url = service.BASE_PATH + '/test-support/events/positive-noti-feedback'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "notiFeedbackId": "string",
                    #     "name": "string",
                    #     "creationDateTime": "string",
                    #     "referenceNumber": "string",
                    #     "anomalyReports": [
                    #         {
                    #             "errorId": "string",
                    #             "anomalyClass": "string",
                    #             "anomalyLabel": "string",
                    #             "path": {},
                    #             "systemCorrection": {
                    #                 "correctionType": "string",
                    #                 "blockActions": [
                    #                     {
                    #                         "properties": {},
                    #                         "dataValues": {}
                    #                     }
                    #                 ]
                    #             }
                    #         }
                    #     ],
                    #     "declarationForNssoId": "string",
                    #     "employerId": "string"
                    # }

            class positive_acrf_feedback:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/positive-acrf-feedback
                    """
                    url = service.BASE_PATH + '/test-support/events/positive-acrf-feedback'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "acrfFeedbackId": "string",
                    #     "name": "string",
                    #     "creationDateTime": "string",
                    #     "referenceNumber": "string",
                    #     "declarationForNssoId": "string",
                    #     "employerId": "string"
                    # }

            class pid_feedback:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/pid-feedback
                    """
                    url = service.BASE_PATH + '/test-support/events/pid-feedback'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "pidFeedbackId": "string",
                    #     "declarationForNssoId": "string",
                    #     "employerId": "string",
                    #     "declarationReference": "string",
                    #     "name": "string",
                    #     "creationDateTime": "string",
                    #     "referenceNumber": "string",
                    #     "pid": 0,
                    #     "companyVehicles": [
                    #         {
                    #             "licencePlate": "string",
                    #             "versionNumber": 0
                    #         }
                    #     ],
                    #     "contributionsUnrelatedToNaturalPerson": [
                    #         {
                    #             "employerClass": "string",
                    #             "workerCode": "string",
                    #             "versionNumber": 0
                    #         }
                    #     ],
                    #     "naturalPersons": [
                    #         {
                    #             "userReference": "string",
                    #             "pid": 0,
                    #             "declaredPid": 0,
                    #             "declaredVersionNumber": 0,
                    #             "workerRecords": [
                    #                 {
                    #                     "userReference": "string",
                    #                     "versionNumber": 0,
                    #                     "occupations": [
                    #                         {
                    #                             "userReference": "string",
                    #                             "versionNumber": 0
                    #                         }
                    #                     ]
                    #                 }
                    #             ]
                    #         }
                    #     ],
                    #     "employerCompensation": {
                    #         "compensationCode": "string",
                    #         "versionNumber": 0
                    #     }
                    # }

            class nsso_message_delivered:
                @staticmethod
                async def post(client, nsso_message_id, nsso_file_name, data=None) -> dict:
                    """
                    POST /test-support/events/nsso-message-delivered
                    Query params: nssoMessageId (required), nssoFileName (required)
                    """
                    url = service.BASE_PATH + '/test-support/events/nsso-message-delivered'
                    query_params = {
                        'nssoMessageId': nsso_message_id,
                        'nssoFileName': nsso_file_name,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if nsso_message_id is None:
                        raise ValueError('Query parameter "nssoMessageId" is required')
                    if nsso_file_name is None:
                        raise ValueError('Query parameter "nssoFileName" is required')
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class negative_noti_feedback:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/negative-noti-feedback
                    """
                    url = service.BASE_PATH + '/test-support/events/negative-noti-feedback'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "notiFeedbackId": "string",
                    #     "name": "string",
                    #     "creationDateTime": "string",
                    #     "referenceNumber": "string",
                    #     "anomalyReports": [
                    #         {
                    #             "errorId": "string",
                    #             "anomalyClass": "string",
                    #             "anomalyLabel": "string",
                    #             "path": {},
                    #             "systemCorrection": {
                    #                 "correctionType": "string",
                    #                 "blockActions": [
                    #                     {
                    #                         "properties": {},
                    #                         "dataValues": {}
                    #                     }
                    #                 ]
                    #             }
                    #         }
                    #     ],
                    #     "declarationForNssoId": "string",
                    #     "employerId": "string"
                    # }

            class negative_acrf_feedback:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/negative-acrf-feedback
                    """
                    url = service.BASE_PATH + '/test-support/events/negative-acrf-feedback'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "acrfFeedbackId": "string",
                    #     "name": "string",
                    #     "creationDateTime": "string",
                    #     "referenceNumber": "string",
                    #     "declarationForNssoId": "string",
                    #     "employerId": "string"
                    # }

            class managing_director_agreement_created_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/managing-director-agreement-created-event
                    """
                    url = service.BASE_PATH + '/test-support/events/managing-director-agreement-created-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "agreementId": "string",
                    #     "personId": "string",
                    #     "essReference": "string"
                    # }

            class employee_name_changed_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/employee-name-changed-event
                    """
                    url = service.BASE_PATH + '/test-support/events/employee-name-changed-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "personId": "string",
                    #     "firstName": "string",
                    #     "lastName": "string"
                    # }

            class dmno_feedback:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/dmno-feedback
                    """
                    url = service.BASE_PATH + '/test-support/events/dmno-feedback'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "referenceNumber": "string",
                    #     "spontaneousModificationByNsso": true
                    # }

            class complete_wage_finalization_validated_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/complete-wage-finalization-validated-event
                    """
                    url = service.BASE_PATH + '/test-support/events/complete-wage-finalization-validated-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "completeWageFinalizationId": "string",
                    #     "companyId": "string",
                    #     "completeWageFinalizationsForPersons": [
                    #         {
                    #             "personId": "string",
                    #             "wageCalculations": [
                    #                 {
                    #                     "wageCalculationId": "string",
                    #                     "agreementId": "string",
                    #                     "wagePeriod": {
                    #                         "startDate": "string",
                    #                         "endDate": "string"
                    #                     }
                    #                 }
                    #             ]
                    #         }
                    #     ]
                    # }

            class complete_wage_finalization_finalized_event:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/complete-wage-finalization-finalized-event
                    """
                    url = service.BASE_PATH + '/test-support/events/complete-wage-finalization-finalized-event'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "completeWageFinalizationId": "string",
                    #     "companyId": "string"
                    # }

            class bundle_acrf_feedback:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/bundle-acrf-feedback
                    """
                    url = service.BASE_PATH + '/test-support/events/bundle-acrf-feedback'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "bundleId": "string",
                    #     "positive": true,
                    #     "name": "string",
                    #     "creationDateTime": "string",
                    #     "referenceNumber": "string"
                    # }

            class beware_feedback:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/beware-feedback
                    """
                    url = service.BASE_PATH + '/test-support/events/beware-feedback'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "bewareFeedbackId": "string",
                    #     "employerId": "string",
                    #     "name": "string",
                    #     "creationDateTime": "string",
                    #     "referenceNumber": "string",
                    #     "processedCorrections": [
                    #         {
                    #             "year": 0,
                    #             "quarter": 0,
                    #             "contributionTotalAmount": 0.0,
                    #             "accountUpdateReportParticipation": true,
                    #             "declarationForNssoQuarterReferences": [
                    #                 {
                    #                     "dmnoReference": "string",
                    #                     "dmfaDeclarationId": "string",
                    #                     "declarationForNssoId": "string",
                    #                     "dmnoAmount": 0.0
                    #                 }
                    #             ],
                    #             "spontaneousModificationByNssoQuarterReferences": [
                    #                 {
                    #                     "dmnoReference": "string",
                    #                     "dmfaDeclarationId": "string",
                    #                     "spontaneousModificationByNssoId": "string",
                    #                     "dmnoAmount": 0.0
                    #                 }
                    #             ],
                    #             "dmnoReferences": [
                    #                 "string"
                    #             ]
                    #         }
                    #     ]
                    # }

        class employer_compensation_calculations:
            @staticmethod
            async def get_find_all_employer_compensation_calculations(client, data=None) -> dict:
                """
                GET /test-support/employer-compensation-calculations
                Summary: Find all employer compensation calculations
                """
                url = service.BASE_PATH + '/test-support/employer-compensation-calculations'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            @staticmethod
            async def post_create_employer_compensation_calculation(client, data=None) -> dict:
                """
                POST /test-support/employer-compensation-calculations
                Summary: Create employer compensation calculation
                """
                url = service.BASE_PATH + '/test-support/employer-compensation-calculations'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "essReference": "string",
                #     "quarter": "string",
                #     "amount": 0.0
                # }

        class bundles:
            @staticmethod
            async def get_find_all_bundles(client, data=None) -> dict:
                """
                GET /test-support/bundles
                Summary: Find all bundles
                """
                url = service.BASE_PATH + '/test-support/bundles'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            @staticmethod
            async def post_create_bundle(client, data=None) -> dict:
                """
                POST /test-support/bundles
                Summary: Create bundle
                """
                url = service.BASE_PATH + '/test-support/bundles'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "quarter": "string",
                #     "type": "string"
                # }

            class by_id:
                @staticmethod
                async def get_get_bundle__x_m_l_by_id(client, id, data=None) -> dict:
                    """
                    GET /test-support/bundles/{id}
                    Summary: Get bundle XML by id
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/test-support/bundles/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class rejected:
                @staticmethod
                async def get_get_rejected_bundles(client, data=None) -> dict:
                    """
                    GET /test-support/bundles/rejected
                    Summary: Get rejected bundles
                    """
                    url = service.BASE_PATH + '/test-support/bundles/rejected'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class latest_situation_at_nsso:
            @staticmethod
            async def get_find_latest_situation_at__n_s_s_o_by_employer_id_and_quarter(client, get_latest_situation_at_nsso_request_t_o, data=None) -> dict:
                """
                GET /test-support/latest-situation-at-nsso
                Summary: Find latest situation at NSSO by employer id and quarter
                Query params: getLatestSituationAtNssoRequestTO (required)
                """
                url = service.BASE_PATH + '/test-support/latest-situation-at-nsso'
                query_params = {
                    'getLatestSituationAtNssoRequestTO': get_latest_situation_at_nsso_request_t_o,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if get_latest_situation_at_nsso_request_t_o is None:
                    raise ValueError('Query parameter "getLatestSituationAtNssoRequestTO" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class flexi_wage_declaration:
            @staticmethod
            async def get_find_all__flexi_wage_declarations(client, data=None) -> dict:
                """
                GET /test-support/flexi-wage-declaration
                Summary: Find all Flexi wage declarations
                """
                url = service.BASE_PATH + '/test-support/flexi-wage-declaration'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class declarations_for_nsso:
            @staticmethod
            async def get_find_all__declarations_for__n_s_s_o(client, data=None) -> dict:
                """
                GET /test-support/declarations-for-nsso
                Summary: Find all Declarations for NSSO
                """
                url = service.BASE_PATH + '/test-support/declarations-for-nsso'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class declarations_for_nsso_content:
            @staticmethod
            async def get_find_all__declarations_for__n_s_s_o_content(client, data=None) -> dict:
                """
                GET /test-support/declarations-for-nsso-content
                Summary: Find all Declarations for NSSO content
                """
                url = service.BASE_PATH + '/test-support/declarations-for-nsso-content'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

        class declaration_employees:
            @staticmethod
            async def get_find_all__declaration__employees(client, data=None) -> dict:
                """
                GET /test-support/declaration-employees
                Summary: Find all Declaration Employees
                """
                url = service.BASE_PATH + '/test-support/declaration-employees'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_declaration_in_progress_id:
                @staticmethod
                async def get_find__declaration__employees_by_declaration_in_progress_id(client, declaration_in_progress_id, data=None) -> dict:
                    """
                    GET /test-support/declaration-employees/{declarationInProgressId}
                    Summary: Find Declaration Employees by declarationInProgressId
                    Query params: declarationInProgressId (required)
                    """
                    url = service.BASE_PATH + '/test-support/declaration-employees/{declarationInProgressId}'
                    query_params = {
                        'declarationInProgressId': declaration_in_progress_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if declaration_in_progress_id is None:
                        raise ValueError('Query parameter "declarationInProgressId" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class contribution_and_deduction_calculation:
            class employer_id:
                class by_employer_id:
                    class quarter:
                        class by_quarter:
                            @staticmethod
                            async def get_find__contribution_and_deduction_calculations_by_employer_id_and_quarter(client, employer_id, quarter, data=None) -> dict:
                                """
                                GET /test-support/contribution-and-deduction-calculation/employerId/{employerId}/quarter/{quarter}
                                Summary: Find ContributionAndDeductionCalculations by employerId and quarter
                                Path params: employerId (required), quarter (required)
                                """
                                path_params = {
                                    'employerId': employer_id,
                                    'quarter': quarter,
                                }
                                url = (service.BASE_PATH + '/test-support/contribution-and-deduction-calculation/employerId/{employerId}/quarter/{quarter}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

        class completeness_checks:
            @staticmethod
            async def get_find_all__completeness_check(client, data=None) -> dict:
                """
                GET /test-support/completeness-checks
                Summary: Find all CompletenessCheck
                """
                url = service.BASE_PATH + '/test-support/completeness-checks'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class employer_id:
                class by_employer_id:
                    class quarter:
                        class by_quarter:
                            @staticmethod
                            async def get_find__completeness_check_by_employer_id_and_quarter(client, employer_id, quarter, data=None) -> dict:
                                """
                                GET /test-support/completeness-checks/employerId/{employerId}/quarter/{quarter}
                                Summary: Find CompletenessCheck by employerId and quarter
                                Path params: employerId (required), quarter (required)
                                """
                                path_params = {
                                    'employerId': employer_id,
                                    'quarter': quarter,
                                }
                                url = (service.BASE_PATH + '/test-support/completeness-checks/employerId/{employerId}/quarter/{quarter}').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'GET', url, json=data, params=query_params,
                                )

    class pid_feedback_with_status_parked:
        class process:
            class by_declaration_for_nsso_reference:
                @staticmethod
                async def put(client, declaration_for_nsso_reference, data=None) -> dict:
                    """
                    PUT /pid-feedback-with-status-parked/process/{declarationForNssoReference}
                    Path params: declarationForNssoReference (required)
                    """
                    path_params = {
                        'declarationForNssoReference': declaration_for_nsso_reference,
                    }
                    url = (service.BASE_PATH + '/pid-feedback-with-status-parked/process/{declarationForNssoReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )

        class declarations:
            @staticmethod
            async def get(client, pageable, data=None) -> dict:
                """
                GET /pid-feedback-with-status-parked/declarations
                Query params: pageable (required)
                """
                url = service.BASE_PATH + '/pid-feedback-with-status-parked/declarations'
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

    class exclude_from_bundling:
        class by_id:
            @staticmethod
            async def put(client, id, data=None) -> dict:
                """
                PUT /exclude-from-bundling/{id}
                Path params: id (required)
                """
                path_params = {
                    'id': id,
                }
                url = (service.BASE_PATH + '/exclude-from-bundling/{id}').format(**path_params)
                query_params = None
                return await client.request(
                    'PUT', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "exclude": true
                # }

    class dmno_feedback_with_status_received:
        class process:
            class by_declaration_id:
                @staticmethod
                async def put(client, declaration_id, data=None) -> dict:
                    """
                    PUT /dmno-feedback-with-status-received/process/{declarationId}
                    Path params: declarationId (required)
                    """
                    path_params = {
                        'declarationId': declaration_id,
                    }
                    url = (service.BASE_PATH + '/dmno-feedback-with-status-received/process/{declarationId}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "dmnoType": "string"
                    # }

        class declarations:
            @staticmethod
            async def get(client, pageable, data=None) -> dict:
                """
                GET /dmno-feedback-with-status-received/declarations
                Query params: pageable (required)
                """
                url = service.BASE_PATH + '/dmno-feedback-with-status-received/declarations'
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

    class dmno_feedback_with_status_parked:
        class process:
            class by_declaration_for_nsso_reference:
                @staticmethod
                async def put(client, declaration_for_nsso_reference, data=None) -> dict:
                    """
                    PUT /dmno-feedback-with-status-parked/process/{declarationForNssoReference}
                    Path params: declarationForNssoReference (required)
                    """
                    path_params = {
                        'declarationForNssoReference': declaration_for_nsso_reference,
                    }
                    url = (service.BASE_PATH + '/dmno-feedback-with-status-parked/process/{declarationForNssoReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )

        class declarations:
            @staticmethod
            async def get(client, pageable, data=None) -> dict:
                """
                GET /dmno-feedback-with-status-parked/declarations
                Query params: pageable (required)
                """
                url = service.BASE_PATH + '/dmno-feedback-with-status-parked/declarations'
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

    class dmfa_todo:
        @staticmethod
        async def put_update_the_status_of_a_dmfa_todo_for_a_declaration_in_progress_to_solved(client, data=None) -> dict:
            """
            PUT /dmfa-todo
            Summary: Update the status of a dmfa todo for a declaration in progress to solved
            """
            url = service.BASE_PATH + '/dmfa-todo'
            query_params = None
            return await client.request(
                'PUT', url, json=data, params=query_params,
            )
            # Example request body:
            # {
            #     "todoId": "string",
            #     "essReference": "string"
            # }

        class by_declaration_in_progress_id:
            @staticmethod
            async def get_get_all_dmfa_todos_for_a_declaration_in_progress(client, declaration_in_progress_id, data=None) -> dict:
                """
                GET /dmfa-todo/{declarationInProgressId}
                Summary: Get all dmfa todos for a declaration in progress
                Path params: declarationInProgressId (required)
                """
                path_params = {
                    'declarationInProgressId': declaration_in_progress_id,
                }
                url = (service.BASE_PATH + '/dmfa-todo/{declarationInProgressId}').format(**path_params)
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

    class dmfa_declarations_in_progress:
        class by_id:
            @staticmethod
            async def put(client, id, data=None) -> dict:
                """
                PUT /dmfa-declarations-in-progress/{id}
                Path params: id (required)
                """
                path_params = {
                    'id': id,
                }
                url = (service.BASE_PATH + '/dmfa-declarations-in-progress/{id}').format(**path_params)
                query_params = None
                return await client.request(
                    'PUT', url, json=data, params=query_params,
                )

            class worker_records:
                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /dmfa-declarations-in-progress/{id}/worker-records
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/dmfa-declarations-in-progress/{id}/worker-records').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class contributions_unrelated_to_np:
                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /dmfa-declarations-in-progress/{id}/contributions-unrelated-to-np
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/dmfa-declarations-in-progress/{id}/contributions-unrelated-to-np').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class company_cars:
                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /dmfa-declarations-in-progress/{id}/company-cars
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/dmfa-declarations-in-progress/{id}/company-cars').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class basic_information:
                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /dmfa-declarations-in-progress/{id}/basic-information
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/dmfa-declarations-in-progress/{id}/basic-information').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class manual_creation:
            @staticmethod
            async def post_manually_create_a_new_declaration_in_progress___for_operator_ui_(client, data=None) -> dict:
                """
                POST /dmfa-declarations-in-progress/manual-creation
                Summary: Manually create a new declaration in progress. For operator-ui.
                """
                url = service.BASE_PATH + '/dmfa-declarations-in-progress/manual-creation'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "quarter": "string",
                #     "essReference": "string"
                # }

        @staticmethod
        async def get(client, pageable, quarter_year=None, quarter_ordinal=None, ess_reference=None, is_original=None, completeness_check_passed=None, has_active_dmfa_todos=None, data=None) -> dict:
            """
            GET /dmfa-declarations-in-progress
            Query params: quarterYear (optional), quarterOrdinal (optional), essReference (optional), isOriginal (optional), completenessCheckPassed (optional), hasActiveDmfaTodos (optional), pageable (required)
            """
            url = service.BASE_PATH + '/dmfa-declarations-in-progress'
            query_params = {
                'quarterYear': quarter_year,
                'quarterOrdinal': quarter_ordinal,
                'essReference': ess_reference,
                'isOriginal': is_original,
                'completenessCheckPassed': completeness_check_passed,
                'hasActiveDmfaTodos': has_active_dmfa_todos,
                'pageable': pageable,
            }
            # Remove optional query params with None
            query_params = {k: v for k, v in query_params.items() if v is not None} or None
            if pageable is None:
                raise ValueError('Query parameter "pageable" is required')
            return await client.request(
                'GET', url, json=data, params=query_params,
            )

        class worker_record_details:
            @staticmethod
            async def get(client, declaration_employee_id, employer_class, worker_code, data=None) -> dict:
                """
                GET /dmfa-declarations-in-progress/worker-record-details
                Query params: declarationEmployeeId (required), employerClass (required), workerCode (required)
                """
                url = service.BASE_PATH + '/dmfa-declarations-in-progress/worker-record-details'
                query_params = {
                    'declarationEmployeeId': declaration_employee_id,
                    'employerClass': employer_class,
                    'workerCode': worker_code,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if declaration_employee_id is None:
                    raise ValueError('Query parameter "declarationEmployeeId" is required')
                if employer_class is None:
                    raise ValueError('Query parameter "employerClass" is required')
                if worker_code is None:
                    raise ValueError('Query parameter "workerCode" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class student_contribution:
                @staticmethod
                async def get(client, declaration_employee_id, employer_class, worker_code, data=None) -> dict:
                    """
                    GET /dmfa-declarations-in-progress/worker-record-details/student-contribution
                    Query params: declarationEmployeeId (required), employerClass (required), workerCode (required)
                    """
                    url = service.BASE_PATH + '/dmfa-declarations-in-progress/worker-record-details/student-contribution'
                    query_params = {
                        'declarationEmployeeId': declaration_employee_id,
                        'employerClass': employer_class,
                        'workerCode': worker_code,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if declaration_employee_id is None:
                        raise ValueError('Query parameter "declarationEmployeeId" is required')
                    if employer_class is None:
                        raise ValueError('Query parameter "employerClass" is required')
                    if worker_code is None:
                        raise ValueError('Query parameter "workerCode" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class occupations:
                @staticmethod
                async def get(client, declaration_employee_id, employer_class, worker_code, data=None) -> dict:
                    """
                    GET /dmfa-declarations-in-progress/worker-record-details/occupations
                    Query params: declarationEmployeeId (required), employerClass (required), workerCode (required)
                    """
                    url = service.BASE_PATH + '/dmfa-declarations-in-progress/worker-record-details/occupations'
                    query_params = {
                        'declarationEmployeeId': declaration_employee_id,
                        'employerClass': employer_class,
                        'workerCode': worker_code,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if declaration_employee_id is None:
                        raise ValueError('Query parameter "declarationEmployeeId" is required')
                    if employer_class is None:
                        raise ValueError('Query parameter "employerClass" is required')
                    if worker_code is None:
                        raise ValueError('Query parameter "workerCode" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class occupation_details:
                @staticmethod
                async def get(client, declaration_employee_id, employer_class, worker_code, joint_committee, contract_type, establishment_unit, working_days_system, mean_working_hours, ref_mean_working_hours, reorganisation_measure, ess_reference, start_date, end_date, retired, data=None) -> dict:
                    """
                    GET /dmfa-declarations-in-progress/worker-record-details/occupation-details
                    Query params: declarationEmployeeId (required), employerClass (required), workerCode (required), jointCommittee (required), contractType (required), establishmentUnit (required), workingDaysSystem (required), meanWorkingHours (required), refMeanWorkingHours (required), reorganisationMeasure (required), essReference (required), startDate (required), endDate (required), retired (required)
                    """
                    url = service.BASE_PATH + '/dmfa-declarations-in-progress/worker-record-details/occupation-details'
                    query_params = {
                        'declarationEmployeeId': declaration_employee_id,
                        'employerClass': employer_class,
                        'workerCode': worker_code,
                        'jointCommittee': joint_committee,
                        'contractType': contract_type,
                        'establishmentUnit': establishment_unit,
                        'workingDaysSystem': working_days_system,
                        'meanWorkingHours': mean_working_hours,
                        'refMeanWorkingHours': ref_mean_working_hours,
                        'reorganisationMeasure': reorganisation_measure,
                        'essReference': ess_reference,
                        'startDate': start_date,
                        'endDate': end_date,
                        'retired': retired,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if declaration_employee_id is None:
                        raise ValueError('Query parameter "declarationEmployeeId" is required')
                    if employer_class is None:
                        raise ValueError('Query parameter "employerClass" is required')
                    if worker_code is None:
                        raise ValueError('Query parameter "workerCode" is required')
                    if joint_committee is None:
                        raise ValueError('Query parameter "jointCommittee" is required')
                    if contract_type is None:
                        raise ValueError('Query parameter "contractType" is required')
                    if establishment_unit is None:
                        raise ValueError('Query parameter "establishmentUnit" is required')
                    if working_days_system is None:
                        raise ValueError('Query parameter "workingDaysSystem" is required')
                    if mean_working_hours is None:
                        raise ValueError('Query parameter "meanWorkingHours" is required')
                    if ref_mean_working_hours is None:
                        raise ValueError('Query parameter "refMeanWorkingHours" is required')
                    if reorganisation_measure is None:
                        raise ValueError('Query parameter "reorganisationMeasure" is required')
                    if ess_reference is None:
                        raise ValueError('Query parameter "essReference" is required')
                    if start_date is None:
                        raise ValueError('Query parameter "startDate" is required')
                    if end_date is None:
                        raise ValueError('Query parameter "endDate" is required')
                    if retired is None:
                        raise ValueError('Query parameter "retired" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class deductions:
                @staticmethod
                async def get(client, declaration_employee_id, employer_class, worker_code, data=None) -> dict:
                    """
                    GET /dmfa-declarations-in-progress/worker-record-details/deductions
                    Query params: declarationEmployeeId (required), employerClass (required), workerCode (required)
                    """
                    url = service.BASE_PATH + '/dmfa-declarations-in-progress/worker-record-details/deductions'
                    query_params = {
                        'declarationEmployeeId': declaration_employee_id,
                        'employerClass': employer_class,
                        'workerCode': worker_code,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if declaration_employee_id is None:
                        raise ValueError('Query parameter "declarationEmployeeId" is required')
                    if employer_class is None:
                        raise ValueError('Query parameter "employerClass" is required')
                    if worker_code is None:
                        raise ValueError('Query parameter "workerCode" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class contributions:
                @staticmethod
                async def get(client, declaration_employee_id, employer_class, worker_code, data=None) -> dict:
                    """
                    GET /dmfa-declarations-in-progress/worker-record-details/contributions
                    Query params: declarationEmployeeId (required), employerClass (required), workerCode (required)
                    """
                    url = service.BASE_PATH + '/dmfa-declarations-in-progress/worker-record-details/contributions'
                    query_params = {
                        'declarationEmployeeId': declaration_employee_id,
                        'employerClass': employer_class,
                        'workerCode': worker_code,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if declaration_employee_id is None:
                        raise ValueError('Query parameter "declarationEmployeeId" is required')
                    if employer_class is None:
                        raise ValueError('Query parameter "employerClass" is required')
                    if worker_code is None:
                        raise ValueError('Query parameter "workerCode" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

    class bundles:
        class by_reference:
            @staticmethod
            async def get_get_bundle__x_m_l_by_reference(client, reference, data=None) -> dict:
                """
                GET /bundles/{reference}
                Summary: Get bundle XML by reference
                Path params: reference (required)
                """
                path_params = {
                    'reference': reference,
                }
                url = (service.BASE_PATH + '/bundles/{reference}').format(**path_params)
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            @staticmethod
            async def put_recreate__bundle_by_reference(client, reference, data=None) -> dict:
                """
                PUT /bundles/{reference}
                Summary: Recreate Bundle by reference
                Path params: reference (required)
                """
                path_params = {
                    'reference': reference,
                }
                url = (service.BASE_PATH + '/bundles/{reference}').format(**path_params)
                query_params = None
                return await client.request(
                    'PUT', url, json=data, params=query_params,
                )

        @staticmethod
        async def post_create_original_bundle(client, data=None) -> dict:
            """
            POST /bundles
            Summary: Create original bundle
            """
            url = service.BASE_PATH + '/bundles'
            query_params = None
            return await client.request(
                'POST', url, json=data, params=query_params,
            )
            # Example request body:
            # {
            #     "quarter": 20201
            # }

        class update:
            @staticmethod
            async def post_create_update_bundle(client, data=None) -> dict:
                """
                POST /bundles/update
                Summary: Create update bundle
                """
                url = service.BASE_PATH + '/bundles/update'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "quarter": 20201
                # }

        class rejected:
            @staticmethod
            async def get_get_rejected_bundles(client, pageable, data=None) -> dict:
                """
                GET /bundles/rejected
                Summary: Get rejected bundles
                Query params: pageable (required)
                """
                url = service.BASE_PATH + '/bundles/rejected'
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

    class employer_compensation:
        @staticmethod
        async def post(client, data=None) -> dict:
            """
            POST /employer-compensation
            """
            url = service.BASE_PATH + '/employer-compensation'
            query_params = None
            return await client.request(
                'POST', url, json=data, params=query_params,
            )
            # Example request body:
            # {
            #     "quarter": 20201,
            #     "essReference": "Employer123",
            #     "amount": 2000.0
            # }

    class consultation_answer_request:
        @staticmethod
        async def post(client, data=None) -> dict:
            """
            POST /consultation-answer-request
            """
            url = service.BASE_PATH + '/consultation-answer-request'
            query_params = None
            return await client.request(
                'POST', url, json=data, params=query_params,
            )
            # Example request body:
            # {
            #     "essReference": "Acerta"
            # }

    class spontaneous_modification_by_nsso:
        class by_id:
            class feedback:
                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /spontaneous-modification-by-nsso/{id}/feedback
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/spontaneous-modification-by-nsso/{id}/feedback').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class by_nsso_feedback_name:
                    @staticmethod
                    async def get(client, id, nsso_feedback_name, data=None) -> dict:
                        """
                        GET /spontaneous-modification-by-nsso/{id}/feedback/{nssoFeedbackName}
                        Path params: id (required), nssoFeedbackName (required)
                        """
                        path_params = {
                            'id': id,
                            'nssoFeedbackName': nsso_feedback_name,
                        }
                        url = (service.BASE_PATH + '/spontaneous-modification-by-nsso/{id}/feedback/{nssoFeedbackName}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class basic_information:
                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /spontaneous-modification-by-nsso/{id}/basic-information
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/spontaneous-modification-by-nsso/{id}/basic-information').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

    class latest_situation_at_nsso:
        @staticmethod
        async def get(client, quarter_year=None, quarter_ordinal=None, ess_reference=None, data=None) -> dict:
            """
            GET /latest-situation-at-nsso
            Query params: quarterYear (optional), quarterOrdinal (optional), essReference (optional)
            """
            url = service.BASE_PATH + '/latest-situation-at-nsso'
            query_params = {
                'quarterYear': quarter_year,
                'quarterOrdinal': quarter_ordinal,
                'essReference': ess_reference,
            }
            # Remove optional query params with None
            query_params = {k: v for k, v in query_params.items() if v is not None} or None
            return await client.request(
                'GET', url, json=data, params=query_params,
            )

    class dmfa_nsso_declarations:
        @staticmethod
        async def get(client, pageable, quarter_year=None, quarter_ordinal=None, ess_reference=None, type=None, status=None, data=None) -> dict:
            """
            GET /dmfa-nsso-declarations
            Query params: quarterYear (optional), quarterOrdinal (optional), essReference (optional), type (optional), status (optional), pageable (required)
            """
            url = service.BASE_PATH + '/dmfa-nsso-declarations'
            query_params = {
                'quarterYear': quarter_year,
                'quarterOrdinal': quarter_ordinal,
                'essReference': ess_reference,
                'type': type,
                'status': status,
                'pageable': pageable,
            }
            # Remove optional query params with None
            query_params = {k: v for k, v in query_params.items() if v is not None} or None
            if pageable is None:
                raise ValueError('Query parameter "pageable" is required')
            return await client.request(
                'GET', url, json=data, params=query_params,
            )

        class statuses:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /dmfa-nsso-declarations/statuses
                """
                url = service.BASE_PATH + '/dmfa-nsso-declarations/statuses'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

    class dmfa_flexi_wage_declarations:
        @staticmethod
        async def get(client, pageable, wage_period=None, employee_agreement_ess_reference=None, employer_ess_reference=None, inss=None, data=None) -> dict:
            """
            GET /dmfa-flexi-wage-declarations
            Query params: wagePeriod (optional), employeeAgreementEssReference (optional), employerEssReference (optional), inss (optional), pageable (required)
            """
            url = service.BASE_PATH + '/dmfa-flexi-wage-declarations'
            query_params = {
                'wagePeriod': wage_period,
                'employeeAgreementEssReference': employee_agreement_ess_reference,
                'employerEssReference': employer_ess_reference,
                'inss': inss,
                'pageable': pageable,
            }
            # Remove optional query params with None
            query_params = {k: v for k, v in query_params.items() if v is not None} or None
            if pageable is None:
                raise ValueError('Query parameter "pageable" is required')
            return await client.request(
                'GET', url, json=data, params=query_params,
            )

        class by_flexi_wage_declaration_id:
            class feedback:
                @staticmethod
                async def get(client, flexi_wage_declaration_id, data=None) -> dict:
                    """
                    GET /dmfa-flexi-wage-declarations/{flexiWageDeclarationId}/feedback
                    Path params: flexiWageDeclarationId (required)
                    """
                    path_params = {
                        'flexiWageDeclarationId': flexi_wage_declaration_id,
                    }
                    url = (service.BASE_PATH + '/dmfa-flexi-wage-declarations/{flexiWageDeclarationId}/feedback').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

    class dmfa_flexi_wage_declaration_files:
        class by_flexi_wage_declaration_id:
            @staticmethod
            async def get(client, flexi_wage_declaration_id, data=None) -> dict:
                """
                GET /dmfa-flexi-wage-declaration-files/{flexiWageDeclarationId}
                Path params: flexiWageDeclarationId (required)
                """
                path_params = {
                    'flexiWageDeclarationId': flexi_wage_declaration_id,
                }
                url = (service.BASE_PATH + '/dmfa-flexi-wage-declaration-files/{flexiWageDeclarationId}').format(**path_params)
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

    class dmfa_declarations_for_nsso:
        class by_id:
            class feedback:
                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /dmfa-declarations-for-nsso/{id}/feedback
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/dmfa-declarations-for-nsso/{id}/feedback').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class by_nsso_feedback_name:
                    @staticmethod
                    async def get(client, id, nsso_feedback_name, data=None) -> dict:
                        """
                        GET /dmfa-declarations-for-nsso/{id}/feedback/{nssoFeedbackName}
                        Path params: id (required), nssoFeedbackName (required)
                        """
                        path_params = {
                            'id': id,
                            'nssoFeedbackName': nsso_feedback_name,
                        }
                        url = (service.BASE_PATH + '/dmfa-declarations-for-nsso/{id}/feedback/{nssoFeedbackName}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class errors:
                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /dmfa-declarations-for-nsso/{id}/errors
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/dmfa-declarations-for-nsso/{id}/errors').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class basic_information:
                @staticmethod
                async def get(client, id, data=None) -> dict:
                    """
                    GET /dmfa-declarations-for-nsso/{id}/basic-information
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/dmfa-declarations-for-nsso/{id}/basic-information').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

    class dmfa_declarations_for_nsso_content:
        class by_id:
            @staticmethod
            async def get(client, id, data=None) -> dict:
                """
                GET /dmfa-declarations-for-nsso-content/{id}
                Path params: id (required)
                """
                path_params = {
                    'id': id,
                }
                url = (service.BASE_PATH + '/dmfa-declarations-for-nsso-content/{id}').format(**path_params)
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )
