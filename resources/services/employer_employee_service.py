class service:
    BASE_PATH = '/employer-employee-service'
    class v4:
        class structural_employee_agreements:
            class by_id:
                class working_times:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/working-times
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/working-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "workingTimes": [
                        #         {
                        #             "period": null,
                        #             "referenceDate": "2020-01-06",
                        #             "fullTimeWeeklyWorkingHours": 40.0,
                        #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                        #             "days": [
                        #                 {
                        #                     "dayNumber": 1,
                        #                     "employmentHours": 8.0,
                        #                     "careerBreaks": [
                        #                         {
                        #                             "type": "PART_TIME_PARENTAL_LEAVE",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "workSuspensions": [
                        #                         {
                        #                             "type": "WORK_SUSPENSION_MATERNITY",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                        #                 }
                        #             ]
                        #         }
                        #     ]
                        # }

                class transferred_wages_and_performances:
                    class synchronize:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v4/structural-employee-agreements/{id}/transferred-wages-and-performances/synchronize
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/transferred-wages-and-performances/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "calculatedWageElementsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "calculatedWageElements": [
                            #                 {
                            #                     "code": "0100",
                            #                     "amount": 2100,
                            #                     "units": 20,
                            #                     "amountBasedOnEmploymentFraction": 9700
                            #                 }
                            #             ]
                            #         }
                            #     ],
                            #     "basicWagePartsByPeriod": [
                            #         {
                            #             "period": null,
                            #             "basicWagePart": {
                            #                 "fullTimeBasicWage": 160.0,
                            #                 "wageType": "MONTHLY_WAGE"
                            #             }
                            #         }
                            #     ],
                            #     "calculatedPerformancesByDay": {},
                            #     "baremicTaxableWagesByPeriods": [
                            #         {
                            #             "period": null,
                            #             "baremicTaxableWages": {
                            #                 "baremicTaxedWage": 190.0,
                            #                 "annualBaremicTaxedWage": 180.0,
                            #                 "otherTransport": 170.0,
                            #                 "publicTransport": 160.0,
                            #                 "companyCar": 150.0
                            #             }
                            #         }
                            #     ],
                            #     "workBonusesByPeriod": [
                            #         {
                            #             "period": null,
                            #             "workBonus": 0.0
                            #         }
                            #     ]
                            # }

                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v4/structural-employee-agreements/{id}/transferred-wages-and-performances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/transferred-wages-and-performances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "calculatedWageElementsByPeriod": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "calculatedWageElements": [
                        #                 {
                        #                     "code": "0100",
                        #                     "amount": 2100,
                        #                     "units": 20,
                        #                     "amountBasedOnEmploymentFraction": 9700
                        #                 }
                        #             ]
                        #         }
                        #     ],
                        #     "basicWagePartsByPeriod": [
                        #         {
                        #             "period": null,
                        #             "basicWagePart": {
                        #                 "fullTimeBasicWage": 160.0,
                        #                 "wageType": "MONTHLY_WAGE"
                        #             }
                        #         }
                        #     ],
                        #     "calculatedPerformancesByDay": {},
                        #     "baremicTaxableWagesByPeriods": [
                        #         {
                        #             "period": null,
                        #             "baremicTaxableWages": {
                        #                 "baremicTaxedWage": 190.0,
                        #                 "annualBaremicTaxedWage": 180.0,
                        #                 "otherTransport": 170.0,
                        #                 "publicTransport": 160.0,
                        #                 "companyCar": 150.0
                        #             }
                        #         }
                        #     ],
                        #     "workBonusesByPeriod": [
                        #         {
                        #             "period": null,
                        #             "workBonus": 0.0
                        #         }
                        #     ]
                        # }

                class target_group_deductions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/target-group-deductions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/target-group-deductions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "noRecentSustainableWorkExperienceFlanders": {
                        #         "startDate": "2020-01-01"
                        #     },
                        #     "elderlyUnemployedWallonia": {
                        #         "startDate": "2020-01-01"
                        #     }
                        # }

                class structural_employment_period:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/structural-employment-period
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/structural-employment-period').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "structuralEmploymentPeriod": null
                        # }

                class skip_guaranteed_wage_conditions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/skip-guaranteed-wage-conditions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/skip-guaranteed-wage-conditions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "skipGuaranteedWageConditions": false
                        # }

                class seniority_date:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/seniority-date
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/seniority-date').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "seniorityDate": "2021-12-31"
                        # }

                class remunerated_with_variable_wages:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/remunerated-with-variable-wages
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/remunerated-with-variable-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "remuneratedWithVariableWages": [
                        #         {
                        #             "period": null,
                        #             "type": "COMMISSION"
                        #         }
                        #     ]
                        # }

                class reimbursements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/reimbursements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "reimbursements": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "PENALTIES_REIMBURSEMENT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class payment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/payment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/payment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paymentType": "BANK_TRANSFER",
                        #     "companyBankAccount": {
                        #         "iban": "BE56258083902788",
                        #         "bic": "KREDBEBB"
                        #     },
                        #     "personBankAccount": null
                        # }

                class pay_frequency:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/pay-frequency
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/pay-frequency').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # "MONTH"

                class paid_expenses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/paid-expenses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "paidExpenses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class non_recurrent_result_related_bonuses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/non-recurrent-result-related-bonuses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/non-recurrent-result-related-bonuses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "nonRecurrentResultRelatedBonuses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "NON_RECURRENT_RESULT_RELATED_BONUS_SAME_PAYOUT_YEAR",
                        #                 "referenceYear": 2025
                        #             }
                        #         ]
                        #     }
                        # ]

                class mobility_budgets:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/mobility-budgets
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/mobility-budgets').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "year": 2026,
                        #         "amount": 1500.0
                        #     }
                        # ]

                class mobility_allowances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/mobility-allowances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/mobility-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "mobilityAllowances": [
                        #         {
                        #             "period": null,
                        #             "kilometers": 100.0,
                        #             "amountPerKilometer": 0.15
                        #         }
                        #     ]
                        # }

                class imposed_wage_advances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/imposed-wage-advances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedWageAdvances": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/imposed-gross-wage-elements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedGrossWageElements": [
                        #         {
                        #             "code": "0100",
                        #             "period": null,
                        #             "baseAmount": 3500,
                        #             "imposedResult": null,
                        #             "unitAmount": null,
                        #             "units": null
                        #         }
                        #     ]
                        # }

                class force_majeure_legal_vacation_transfer:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/force-majeure-legal-vacation-transfer
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/force-majeure-legal-vacation-transfer').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "calendarYear": 2024,
                        #     "numberOfHours": 8
                        # }

                class flexible_reward_plan:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/flexible-reward-plan
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/flexible-reward-plan').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "endOfYearWageBonusesTradeOff": [
                        #         {
                        #             "period": null,
                        #             "amount": 100.0
                        #         }
                        #     ],
                        #     "sectoralWageBonusesTradeOff": [
                        #         null
                        #     ]
                        # }

                class fiscal_exemptions_scientific_research:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/fiscal-exemptions-scientific-research
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/fiscal-exemptions-scientific-research').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fiscalExemptionsScientificResearch": [
                        #         {
                        #             "period": null,
                        #             "exemptionDecimalFraction": 0.5001,
                        #             "type": "YOUNG_INNOVATIVE_COMPANIES"
                        #         }
                        #     ]
                        # }

                class financial_products:
                    class stock_options:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v4/structural-employee-agreements/{id}/financial-products/stock-options
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/financial-products/stock-options').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "stockOptionsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "stockOptions": [
                            #                 {
                            #                     "value": 55.0,
                            #                     "taxWithholdingAtSource": 55.0,
                            #                     "valuatedPercentage": 99.01,
                            #                     "definition": "STOCK_OPTION_OUTSIDE_STOCK_OPTION_LAW"
                            #                 }
                            #             ]
                            #         }
                            #     ]
                            # }

                class financial_allocation_rules:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/financial-allocation-rules
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "financialAllocationRules": [
                        #         {
                        #             "allocations": {},
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class finalization_group:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/finalization-group
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/finalization-group').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # 9999

                class fictitious_seniority_dates:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/fictitious-seniority-dates
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/fictitious-seniority-dates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fictitiousSeniorityDates": [
                        #         {
                        #             "period": null,
                        #             "date": "2020-03-03"
                        #         }
                        #     ]
                        # }

                class establishment_units:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/establishment-units
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/establishment-units').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "establishmentUnits": [
                        #         {
                        #             "period": null,
                        #             "establishmentUnitNumber": 2123456789,
                        #             "region": "FLANDERS"
                        #         }
                        #     ]
                        # }

                class employment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/employment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/employment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "natureOfWork": "WHITE_COLLAR",
                        #     "nssoWorkerCode": 495,
                        #     "nssoEmployerClassCode": "010",
                        #     "jointCommittee": 200,
                        #     "retired": false,
                        #     "nssoRiskClasses": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "code": 401
                        #         }
                        #     ],
                        #     "reasonRefusedOccasionalEmploymentPeriodByDimona": "LATE_DIMONA_DECLARATION",
                        #     "salesRepresentative": true,
                        #     "apprentice": false
                        # }

                class company_cars:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/company-cars
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/company-cars').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "assignCompanyCars": {}
                        # }

                class commutes:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/commutes
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "commutes": [
                        #         {
                        #             "distance": 55.0,
                        #             "payoutRate": 100.0,
                        #             "frequency": "WORKING_DAYS",
                        #             "period": null,
                        #             "rateType": "MONTH",
                        #             "calculationMethod": "MONTHLY_AMOUNT",
                        #             "transportType": "PRIVATE"
                        #         }
                        #     ]
                        # }

                    class synchronize:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v4/structural-employee-agreements/{id}/commutes/synchronize
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/commutes/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "impactedPeriod": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "commutes": [
                            #         {
                            #             "distance": 55.0,
                            #             "payoutRate": 100.0,
                            #             "frequency": "WORKING_DAYS",
                            #             "period": null,
                            #             "rateType": "MONTH",
                            #             "calculationMethod": "MONTHLY_AMOUNT",
                            #             "transportType": "PRIVATE"
                            #         }
                            #     ]
                            # }

                class cancel:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/cancel
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/cancel').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class calendar:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/calendar
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {}

                class bicycle_allowances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/bicycle-allowances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "bicycleAllowances": [
                        #         {
                        #             "distance": 55.0,
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class basic_wages:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/basic-wages
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/basic-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "basicWages": [
                        #         {
                        #             "period": null,
                        #             "fullTimeBasicWage": 15.0,
                        #             "wageAboveWageScale": 20.0,
                        #             "wageAboveWageScalePhasingOut": 30.0,
                        #             "wageType": "MONTHLY_WAGE",
                        #             "wageCategoryName": "A"
                        #         }
                        #     ]
                        # }

                class activation_allowance:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/activation-allowance
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/activation-allowance').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "allowance": {
                        #         "startDate": "2025-01-01",
                        #         "type": "ACTIVA_BRUSSELS",
                        #         "delayedStartDate": "2025-05-01"
                        #     }
                        # }

                class accounting_divisions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v4/structural-employee-agreements/{id}/accounting-divisions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "accountingDivisions": [
                        #         {
                        #             "accountingOrganization": "ACC_DIV_1",
                        #             "accountingProfile": "02",
                        #             "costCenters": [
                        #                 {
                        #                     "value": "COST_CENTER_1",
                        #                     "decimalFraction": 1.0
                        #                 }
                        #             ],
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class transferred_social_risk_worker_records:
                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v4/structural-employee-agreements/{id}/transferred-social-risk-worker-records
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/transferred-social-risk-worker-records').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "transferSocialRiskWorkerRecords": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "nssoEmployerClassCode": 495,
                        #             "nssoWorkerCode": "010",
                        #             "transferSocialRiskOccupationRecord": {
                        #                 "period": null,
                        #                 "jointCommittee": "888.77.66",
                        #                 "workingDaysSystem": 5.0,
                        #                 "employmentFraction": {
                        #                     "numerator": 35.0,
                        #                     "denominator": 40.0
                        #                 },
                        #                 "contractType": "FULL_TIME",
                        #                 "reorganisationMeasure": 1,
                        #                 "employmentPromotion": 2,
                        #                 "workerStatus": "T",
                        #                 "retired": true,
                        #                 "apprenticeship": true,
                        #                 "remunerationMethod": "TASK",
                        #                 "positionCode": 3,
                        #                 "flyingStaffClass": "PILOT",
                        #                 "teacherPaymentMethod": "TENTH",
                        #                 "establishmentUnitNumber": 2123456789,
                        #                 "contractEmploymentFraction": null
                        #             }
                        #         }
                        #     ]
                        # }

                class transferred_social_risk_declarations:
                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v4/structural-employee-agreements/{id}/transferred-social-risk-declarations
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v4/structural-employee-agreements/{id}/transferred-social-risk-declarations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "lastWech002RiskStartDate": "2021-01-01",
                        #     "lastWech009RiskStartDate": "2021-01-01"
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v4/structural-employee-agreements
                """
                url = service.BASE_PATH + '/v4/structural-employee-agreements'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "personId": "7c36226b-4535-425c-a188-0313314fee70",
                #     "serviceGroupId": "066106dc-4bc3-41cf-b1c9-723bfffc0e80",
                #     "structuralEmployeeAgreementEssReference": "STRUCTURAL_EMPLOYEE_AGREEMENT_1",
                #     "essAgreement": "AGREEMENT_1",
                #     "structuralEmploymentPeriod": null,
                #     "payFrequency": "MONTH",
                #     "establishmentUnits": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "establishmentUnitNumber": 2123456789,
                #             "region": "FLANDERS"
                #         }
                #     ],
                #     "paymentInformation": {
                #         "paymentType": "BANK_TRANSFER",
                #         "companyBankAccount": {
                #             "iban": "BE56258083902788",
                #             "bic": "KREDBEBB"
                #         },
                #         "personBankAccount": null
                #     },
                #     "finalizationGroup": 9999,
                #     "seniorityDate": "2020-01-01",
                #     "skipGuaranteedWageConditions": true,
                #     "workingTimes": [
                #         {
                #             "period": null,
                #             "referenceDate": "2020-01-06",
                #             "fullTimeWeeklyWorkingHours": 40.0,
                #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                #             "days": [
                #                 {
                #                     "dayNumber": 1,
                #                     "employmentHours": 8.0,
                #                     "careerBreaks": [
                #                         {
                #                             "type": "PART_TIME_PARENTAL_LEAVE",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "workSuspensions": [
                #                         {
                #                             "type": "WORK_SUSPENSION_MATERNITY",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                #                 }
                #             ]
                #         }
                #     ],
                #     "employmentInformation": {
                #         "natureOfWork": "WHITE_COLLAR",
                #         "nssoWorkerCode": 495,
                #         "nssoEmployerClassCode": "010",
                #         "jointCommittee": 200,
                #         "retired": false,
                #         "nssoRiskClasses": [
                #             {
                #                 "period": null,
                #                 "code": 401
                #             }
                #         ],
                #         "reasonRefusedOccasionalEmploymentPeriodByDimona": "LATE_DIMONA_DECLARATION",
                #         "salesRepresentative": true,
                #         "apprentice": false
                #     },
                #     "forceMajeureLegalVacationTransferByCalendarYear": {}
                # }

    class v3:
        class structural_employee_agreements:
            class by_id:
                class working_times:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/working-times
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/working-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "workingTimes": [
                        #         {
                        #             "period": null,
                        #             "referenceDate": "2020-01-06",
                        #             "fullTimeWeeklyWorkingHours": 40.0,
                        #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                        #             "days": [
                        #                 {
                        #                     "dayNumber": 1,
                        #                     "employmentHours": 8.0,
                        #                     "careerBreaks": [
                        #                         {
                        #                             "type": "PART_TIME_PARENTAL_LEAVE",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "workSuspensions": [
                        #                         {
                        #                             "type": "WORK_SUSPENSION_MATERNITY",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                        #                 }
                        #             ]
                        #         }
                        #     ]
                        # }

                class transferred_wages_and_performances:
                    class synchronize:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v3/structural-employee-agreements/{id}/transferred-wages-and-performances/synchronize
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/transferred-wages-and-performances/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "calculatedWageElementsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "calculatedWageElements": [
                            #                 {
                            #                     "code": "0100",
                            #                     "amount": 2100,
                            #                     "units": 20,
                            #                     "amountBasedOnEmploymentFraction": 9700
                            #                 }
                            #             ]
                            #         }
                            #     ],
                            #     "basicWagePartsByPeriod": [
                            #         {
                            #             "period": null,
                            #             "basicWagePart": {
                            #                 "fullTimeBasicWage": 160.0,
                            #                 "wageType": "MONTHLY_WAGE"
                            #             }
                            #         }
                            #     ],
                            #     "calculatedPerformancesByDay": {},
                            #     "baremicTaxableWagesByPeriods": [
                            #         {
                            #             "period": null,
                            #             "baremicTaxableWages": {
                            #                 "baremicTaxedWage": 190.0,
                            #                 "annualBaremicTaxedWage": 180.0,
                            #                 "otherTransport": 170.0,
                            #                 "publicTransport": 160.0,
                            #                 "companyCar": 150.0
                            #             }
                            #         }
                            #     ],
                            #     "workBonusesByPeriod": [
                            #         {
                            #             "period": null,
                            #             "workBonus": 0.0
                            #         }
                            #     ]
                            # }

                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v3/structural-employee-agreements/{id}/transferred-wages-and-performances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/transferred-wages-and-performances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "calculatedWageElementsByPeriod": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "calculatedWageElements": [
                        #                 {
                        #                     "code": "0100",
                        #                     "amount": 2100,
                        #                     "units": 20,
                        #                     "amountBasedOnEmploymentFraction": 9700
                        #                 }
                        #             ]
                        #         }
                        #     ],
                        #     "basicWagePartsByPeriod": [
                        #         {
                        #             "period": null,
                        #             "basicWagePart": {
                        #                 "fullTimeBasicWage": 160.0,
                        #                 "wageType": "MONTHLY_WAGE"
                        #             }
                        #         }
                        #     ],
                        #     "calculatedPerformancesByDay": {},
                        #     "baremicTaxableWagesByPeriods": [
                        #         {
                        #             "period": null,
                        #             "baremicTaxableWages": {
                        #                 "baremicTaxedWage": 190.0,
                        #                 "annualBaremicTaxedWage": 180.0,
                        #                 "otherTransport": 170.0,
                        #                 "publicTransport": 160.0,
                        #                 "companyCar": 150.0
                        #             }
                        #         }
                        #     ],
                        #     "workBonusesByPeriod": [
                        #         {
                        #             "period": null,
                        #             "workBonus": 0.0
                        #         }
                        #     ]
                        # }

                class target_group_deductions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/target-group-deductions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/target-group-deductions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "noRecentSustainableWorkExperienceFlanders": {
                        #         "startDate": "2020-01-01"
                        #     },
                        #     "elderlyUnemployedWallonia": {
                        #         "startDate": "2020-01-01"
                        #     }
                        # }

                class structural_employment_period:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/structural-employment-period
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/structural-employment-period').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "structuralEmploymentPeriod": null
                        # }

                class skip_guaranteed_wage_conditions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/skip-guaranteed-wage-conditions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/skip-guaranteed-wage-conditions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "skipGuaranteedWageConditions": false
                        # }

                class seniority_date:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/seniority-date
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/seniority-date').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "seniorityDate": "2021-12-31"
                        # }

                class reimbursements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/reimbursements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "reimbursements": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "PENALTIES_REIMBURSEMENT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class payment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/payment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/payment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paymentType": "BANK_TRANSFER",
                        #     "companyBankAccount": {
                        #         "iban": "BE56258083902788",
                        #         "bic": "KREDBEBB"
                        #     },
                        #     "personBankAccount": null
                        # }

                class pay_frequency:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/pay-frequency
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/pay-frequency').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # "MONTH"

                class paid_expenses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/paid-expenses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "paidExpenses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class non_recurrent_result_related_bonuses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/non-recurrent-result-related-bonuses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/non-recurrent-result-related-bonuses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "nonRecurrentResultRelatedBonuses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "NON_RECURRENT_RESULT_RELATED_BONUS_SAME_PAYOUT_YEAR",
                        #                 "referenceYear": 2025
                        #             }
                        #         ]
                        #     }
                        # ]

                class mobility_budgets:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/mobility-budgets
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/mobility-budgets').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "year": 2026,
                        #         "amount": 1500.0
                        #     }
                        # ]

                class imposed_wage_advances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/imposed-wage-advances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedWageAdvances": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/imposed-gross-wage-elements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedGrossWageElements": [
                        #         {
                        #             "code": "0100",
                        #             "period": null,
                        #             "baseAmount": 3500,
                        #             "imposedResult": null,
                        #             "unitAmount": null,
                        #             "units": null
                        #         }
                        #     ]
                        # }

                class force_majeure_legal_vacation_transfer:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/force-majeure-legal-vacation-transfer
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/force-majeure-legal-vacation-transfer').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "calendarYear": 2024,
                        #     "numberOfHours": 8
                        # }

                class flexible_reward_plan:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/flexible-reward-plan
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/flexible-reward-plan').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "endOfYearWageBonusesTradeOff": [
                        #         {
                        #             "period": null,
                        #             "amount": 100.0
                        #         }
                        #     ],
                        #     "sectoralWageBonusesTradeOff": [
                        #         null
                        #     ]
                        # }

                class fiscal_exemptions_scientific_research:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/fiscal-exemptions-scientific-research
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/fiscal-exemptions-scientific-research').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fiscalExemptionsScientificResearch": [
                        #         {
                        #             "period": null,
                        #             "exemptionDecimalFraction": 0.5001,
                        #             "type": "YOUNG_INNOVATIVE_COMPANIES"
                        #         }
                        #     ]
                        # }

                class financial_products:
                    class stock_options:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v3/structural-employee-agreements/{id}/financial-products/stock-options
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/financial-products/stock-options').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "stockOptionsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "stockOptions": [
                            #                 {
                            #                     "value": 55.0,
                            #                     "taxWithholdingAtSource": 55.0,
                            #                     "valuatedPercentage": 99.01,
                            #                     "definition": "STOCK_OPTION_OUTSIDE_STOCK_OPTION_LAW"
                            #                 }
                            #             ]
                            #         }
                            #     ]
                            # }

                class financial_allocation_rules:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/financial-allocation-rules
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "financialAllocationRules": [
                        #         {
                        #             "allocations": {},
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class finalization_group:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/finalization-group
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/finalization-group').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # 9999

                class fictitious_seniority_dates:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/fictitious-seniority-dates
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/fictitious-seniority-dates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fictitiousSeniorityDates": [
                        #         {
                        #             "period": null,
                        #             "date": "2020-03-03"
                        #         }
                        #     ]
                        # }

                class establishment_units:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/establishment-units
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/establishment-units').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "establishmentUnits": [
                        #         {
                        #             "period": null,
                        #             "establishmentUnitNumber": 2123456789,
                        #             "region": "FLANDERS"
                        #         }
                        #     ]
                        # }

                class employment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/employment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/employment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "natureOfWork": "WHITE_COLLAR",
                        #     "nssoWorkerCode": 495,
                        #     "nssoEmployerClassCode": "010",
                        #     "jointCommittee": 200,
                        #     "retired": false,
                        #     "nssoRiskClasses": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "code": 401
                        #         }
                        #     ],
                        #     "reasonRefusedOccasionalEmploymentPeriodByDimona": "LATE_DIMONA_DECLARATION",
                        #     "salesRepresentative": true,
                        #     "apprentice": false
                        # }

                class company_cars:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/company-cars
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/company-cars').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "assignCompanyCars": {}
                        # }

                class commutes:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/commutes
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "commutes": [
                        #         {
                        #             "distance": 55.0,
                        #             "payoutRate": 100.0,
                        #             "frequency": "WORKING_DAYS",
                        #             "period": null,
                        #             "rateType": "MONTH",
                        #             "calculationMethod": "MONTHLY_AMOUNT",
                        #             "transportType": "PRIVATE"
                        #         }
                        #     ]
                        # }

                    class synchronize:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v3/structural-employee-agreements/{id}/commutes/synchronize
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/commutes/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "impactedPeriod": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "commutes": [
                            #         {
                            #             "distance": 55.0,
                            #             "payoutRate": 100.0,
                            #             "frequency": "WORKING_DAYS",
                            #             "period": null,
                            #             "rateType": "MONTH",
                            #             "calculationMethod": "MONTHLY_AMOUNT",
                            #             "transportType": "PRIVATE"
                            #         }
                            #     ]
                            # }

                class cancel:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/cancel
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/cancel').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class calendar:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/calendar
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {}

                class bicycle_allowances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/bicycle-allowances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "bicycleAllowances": [
                        #         {
                        #             "distance": 55.0,
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class basic_wages:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/basic-wages
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/basic-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "basicWages": [
                        #         {
                        #             "period": null,
                        #             "fullTimeBasicWage": 15.0,
                        #             "wageAboveWageScale": 20.0,
                        #             "wageAboveWageScalePhasingOut": 30.0,
                        #             "wageType": "MONTHLY_WAGE",
                        #             "wageCategoryName": "A"
                        #         }
                        #     ]
                        # }

                class activation_allowance:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/activation-allowance
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/activation-allowance').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "allowance": {
                        #         "startDate": "2025-01-01",
                        #         "type": "ACTIVA_BRUSSELS",
                        #         "delayedStartDate": "2025-05-01"
                        #     }
                        # }

                class accounting_divisions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/structural-employee-agreements/{id}/accounting-divisions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "accountingDivisions": [
                        #         {
                        #             "accountingOrganization": "ACC_DIV_1",
                        #             "accountingProfile": "02",
                        #             "costCenters": [
                        #                 {
                        #                     "value": "COST_CENTER_1",
                        #                     "decimalFraction": 1.0
                        #                 }
                        #             ],
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class transferred_social_risk_worker_records:
                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v3/structural-employee-agreements/{id}/transferred-social-risk-worker-records
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/transferred-social-risk-worker-records').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "transferSocialRiskWorkerRecords": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "nssoEmployerClassCode": 495,
                        #             "nssoWorkerCode": "010",
                        #             "transferSocialRiskOccupationRecord": {
                        #                 "period": null,
                        #                 "jointCommittee": "888.77.66",
                        #                 "workingDaysSystem": 5.0,
                        #                 "employmentFraction": {
                        #                     "numerator": 35.0,
                        #                     "denominator": 40.0
                        #                 },
                        #                 "contractType": "FULL_TIME",
                        #                 "reorganisationMeasure": 1,
                        #                 "employmentPromotion": 2,
                        #                 "workerStatus": "T",
                        #                 "retired": true,
                        #                 "apprenticeship": true,
                        #                 "remunerationMethod": "TASK",
                        #                 "positionCode": 3,
                        #                 "flyingStaffClass": "PILOT",
                        #                 "teacherPaymentMethod": "TENTH",
                        #                 "establishmentUnitNumber": 2123456789,
                        #                 "contractEmploymentFraction": null
                        #             }
                        #         }
                        #     ]
                        # }

                class transferred_social_risk_declarations:
                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v3/structural-employee-agreements/{id}/transferred-social-risk-declarations
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/structural-employee-agreements/{id}/transferred-social-risk-declarations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "lastWech002RiskStartDate": "2021-01-01",
                        #     "lastWech009RiskStartDate": "2021-01-01"
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v3/structural-employee-agreements
                """
                url = service.BASE_PATH + '/v3/structural-employee-agreements'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "personId": "7c36226b-4535-425c-a188-0313314fee70",
                #     "serviceGroupId": "066106dc-4bc3-41cf-b1c9-723bfffc0e80",
                #     "structuralEmployeeAgreementEssReference": "STRUCTURAL_EMPLOYEE_AGREEMENT_1",
                #     "essAgreement": "AGREEMENT_1",
                #     "structuralEmploymentPeriod": null,
                #     "payFrequency": "MONTH",
                #     "establishmentUnits": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "establishmentUnitNumber": 2123456789,
                #             "region": "FLANDERS"
                #         }
                #     ],
                #     "paymentInformation": {
                #         "paymentType": "BANK_TRANSFER",
                #         "companyBankAccount": {
                #             "iban": "BE56258083902788",
                #             "bic": "KREDBEBB"
                #         },
                #         "personBankAccount": null
                #     },
                #     "finalizationGroup": 9999,
                #     "seniorityDate": "2020-01-01",
                #     "skipGuaranteedWageConditions": true,
                #     "workingTimes": [
                #         {
                #             "period": null,
                #             "referenceDate": "2020-01-06",
                #             "fullTimeWeeklyWorkingHours": 40.0,
                #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                #             "days": [
                #                 {
                #                     "dayNumber": 1,
                #                     "employmentHours": 8.0,
                #                     "careerBreaks": [
                #                         {
                #                             "type": "PART_TIME_PARENTAL_LEAVE",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "workSuspensions": [
                #                         {
                #                             "type": "WORK_SUSPENSION_MATERNITY",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                #                 }
                #             ]
                #         }
                #     ],
                #     "employmentInformation": {
                #         "natureOfWork": "WHITE_COLLAR",
                #         "nssoWorkerCode": 495,
                #         "nssoEmployerClassCode": "010",
                #         "jointCommittee": 200,
                #         "retired": false,
                #         "nssoRiskClasses": [
                #             {
                #                 "period": null,
                #                 "code": 401
                #             }
                #         ],
                #         "reasonRefusedOccasionalEmploymentPeriodByDimona": "LATE_DIMONA_DECLARATION",
                #         "salesRepresentative": true,
                #         "apprentice": false
                #     },
                #     "forceMajeureLegalVacationTransferByCalendarYear": {}
                # }

        class occasional_employee_agreements:
            class by_id:
                class working_times:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/working-times
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/working-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "workingTimes": [
                        #         {
                        #             "period": null,
                        #             "referenceDate": "2020-01-06",
                        #             "fullTimeWeeklyWorkingHours": 40.0,
                        #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                        #             "days": [
                        #                 {
                        #                     "dayNumber": 1,
                        #                     "employmentHours": 8.0,
                        #                     "careerBreaks": [
                        #                         {
                        #                             "type": "PART_TIME_PARENTAL_LEAVE",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "workSuspensions": [
                        #                         {
                        #                             "type": "WORK_SUSPENSION_MATERNITY",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                        #                 }
                        #             ]
                        #         }
                        #     ]
                        # }

                class skip_guaranteed_wage_conditions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/skip-guaranteed-wage-conditions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/skip-guaranteed-wage-conditions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "skipGuaranteedWageConditions": false
                        # }

                class seniority_date:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/seniority-date
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/seniority-date').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "seniorityDate": "2021-12-31"
                        # }

                class remunerated_with_variable_wages:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/remunerated-with-variable-wages
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/remunerated-with-variable-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "remuneratedWithVariableWages": [
                        #         {
                        #             "period": null,
                        #             "type": "COMMISSION"
                        #         }
                        #     ]
                        # }

                class reimbursements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/reimbursements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "reimbursements": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "PENALTIES_REIMBURSEMENT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class payment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/payment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/payment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paymentType": "BANK_TRANSFER",
                        #     "companyBankAccount": {
                        #         "iban": "BE56258083902788",
                        #         "bic": "KREDBEBB"
                        #     },
                        #     "personBankAccount": null
                        # }

                class pay_frequency:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/pay-frequency
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/pay-frequency').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # "MONTH"

                class paid_expenses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/paid-expenses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "paidExpenses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class non_recurrent_result_related_bonuses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/non-recurrent-result-related-bonuses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/non-recurrent-result-related-bonuses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "nonRecurrentResultRelatedBonuses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "NON_RECURRENT_RESULT_RELATED_BONUS_SAME_PAYOUT_YEAR",
                        #                 "referenceYear": 2025
                        #             }
                        #         ]
                        #     }
                        # ]

                class mobility_allowances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/mobility-allowances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/mobility-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "mobilityAllowances": [
                        #         {
                        #             "period": null,
                        #             "kilometers": 100.0,
                        #             "amountPerKilometer": 0.15
                        #         }
                        #     ]
                        # }

                class imposed_wage_advances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/imposed-wage-advances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedWageAdvances": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/imposed-gross-wage-elements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedGrossWageElements": [
                        #         {
                        #             "code": "0100",
                        #             "period": null,
                        #             "baseAmount": 3500,
                        #             "imposedResult": null,
                        #             "unitAmount": null,
                        #             "units": null
                        #         }
                        #     ]
                        # }

                class fiscal_exemptions_scientific_research:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/fiscal-exemptions-scientific-research
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/fiscal-exemptions-scientific-research').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fiscalExemptionsScientificResearch": [
                        #         {
                        #             "period": null,
                        #             "exemptionDecimalFraction": 0.5001,
                        #             "type": "YOUNG_INNOVATIVE_COMPANIES"
                        #         }
                        #     ]
                        # }

                class financial_products:
                    class stock_options:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v3/occasional-employee-agreements/{id}/financial-products/stock-options
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/financial-products/stock-options').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "stockOptionsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "stockOptions": [
                            #                 {
                            #                     "value": 55.0,
                            #                     "taxWithholdingAtSource": 55.0,
                            #                     "valuatedPercentage": 99.01,
                            #                     "definition": "STOCK_OPTION_OUTSIDE_STOCK_OPTION_LAW"
                            #                 }
                            #             ]
                            #         }
                            #     ]
                            # }

                class financial_allocation_rules:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/financial-allocation-rules
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "financialAllocationRules": [
                        #         {
                        #             "allocations": {},
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class finalization_group:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/finalization-group
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/finalization-group').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # 9999

                class fictitious_seniority_dates:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/fictitious-seniority-dates
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/fictitious-seniority-dates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fictitiousSeniorityDates": [
                        #         {
                        #             "period": null,
                        #             "date": "2020-03-03"
                        #         }
                        #     ]
                        # }

                class establishment_units:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/establishment-units
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/establishment-units').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "establishmentUnits": [
                        #         {
                        #             "period": null,
                        #             "establishmentUnitNumber": 2123456789,
                        #             "region": "FLANDERS"
                        #         }
                        #     ]
                        # }

                class employment_periods:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/employment-periods
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/employment-periods').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "employmentPeriods": [
                        #         {
                        #             "contractualStartDate": "2020-03-03",
                        #             "contractualEndDate": "2020-03-03"
                        #         }
                        #     ]
                        # }

                class employment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/employment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/employment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "natureOfWork": "WHITE_COLLAR",
                        #     "nssoWorkerCode": 495,
                        #     "nssoEmployerClassCode": "010",
                        #     "jointCommittee": 200,
                        #     "retired": false,
                        #     "nssoRiskClasses": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "code": 401
                        #         }
                        #     ]
                        # }

                class company_cars:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/company-cars
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/company-cars').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "assignCompanyCars": {}
                        # }

                class commutes:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/commutes
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "commutes": [
                        #         {
                        #             "distance": 55.0,
                        #             "payoutRate": 100.0,
                        #             "frequency": "WORKING_DAYS",
                        #             "period": null,
                        #             "rateType": "MONTH",
                        #             "calculationMethod": "MONTHLY_AMOUNT",
                        #             "transportType": "PRIVATE"
                        #         }
                        #     ]
                        # }

                    class synchronize:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v3/occasional-employee-agreements/{id}/commutes/synchronize
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/commutes/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "impactedPeriod": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "commutes": [
                            #         {
                            #             "distance": 55.0,
                            #             "payoutRate": 100.0,
                            #             "frequency": "WORKING_DAYS",
                            #             "period": null,
                            #             "rateType": "MONTH",
                            #             "calculationMethod": "MONTHLY_AMOUNT",
                            #             "transportType": "PRIVATE"
                            #         }
                            #     ]
                            # }

                class calendar:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/calendar
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {}

                class bicycle_allowances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/bicycle-allowances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "bicycleAllowances": [
                        #         {
                        #             "distance": 55.0,
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class basic_wages:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/basic-wages
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/basic-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "basicWages": [
                        #         {
                        #             "period": null,
                        #             "fullTimeBasicWage": 15.0,
                        #             "wageAboveWageScale": 20.0,
                        #             "wageAboveWageScalePhasingOut": 30.0,
                        #             "wageType": "MONTHLY_WAGE",
                        #             "wageCategoryName": "A"
                        #         }
                        #     ]
                        # }

                class accounting_divisions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/occasional-employee-agreements/{id}/accounting-divisions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/occasional-employee-agreements/{id}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "accountingDivisions": [
                        #         {
                        #             "accountingOrganization": "ACC_DIV_1",
                        #             "accountingProfile": "02",
                        #             "costCenters": [
                        #                 {
                        #                     "value": "COST_CENTER_1",
                        #                     "decimalFraction": 1.0
                        #                 }
                        #             ],
                        #             "period": null
                        #         }
                        #     ]
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v3/occasional-employee-agreements
                """
                url = service.BASE_PATH + '/v3/occasional-employee-agreements'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "personId": "7c36226b-4535-425c-a188-0313314fee70",
                #     "serviceGroupId": "066106dc-4bc3-41cf-b1c9-723bfffc0e80",
                #     "occasionalEmployeeAgreementEssReference": "OCCASIONAL_EMPLOYEE_AGREEMENT_1",
                #     "essAgreement": "AGREEMENT_1",
                #     "employmentPeriods": [
                #         {
                #             "contractualStartDate": "2020-03-03",
                #             "contractualEndDate": "2020-03-03"
                #         }
                #     ],
                #     "payFrequency": "MONTH",
                #     "establishmentUnits": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "establishmentUnitNumber": 2123456789,
                #             "region": "FLANDERS"
                #         }
                #     ],
                #     "paymentInformation": {
                #         "paymentType": "BANK_TRANSFER",
                #         "companyBankAccount": {
                #             "iban": "BE56258083902788",
                #             "bic": "KREDBEBB"
                #         },
                #         "personBankAccount": null
                #     },
                #     "finalizationGroup": 9999,
                #     "seniorityDate": "2020-01-01",
                #     "skipGuaranteedWageConditions": true,
                #     "workingTimes": [
                #         {
                #             "period": null,
                #             "referenceDate": "2020-01-06",
                #             "fullTimeWeeklyWorkingHours": 40.0,
                #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                #             "days": [
                #                 {
                #                     "dayNumber": 1,
                #                     "employmentHours": 8.0,
                #                     "careerBreaks": [
                #                         {
                #                             "type": "PART_TIME_PARENTAL_LEAVE",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "workSuspensions": [
                #                         {
                #                             "type": "WORK_SUSPENSION_MATERNITY",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                #                 }
                #             ]
                #         }
                #     ],
                #     "employmentInformation": {
                #         "natureOfWork": "WHITE_COLLAR",
                #         "nssoWorkerCode": 495,
                #         "nssoEmployerClassCode": "010",
                #         "jointCommittee": 200,
                #         "retired": false,
                #         "nssoRiskClasses": [
                #             {
                #                 "period": null,
                #                 "code": 401
                #             }
                #         ]
                #     }
                # }

        class individual_vocational_training_agreements:
            class by_id:
                class working_times:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/working-times
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/working-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "workingTimes": [
                        #         {
                        #             "period": null,
                        #             "referenceDate": "2020-01-06",
                        #             "fullTimeWeeklyWorkingHours": 40.0,
                        #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                        #             "days": [
                        #                 {
                        #                     "dayNumber": 1,
                        #                     "employmentHours": 8.0,
                        #                     "careerBreaks": [
                        #                         {
                        #                             "type": "PART_TIME_PARENTAL_LEAVE",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "workSuspensions": [
                        #                         {
                        #                             "type": "WORK_SUSPENSION_MATERNITY",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                        #                 }
                        #             ]
                        #         }
                        #     ]
                        # }

                class reimbursements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/reimbursements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "reimbursements": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "PENALTIES_REIMBURSEMENT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class payment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/payment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/payment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paymentType": "BANK_TRANSFER",
                        #     "companyBankAccount": {
                        #         "iban": "BE56258083902788",
                        #         "bic": "KREDBEBB"
                        #     },
                        #     "personBankAccount": null
                        # }

                class paid_expenses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/paid-expenses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "paidExpenses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class individual_vocational_training_defined_employment_period:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/individual-vocational-training-defined-employment-period
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/individual-vocational-training-defined-employment-period').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "individualVocationalTrainingDefinedEmploymentPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01",
                        #         "termination": null
                        #     }
                        # }

                class imposed_wage_advances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/imposed-wage-advances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedWageAdvances": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/imposed-gross-wage-elements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedGrossWageElements": [
                        #         {
                        #             "code": "0100",
                        #             "period": null,
                        #             "baseAmount": 3500,
                        #             "imposedResult": null,
                        #             "unitAmount": null,
                        #             "units": null
                        #         }
                        #     ]
                        # }

                class financial_allocation_rules:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/financial-allocation-rules
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "financialAllocationRules": [
                        #         {
                        #             "allocations": {},
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class finalization_group:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/finalization-group
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/finalization-group').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # 9999

                class establishment_units:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/establishment-units
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/establishment-units').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "establishmentUnits": [
                        #         {
                        #             "period": null,
                        #             "establishmentUnitNumber": 2123456789,
                        #             "region": "FLANDERS"
                        #         }
                        #     ]
                        # }

                class commutes:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/commutes
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "commutes": [
                        #         {
                        #             "distance": 55.0,
                        #             "payoutRate": 100.0,
                        #             "frequency": "WORKING_DAYS",
                        #             "period": null,
                        #             "rateType": "MONTH",
                        #             "calculationMethod": "MONTHLY_AMOUNT",
                        #             "transportType": "PRIVATE"
                        #         }
                        #     ]
                        # }

                    class synchronize:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v3/individual-vocational-training-agreements/{id}/commutes/synchronize
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/commutes/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "impactedPeriod": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "commutes": [
                            #         {
                            #             "distance": 55.0,
                            #             "payoutRate": 100.0,
                            #             "frequency": "WORKING_DAYS",
                            #             "period": null,
                            #             "rateType": "MONTH",
                            #             "calculationMethod": "MONTHLY_AMOUNT",
                            #             "transportType": "PRIVATE"
                            #         }
                            #     ]
                            # }

                class cancel:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/cancel
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/cancel').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class calendar:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/calendar
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {}

                class bicycle_allowances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/bicycle-allowances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "bicycleAllowances": [
                        #         {
                        #             "distance": 55.0,
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class accounting_divisions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/individual-vocational-training-agreements/{id}/accounting-divisions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/individual-vocational-training-agreements/{id}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "accountingDivisions": [
                        #         {
                        #             "accountingOrganization": "ACC_DIV_1",
                        #             "accountingProfile": "02",
                        #             "costCenters": [
                        #                 {
                        #                     "value": "COST_CENTER_1",
                        #                     "decimalFraction": 1.0
                        #                 }
                        #             ],
                        #             "period": null
                        #         }
                        #     ]
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v3/individual-vocational-training-agreements
                """
                url = service.BASE_PATH + '/v3/individual-vocational-training-agreements'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "personId": "7c36226b-4535-425c-a188-0313314fee70",
                #     "serviceGroupId": "066106dc-4bc3-41cf-b1c9-723bfffc0e80",
                #     "individualVocationalTrainingAgreementEssReference": "INDIVIDUAL_VOCATIONAL_TRAINING_AGREEMENT_1",
                #     "essAgreement": "INDIVIDUAL_VOCATIONAL_TRAINING_AGREEMENT_1",
                #     "jointCommittee": 200,
                #     "individualVocationalTrainingDefinedEmploymentPeriod": {
                #         "startDate": "2021-01-01",
                #         "endDate": "2025-01-01",
                #         "termination": null
                #     },
                #     "paymentInformation": {
                #         "paymentType": "BANK_TRANSFER",
                #         "companyBankAccount": {
                #             "iban": "BE56258083902788",
                #             "bic": "KREDBEBB"
                #         },
                #         "personBankAccount": null
                #     },
                #     "finalizationGroup": 9999,
                #     "establishmentUnits": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "establishmentUnitNumber": 2123456789,
                #             "region": "FLANDERS"
                #         }
                #     ],
                #     "workingTimes": [
                #         {
                #             "period": null,
                #             "referenceDate": "2020-01-06",
                #             "fullTimeWeeklyWorkingHours": 40.0,
                #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                #             "days": [
                #                 {
                #                     "dayNumber": 1,
                #                     "employmentHours": 8.0
                #                 }
                #             ]
                #         }
                #     ]
                # }

        class companies:
            class by_id:
                class social_security_employer:
                    class synchronize:
                        @staticmethod
                        async def put_synchronize_the__n_s_s_o_number_and_employer_information_of_an_existing_social_security_employer_from__e_s_s(client, id, data=None) -> dict:
                            """
                            PUT /v3/companies/{id}/social-security-employer/synchronize
                            Summary: Synchronize the NSSO number and employer information of an existing social security employer from ESS
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v3/companies/{id}/social-security-employer/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "nssoNumber": {
                            #         "value": "099755284",
                            #         "inactivePeriods": [
                            #             {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             }
                            #         ]
                            #     },
                            #     "socialSecurityEmployerInformation": {
                            #         "socialSecurityEmployerClasses": [
                            #             {
                            #                 "code": "010",
                            #                 "fundInformation": [
                            #                     {
                            #                         "period": null,
                            #                         "fsoCode": "C",
                            #                         "whiteCollarFundSteeringCode": "string",
                            #                         "blueCollarFundSteeringCode": "string"
                            #                     }
                            #                 ]
                            #             }
                            #         ],
                            #         "importancyCodes": [
                            #             {
                            #                 "period": null,
                            #                 "importancyCode": 1
                            #             }
                            #         ]
                            #     }
                            # }

                    class nsso_number:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v3/companies/{id}/social-security-employer/nsso-number
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v3/companies/{id}/social-security-employer/nsso-number').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "value": "099755284",
                            #     "inactivePeriods": [
                            #         {
                            #             "startDate": "2021-01-01",
                            #             "endDate": "2025-01-01"
                            #         }
                            #     ]
                            # }

                    class information:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v3/companies/{id}/social-security-employer/information
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v3/companies/{id}/social-security-employer/information').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "socialSecurityEmployerClasses": [
                            #         {
                            #             "code": "010",
                            #             "fundInformation": [
                            #                 {
                            #                     "period": {
                            #                         "startDate": "2021-01-01",
                            #                         "endDate": "2025-01-01"
                            #                     },
                            #                     "fsoCode": "C",
                            #                     "whiteCollarFundSteeringCode": "string",
                            #                     "blueCollarFundSteeringCode": "string"
                            #                 }
                            #             ]
                            #         }
                            #     ],
                            #     "importancyCodes": [
                            #         {
                            #             "period": null,
                            #             "importancyCode": 1
                            #         }
                            #     ]
                            # }

                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v3/companies/{id}/social-security-employer
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/companies/{id}/social-security-employer').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "nssoReference": "COMPANY_1",
                        #     "nssoNumber": {
                        #         "value": "099755284",
                        #         "inactivePeriods": [
                        #             {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             }
                        #         ]
                        #     },
                        #     "socialSecurityEmployerInformation": {
                        #         "socialSecurityEmployerClasses": [
                        #             {
                        #                 "code": "010",
                        #                 "fundInformation": [
                        #                     {
                        #                         "period": null,
                        #                         "fsoCode": "C",
                        #                         "whiteCollarFundSteeringCode": "string",
                        #                         "blueCollarFundSteeringCode": "string"
                        #                     }
                        #                 ]
                        #             }
                        #         ],
                        #         "importancyCodes": [
                        #             {
                        #                 "period": null,
                        #                 "importancyCode": 1
                        #             }
                        #         ]
                        #     }
                        # }

                class official_language:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/companies/{id}/official-language
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/companies/{id}/official-language').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "officialLanguage": "DUTCH"
                        # }

                class name:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/companies/{id}/name
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/companies/{id}/name').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "name": "FEGEKA"
                        # }

                class fiscal_information:
                    class fiscal_periodicity:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v3/companies/{id}/fiscal-information/fiscal-periodicity
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v3/companies/{id}/fiscal-information/fiscal-periodicity').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "fiscalPeriodicity": [
                            #         {
                            #             "startYear": 2020,
                            #             "endYear": null,
                            #             "fiscalDeclarationPeriodicity": "MONTH"
                            #         }
                            #     ]
                            # }

                    class fiscal_exemption_rights:
                        class fiscal_exemption_rights_start_up_enterprise:
                            @staticmethod
                            async def put(client, id, data=None) -> dict:
                                """
                                PUT /v3/companies/{id}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-start-up-enterprise
                                Path params: id (required)
                                """
                                path_params = {
                                    'id': id,
                                }
                                url = (service.BASE_PATH + '/v3/companies/{id}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-start-up-enterprise').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "impactedPeriod": {
                                #         "startDate": "string",
                                #         "endDate": "string"
                                #     },
                                #     "fiscalExemptionRightsStartUpEnterprise": [
                                #         {
                                #             "period": {
                                #                 "startDate": "2021-01-01",
                                #                 "endDate": "2025-01-01"
                                #             },
                                #             "cbeRegistrationDate": "2021-01-01",
                                #             "size": "MICRO"
                                #         }
                                #     ]
                                # }

                        class fiscal_exemption_rights_scientific_research:
                            @staticmethod
                            async def put(client, id, data=None) -> dict:
                                """
                                PUT /v3/companies/{id}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-scientific-research
                                Path params: id (required)
                                """
                                path_params = {
                                    'id': id,
                                }
                                url = (service.BASE_PATH + '/v3/companies/{id}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-scientific-research').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "impactedPeriod": {
                                #         "startDate": "2021-01-01",
                                #         "endDate": "2025-01-01"
                                #     },
                                #     "fiscalExemptionRightsScientificResearch": [
                                #         {
                                #             "period": null,
                                #             "smallOrMediumSizedEnterprise": true
                                #         }
                                #     ]
                                # }

                        class fiscal_exemption_rights_kmo_ipa:
                            @staticmethod
                            async def put(client, id, data=None) -> dict:
                                """
                                PUT /v3/companies/{id}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-kmo-ipa
                                Path params: id (required)
                                """
                                path_params = {
                                    'id': id,
                                }
                                url = (service.BASE_PATH + '/v3/companies/{id}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-kmo-ipa').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "impactedPeriod": {
                                #         "startDate": "2021-01-01",
                                #         "endDate": "2025-01-01"
                                #     },
                                #     "fiscalExemptionRightsKmoIpa": [
                                #         {
                                #             "period": null
                                #         }
                                #     ]
                                # }

                    class closure_date_fiscal_year:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v3/companies/{id}/fiscal-information/closure-date-fiscal-year
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v3/companies/{id}/fiscal-information/closure-date-fiscal-year').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "fiscalYear": 0,
                            #     "closureDate": "string"
                            # }

                class company_number:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/companies/{id}/company-number
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/companies/{id}/company-number').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "companyNumber": "0448621832"
                        # }

                class address:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v3/companies/{id}/address
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/companies/{id}/address').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "street": "Dorpsstraat",
                        #     "houseNumber": "487C",
                        #     "box": "2A",
                        #     "city": "Leuven",
                        #     "postalCode": 3000,
                        #     "countryCode": "BE"
                        # }

                class transferred_employer_target_group_deductions:
                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v3/companies/{id}/transferred-employer-target-group-deductions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v3/companies/{id}/transferred-employer-target-group-deductions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "rights": {
                        #         "firstEmployeeTargetGroupDeductionRight": {
                        #             "actionRight": "APPLY",
                        #             "startDate": "2020-01-01",
                        #             "startQuarter": 20201,
                        #             "endQuarter": 20204,
                        #             "numberOfQuartersAppliedAtStart": 4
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
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "numberOfEmployees": 1
                        #         }
                        #     ]
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v3/companies
                """
                url = service.BASE_PATH + '/v3/companies'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "essReference": "COMPANY_1",
                #     "paymentReference": "ACERTANET COMPANY_1",
                #     "name": "FEGEKA",
                #     "companyNumber": "0448621832",
                #     "officialLanguage": "DUTCH",
                #     "address": {
                #         "street": "Dorpsstraat",
                #         "houseNumber": "487C",
                #         "box": "2A",
                #         "city": "Leuven",
                #         "postalCode": 3000,
                #         "countryCode": "BE"
                #     },
                #     "fiscalInformation": {
                #         "fiscalReference": "COMPANY_1",
                #         "fiscalPeriodicity": [
                #             {
                #                 "startYear": 2020,
                #                 "endYear": null,
                #                 "fiscalDeclarationPeriodicity": "MONTH"
                #             }
                #         ],
                #         "fiscalExemptionRights": {
                #             "fiscalExemptionRightsKmoIpa": [
                #                 {
                #                     "period": {
                #                         "startDate": "2021-01-01",
                #                         "endDate": "2025-01-01"
                #                     }
                #                 }
                #             ],
                #             "fiscalExemptionRightsStartUpEnterprise": [
                #                 {
                #                     "period": null,
                #                     "cbeRegistrationDate": "2021-01-01",
                #                     "size": "MICRO"
                #                 }
                #             ],
                #             "fiscalExemptionRightsScientificResearch": [
                #                 {
                #                     "period": null,
                #                     "smallOrMediumSizedEnterprise": true
                #                 }
                #             ]
                #         },
                #         "closureDateByFiscalYear": {}
                #     },
                #     "everesstStartDate": "2022-01-01"
                # }

    class v2:
        class structural_employee_agreements:
            class by_id:
                class working_times:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/working-times
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/working-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "workingTimes": [
                        #         {
                        #             "period": null,
                        #             "referenceDate": "2020-01-06",
                        #             "fullTimeWeeklyWorkingHours": 40.0,
                        #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                        #             "days": [
                        #                 {
                        #                     "dayNumber": 1,
                        #                     "employmentHours": 8.0,
                        #                     "careerBreaks": [
                        #                         {
                        #                             "type": "PART_TIME_PARENTAL_LEAVE",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "workSuspensions": [
                        #                         {
                        #                             "type": "WORK_SUSPENSION_MATERNITY",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                        #                 }
                        #             ]
                        #         }
                        #     ]
                        # }

                class transferred_wages_and_performances:
                    class synchronize:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/structural-employee-agreements/{id}/transferred-wages-and-performances/synchronize
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/transferred-wages-and-performances/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "calculatedWageElementsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "calculatedWageElements": [
                            #                 {
                            #                     "code": "0100",
                            #                     "amount": 2100,
                            #                     "units": 20,
                            #                     "amountBasedOnEmploymentFraction": 9700
                            #                 }
                            #             ]
                            #         }
                            #     ],
                            #     "basicWagePartsByPeriod": [
                            #         {
                            #             "period": null,
                            #             "basicWagePart": {
                            #                 "fullTimeBasicWage": 160.0,
                            #                 "wageType": "MONTHLY_WAGE"
                            #             }
                            #         }
                            #     ],
                            #     "calculatedPerformancesByDay": {},
                            #     "baremicTaxableWagesByPeriods": [
                            #         {
                            #             "period": null,
                            #             "baremicTaxableWages": {
                            #                 "baremicTaxedWage": 190.0,
                            #                 "annualBaremicTaxedWage": 180.0,
                            #                 "otherTransport": 170.0,
                            #                 "publicTransport": 160.0,
                            #                 "companyCar": 150.0
                            #             }
                            #         }
                            #     ],
                            #     "workBonusesByPeriod": [
                            #         {
                            #             "period": null,
                            #             "workBonus": 0.0
                            #         }
                            #     ]
                            # }

                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v2/structural-employee-agreements/{id}/transferred-wages-and-performances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/transferred-wages-and-performances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "calculatedWageElementsByPeriod": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "calculatedWageElements": [
                        #                 {
                        #                     "code": "0100",
                        #                     "amount": 2100,
                        #                     "units": 20,
                        #                     "amountBasedOnEmploymentFraction": 9700
                        #                 }
                        #             ]
                        #         }
                        #     ],
                        #     "basicWagePartsByPeriod": [
                        #         {
                        #             "period": null,
                        #             "basicWagePart": {
                        #                 "fullTimeBasicWage": 160.0,
                        #                 "wageType": "MONTHLY_WAGE"
                        #             }
                        #         }
                        #     ],
                        #     "calculatedPerformancesByDay": {},
                        #     "baremicTaxableWagesByPeriods": [
                        #         {
                        #             "period": null,
                        #             "baremicTaxableWages": {
                        #                 "baremicTaxedWage": 190.0,
                        #                 "annualBaremicTaxedWage": 180.0,
                        #                 "otherTransport": 170.0,
                        #                 "publicTransport": 160.0,
                        #                 "companyCar": 150.0
                        #             }
                        #         }
                        #     ],
                        #     "workBonusesByPeriod": [
                        #         {
                        #             "period": null,
                        #             "workBonus": 0.0
                        #         }
                        #     ]
                        # }

                class target_group_deductions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/target-group-deductions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/target-group-deductions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "noRecentSustainableWorkExperienceFlanders": {
                        #         "startDate": "2020-01-01"
                        #     },
                        #     "elderlyUnemployedWallonia": {
                        #         "startDate": "2020-01-01"
                        #     }
                        # }

                class structural_employment_period:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/structural-employment-period
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/structural-employment-period').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "structuralEmploymentPeriod": null
                        # }

                class skip_guaranteed_wage_conditions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/skip-guaranteed-wage-conditions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/skip-guaranteed-wage-conditions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "skipGuaranteedWageConditions": false
                        # }

                class seniority_date:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/seniority-date
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/seniority-date').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "seniorityDate": "2021-12-31"
                        # }

                class reimbursements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/reimbursements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "reimbursements": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "PENALTIES_REIMBURSEMENT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class payment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/payment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/payment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paymentType": "BANK_TRANSFER",
                        #     "companyBankAccount": {
                        #         "iban": "BE56258083902788",
                        #         "bic": "KREDBEBB"
                        #     },
                        #     "personBankAccount": null
                        # }

                class pay_frequency:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/pay-frequency
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/pay-frequency').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # "MONTH"

                class paid_expenses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/paid-expenses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "paidExpenses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class non_recurrent_result_related_bonuses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/non-recurrent-result-related-bonuses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/non-recurrent-result-related-bonuses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "nonRecurrentResultRelatedBonuses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "NON_RECURRENT_RESULT_RELATED_BONUS_SAME_PAYOUT_YEAR",
                        #                 "referenceYear": 2025
                        #             }
                        #         ]
                        #     }
                        # ]

                class mobility_budgets:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/mobility-budgets
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/mobility-budgets').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "year": 2026,
                        #         "amount": 1500.0
                        #     }
                        # ]

                class imposed_wage_advances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/imposed-wage-advances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedWageAdvances": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/imposed-gross-wage-elements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedGrossWageElements": [
                        #         {
                        #             "code": "0100",
                        #             "period": null,
                        #             "baseAmount": 3500,
                        #             "imposedResult": null,
                        #             "unitAmount": null,
                        #             "units": null
                        #         }
                        #     ]
                        # }

                class force_majeure_legal_vacation_transfer:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/force-majeure-legal-vacation-transfer
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/force-majeure-legal-vacation-transfer').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "calendarYear": 2024,
                        #     "numberOfHours": 8
                        # }

                class flexible_reward_plan:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/flexible-reward-plan
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/flexible-reward-plan').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "endOfYearWageBonusesTradeOff": [
                        #         {
                        #             "period": null,
                        #             "amount": 100.0
                        #         }
                        #     ],
                        #     "sectoralWageBonusesTradeOff": [
                        #         null
                        #     ]
                        # }

                class fiscal_exemptions_scientific_research:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/fiscal-exemptions-scientific-research
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/fiscal-exemptions-scientific-research').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fiscalExemptionsScientificResearch": [
                        #         {
                        #             "period": null,
                        #             "exemptionDecimalFraction": 0.5001,
                        #             "type": "YOUNG_INNOVATIVE_COMPANIES"
                        #         }
                        #     ]
                        # }

                class financial_products:
                    class stock_options:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/structural-employee-agreements/{id}/financial-products/stock-options
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/financial-products/stock-options').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "stockOptionsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "stockOptions": [
                            #                 {
                            #                     "value": 55.0,
                            #                     "taxWithholdingAtSource": 55.0,
                            #                     "valuatedPercentage": 99.01,
                            #                     "definition": "STOCK_OPTION_OUTSIDE_STOCK_OPTION_LAW"
                            #                 }
                            #             ]
                            #         }
                            #     ]
                            # }

                class financial_allocation_rules:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/financial-allocation-rules
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "financialAllocationRules": [
                        #         {
                        #             "allocations": {},
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class finalization_group:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/finalization-group
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/finalization-group').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # 9999

                class fictitious_seniority_dates:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/fictitious-seniority-dates
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/fictitious-seniority-dates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fictitiousSeniorityDates": [
                        #         {
                        #             "period": null,
                        #             "date": "2020-03-03"
                        #         }
                        #     ]
                        # }

                class establishment_units:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/establishment-units
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/establishment-units').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "establishmentUnits": [
                        #         {
                        #             "period": null,
                        #             "establishmentUnitNumber": 2123456789,
                        #             "region": "FLANDERS"
                        #         }
                        #     ]
                        # }

                class employment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/employment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/employment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "natureOfWork": "WHITE_COLLAR",
                        #     "nssoWorkerCode": 495,
                        #     "nssoEmployerClassCode": "010",
                        #     "jointCommittee": 200,
                        #     "retired": false,
                        #     "nssoRiskClasses": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "code": 401
                        #         }
                        #     ],
                        #     "reasonRefusedOccasionalEmploymentPeriodByDimona": "LATE_DIMONA_DECLARATION",
                        #     "salesRepresentative": true,
                        #     "apprentice": false
                        # }

                class company_cars:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/company-cars
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/company-cars').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "assignCompanyCars": {}
                        # }

                class commutes:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/commutes
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "commutes": [
                        #         {
                        #             "distance": 55.0,
                        #             "payoutRate": 100.0,
                        #             "frequency": "WORKING_DAYS",
                        #             "period": null,
                        #             "rateType": "MONTH",
                        #             "calculationMethod": "MONTHLY_AMOUNT",
                        #             "transportType": "PRIVATE"
                        #         }
                        #     ]
                        # }

                    class synchronize:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/structural-employee-agreements/{id}/commutes/synchronize
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/commutes/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "impactedPeriod": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "commutes": [
                            #         {
                            #             "distance": 55.0,
                            #             "payoutRate": 100.0,
                            #             "frequency": "WORKING_DAYS",
                            #             "period": null,
                            #             "rateType": "MONTH",
                            #             "calculationMethod": "MONTHLY_AMOUNT",
                            #             "transportType": "PRIVATE"
                            #         }
                            #     ]
                            # }

                class cancel:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/cancel
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/cancel').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class calendar:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/calendar
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {}

                class bicycle_allowances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/bicycle-allowances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "bicycleAllowances": [
                        #         {
                        #             "distance": 55.0,
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class basic_wages:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/basic-wages
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/basic-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "basicWages": [
                        #         {
                        #             "period": null,
                        #             "fullTimeBasicWage": 15.0,
                        #             "wageAboveWageScale": 20.0,
                        #             "wageAboveWageScalePhasingOut": 30.0,
                        #             "wageType": "MONTHLY_WAGE",
                        #             "wageCategoryName": "A"
                        #         }
                        #     ]
                        # }

                class activation_allowance:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/activation-allowance
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/activation-allowance').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "allowance": {
                        #         "startDate": "2025-01-01",
                        #         "type": "ACTIVA_BRUSSELS",
                        #         "delayedStartDate": "2025-05-01"
                        #     }
                        # }

                class accounting_divisions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/structural-employee-agreements/{id}/accounting-divisions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "accountingDivisions": [
                        #         {
                        #             "accountingOrganization": "ACC_DIV_1",
                        #             "accountingProfile": "02",
                        #             "costCenters": [
                        #                 {
                        #                     "value": "COST_CENTER_1",
                        #                     "decimalFraction": 1.0
                        #                 }
                        #             ],
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class transferred_social_risk_worker_records:
                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v2/structural-employee-agreements/{id}/transferred-social-risk-worker-records
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/transferred-social-risk-worker-records').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "transferSocialRiskWorkerRecords": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "nssoEmployerClassCode": 495,
                        #             "nssoWorkerCode": "010",
                        #             "transferSocialRiskOccupationRecord": {
                        #                 "period": null,
                        #                 "jointCommittee": "888.77.66",
                        #                 "workingDaysSystem": 5.0,
                        #                 "employmentFraction": {
                        #                     "numerator": 35.0,
                        #                     "denominator": 40.0
                        #                 },
                        #                 "contractType": "FULL_TIME",
                        #                 "reorganisationMeasure": 1,
                        #                 "employmentPromotion": 2,
                        #                 "workerStatus": "T",
                        #                 "retired": true,
                        #                 "apprenticeship": true,
                        #                 "remunerationMethod": "TASK",
                        #                 "positionCode": 3,
                        #                 "flyingStaffClass": "PILOT",
                        #                 "teacherPaymentMethod": "TENTH",
                        #                 "establishmentUnitNumber": 2123456789,
                        #                 "contractEmploymentFraction": null
                        #             }
                        #         }
                        #     ]
                        # }

                class transferred_social_risk_declarations:
                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v2/structural-employee-agreements/{id}/transferred-social-risk-declarations
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/structural-employee-agreements/{id}/transferred-social-risk-declarations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "lastWech002RiskStartDate": "2021-01-01",
                        #     "lastWech009RiskStartDate": "2021-01-01"
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v2/structural-employee-agreements
                """
                url = service.BASE_PATH + '/v2/structural-employee-agreements'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "personId": "7c36226b-4535-425c-a188-0313314fee70",
                #     "serviceGroupId": "066106dc-4bc3-41cf-b1c9-723bfffc0e80",
                #     "structuralEmployeeAgreementEssReference": "STRUCTURAL_EMPLOYEE_AGREEMENT_1",
                #     "essAgreement": "AGREEMENT_1",
                #     "structuralEmploymentPeriod": null,
                #     "payFrequency": "MONTH",
                #     "establishmentUnits": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "establishmentUnitNumber": 2123456789,
                #             "region": "FLANDERS"
                #         }
                #     ],
                #     "paymentInformation": {
                #         "paymentType": "BANK_TRANSFER",
                #         "companyBankAccount": {
                #             "iban": "BE56258083902788",
                #             "bic": "KREDBEBB"
                #         },
                #         "personBankAccount": null
                #     },
                #     "finalizationGroup": 9999,
                #     "seniorityDate": "2020-01-01",
                #     "skipGuaranteedWageConditions": true,
                #     "workingTimes": [
                #         {
                #             "period": null,
                #             "referenceDate": "2020-01-06",
                #             "fullTimeWeeklyWorkingHours": 40.0,
                #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                #             "days": [
                #                 {
                #                     "dayNumber": 1,
                #                     "employmentHours": 8.0,
                #                     "careerBreaks": [
                #                         {
                #                             "type": "PART_TIME_PARENTAL_LEAVE",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "workSuspensions": [
                #                         {
                #                             "type": "WORK_SUSPENSION_MATERNITY",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                #                 }
                #             ]
                #         }
                #     ],
                #     "employmentInformation": {
                #         "natureOfWork": "WHITE_COLLAR",
                #         "nssoWorkerCode": 495,
                #         "nssoEmployerClassCode": "010",
                #         "jointCommittee": 200,
                #         "retired": false,
                #         "nssoRiskClasses": [
                #             {
                #                 "period": null,
                #                 "code": 401
                #             }
                #         ],
                #         "reasonRefusedOccasionalEmploymentPeriodByDimona": "LATE_DIMONA_DECLARATION",
                #         "salesRepresentative": true,
                #         "apprentice": false
                #     },
                #     "forceMajeureLegalVacationTransferByCalendarYear": {}
                # }

        class persons:
            class by_id:
                class vacation_certificates:
                    class by_vacation_certificate_id:
                        @staticmethod
                        async def put(client, id, vacation_certificate_id, data=None) -> dict:
                            """
                            PUT /v2/persons/{id}/vacation-certificates/{vacationCertificateId}
                            Path params: id (required), vacationCertificateId (required)
                            """
                            path_params = {
                                'id': id,
                                'vacationCertificateId': vacation_certificate_id,
                            }
                            url = (service.BASE_PATH + '/v2/persons/{id}/vacation-certificates/{vacationCertificateId}').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "period": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "employments": [
                            #         {
                            #             "period": null,
                            #             "employmentFraction": {
                            #                 "numerator": 35.0,
                            #                 "denominator": 40.0
                            #             },
                            #             "nonAssimilatedHours": 10,
                            #             "youthAndSeniorVacationHours": 3
                            #         }
                            #     ],
                            #     "takenVacations": [
                            #         {
                            #             "period": null,
                            #             "employmentFraction": null,
                            #             "takenVacationHours": 10
                            #         }
                            #     ],
                            #     "blueCollarInformation": {
                            #         "totalGrossVacationPay": 180.0,
                            #         "grossYearWage108Percent": 190.0
                            #     },
                            #     "whiteCollarInformation": {
                            #         "singleVacationPay": 10.0,
                            #         "doubleVacationPay": 11.0,
                            #         "supplementaryDoubleVacationPay": 12.0,
                            #         "interim": true
                            #     },
                            #     "calculationDate": "2020-01-01"
                            # }

                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v2/persons/{id}/vacation-certificates
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/vacation-certificates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "employments": [
                        #         {
                        #             "period": null,
                        #             "employmentFraction": {
                        #                 "numerator": 35.0,
                        #                 "denominator": 40.0
                        #             },
                        #             "nonAssimilatedHours": 10,
                        #             "youthAndSeniorVacationHours": 3
                        #         }
                        #     ],
                        #     "takenVacations": [
                        #         {
                        #             "period": null,
                        #             "employmentFraction": null,
                        #             "takenVacationHours": 10
                        #         }
                        #     ],
                        #     "blueCollarInformation": {
                        #         "totalGrossVacationPay": 180.0,
                        #         "grossYearWage108Percent": 190.0
                        #     },
                        #     "whiteCollarInformation": {
                        #         "singleVacationPay": 10.0,
                        #         "doubleVacationPay": 11.0,
                        #         "supplementaryDoubleVacationPay": 12.0,
                        #         "interim": true
                        #     },
                        #     "calculationDate": "2020-01-01",
                        #     "essReference": "VACATION_CERTIFICATE_1"
                        # }

                class transferred_legal_vacation_force_majeures_from_certificates:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/transferred-legal-vacation-force-majeures-from-certificates
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/transferred-legal-vacation-force-majeures-from-certificates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedYears": [
                        #         0
                        #     ],
                        #     "transferredLegalVacationForceMajeuresFromCertificates": [
                        #         {
                        #             "yearOfOrigin": 2024,
                        #             "employmentFraction": {
                        #                 "numerator": 35.0,
                        #                 "denominator": 40.0
                        #             },
                        #             "numberOfDaysPerWeek": 5,
                        #             "currentBalance": 24.0,
                        #             "originalBalance": 32.0,
                        #             "expiryDate": "2026-12-31"
                        #         }
                        #     ]
                        # }

                class ssin:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/ssin
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/ssin').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "ssin": 93051822361
                        # }

                class settlements_behaviour:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/settlements-behaviour
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/settlements-behaviour').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "netAmountToRecoverEnabled": true,
                        #     "netDirectCompensationEnabled": true
                        # }

                class refused_full_time_employments:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/refused-full-time-employments
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/refused-full-time-employments').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "refusedFullTimeEmployments": [
                        #         {
                        #             "year": 2020,
                        #             "month": "JANUARY"
                        #         }
                        #     ]
                        # }

                class progressive_work_resumption_permissions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/progressive-work-resumption-permissions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/progressive-work-resumption-permissions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "progressiveWorkResumptionPermissions": [
                        #         {
                        #             "initialMedicalAbsenceDate": "2023-01-01",
                        #             "period": null,
                        #             "initialMedicalAbsenceOrigin": "PRIVATE",
                        #             "initialMedicalAbsenceReason": "ILLNESS"
                        #         }
                        #     ]
                        # }

                class name:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/name
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/name').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "firstName": "Anne",
                        #     "lastName": "Van A"
                        # }

                class languages:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/languages
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/languages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "officialLanguage": "DUTCH",
                        #     "usedLanguage": "DUTCH"
                        # }

                class involuntary_part_times:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/involuntary-part-times
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/involuntary-part-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "involuntaryPartTimes": [
                        #         {
                        #             "code": "WITH_GUARANTEED_INCOME_BENEFIT",
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class fiscal_volunteerisms:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/fiscal-volunteerisms
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/fiscal-volunteerisms').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fiscalVolunteerisms": [
                        #         {
                        #             "amount": 1000,
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class fiscal_situations:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/fiscal-situations
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/fiscal-situations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "fiscalSituations": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "currentCivilState": "MARRIED",
                        #             "disabled": false,
                        #             "partner": {
                        #                 "incomeCode": "PROFESSIONAL_INCOME",
                        #                 "disabled": false,
                        #                 "birthDate": "1987-06-22"
                        #             },
                        #             "dependents": {
                        #                 "dependentChildren": 3,
                        #                 "disabledDependentChildren": 0,
                        #                 "elderlyDependents": 2,
                        #                 "elderlyDisabledDependents": 0,
                        #                 "elderlyDependentsInNeedOfCare": 0,
                        #                 "otherDependents": 1,
                        #                 "otherDisabledDependents": 0
                        #             },
                        #             "youngEmployee": false
                        #         }
                        #     ]
                        # }

                class calendars:
                    class simulate:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/persons/{id}/calendars/simulate
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/persons/{id}/calendars/simulate').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "calendarDaysByAgreement": {}
                            # }

                class birth_date:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/birth-date
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/birth-date').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "birthDate": "1993-05-18"
                        # }

                class belgian_regions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/belgian-regions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/belgian-regions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "belgianRegions": [
                        #         {
                        #             "region": "FLEMISH_REGION",
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class address:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/persons/{id}/address
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/address').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "street": "Dorpsstraat",
                        #     "houseNumber": "487C",
                        #     "box": "2A",
                        #     "city": "Leuven",
                        #     "postalCode": 3000,
                        #     "countryCode": "BE"
                        # }

                class transferred_person_social_risk_declarations:
                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v2/persons/{id}/transferred-person-social-risk-declarations
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/persons/{id}/transferred-person-social-risk-declarations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "incompleteWorkResumptionDeclaration": true
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v2/persons
                """
                url = service.BASE_PATH + '/v2/persons'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "personName": {
                #         "firstName": "Anne",
                #         "lastName": "Van A"
                #     },
                #     "birthDate": "1993-05-18",
                #     "essReference": "PERSON_1",
                #     "ssin": 93051822361,
                #     "languages": {
                #         "officialLanguage": "DUTCH",
                #         "usedLanguage": "DUTCH"
                #     },
                #     "fiscalSituations": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "currentCivilState": "MARRIED",
                #             "disabled": false,
                #             "partner": {
                #                 "incomeCode": "PROFESSIONAL_INCOME",
                #                 "disabled": false,
                #                 "birthDate": "1987-06-22"
                #             },
                #             "dependents": {
                #                 "dependentChildren": 3,
                #                 "disabledDependentChildren": 0,
                #                 "elderlyDependents": 2,
                #                 "elderlyDisabledDependents": 0,
                #                 "elderlyDependentsInNeedOfCare": 0,
                #                 "otherDependents": 1,
                #                 "otherDisabledDependents": 0
                #             },
                #             "youngEmployee": false
                #         }
                #     ],
                #     "address": {
                #         "street": "Dorpsstraat",
                #         "houseNumber": "487C",
                #         "box": "2A",
                #         "city": "Leuven",
                #         "postalCode": 3000,
                #         "countryCode": "BE"
                #     },
                #     "settlementsBehaviour": {
                #         "netAmountToRecoverEnabled": true,
                #         "netDirectCompensationEnabled": true
                #     },
                #     "companyId": "7c36226b-4535-425c-a188-0313314fee70"
                # }

        class occasional_employee_agreements:
            class by_id:
                class working_times:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/working-times
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/working-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "workingTimes": [
                        #         {
                        #             "period": null,
                        #             "referenceDate": "2020-01-06",
                        #             "fullTimeWeeklyWorkingHours": 40.0,
                        #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                        #             "days": [
                        #                 {
                        #                     "dayNumber": 1,
                        #                     "employmentHours": 8.0,
                        #                     "careerBreaks": [
                        #                         {
                        #                             "type": "PART_TIME_PARENTAL_LEAVE",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "workSuspensions": [
                        #                         {
                        #                             "type": "WORK_SUSPENSION_MATERNITY",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                        #                 }
                        #             ]
                        #         }
                        #     ]
                        # }

                class skip_guaranteed_wage_conditions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/skip-guaranteed-wage-conditions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/skip-guaranteed-wage-conditions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "skipGuaranteedWageConditions": false
                        # }

                class seniority_date:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/seniority-date
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/seniority-date').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "seniorityDate": "2021-12-31"
                        # }

                class reimbursements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/reimbursements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "reimbursements": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "PENALTIES_REIMBURSEMENT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class payment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/payment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/payment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paymentType": "BANK_TRANSFER",
                        #     "companyBankAccount": {
                        #         "iban": "BE56258083902788",
                        #         "bic": "KREDBEBB"
                        #     },
                        #     "personBankAccount": null
                        # }

                class pay_frequency:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/pay-frequency
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/pay-frequency').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # "MONTH"

                class paid_expenses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/paid-expenses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "paidExpenses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class non_recurrent_result_related_bonuses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/non-recurrent-result-related-bonuses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/non-recurrent-result-related-bonuses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "nonRecurrentResultRelatedBonuses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "NON_RECURRENT_RESULT_RELATED_BONUS_SAME_PAYOUT_YEAR",
                        #                 "referenceYear": 2025
                        #             }
                        #         ]
                        #     }
                        # ]

                class imposed_wage_advances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/imposed-wage-advances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedWageAdvances": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/imposed-gross-wage-elements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedGrossWageElements": [
                        #         {
                        #             "code": "0100",
                        #             "period": null,
                        #             "baseAmount": 3500,
                        #             "imposedResult": null,
                        #             "unitAmount": null,
                        #             "units": null
                        #         }
                        #     ]
                        # }

                class fiscal_exemptions_scientific_research:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/fiscal-exemptions-scientific-research
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/fiscal-exemptions-scientific-research').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fiscalExemptionsScientificResearch": [
                        #         {
                        #             "period": null,
                        #             "exemptionDecimalFraction": 0.5001,
                        #             "type": "YOUNG_INNOVATIVE_COMPANIES"
                        #         }
                        #     ]
                        # }

                class financial_products:
                    class stock_options:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/occasional-employee-agreements/{id}/financial-products/stock-options
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/financial-products/stock-options').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "stockOptionsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "stockOptions": [
                            #                 {
                            #                     "value": 55.0,
                            #                     "taxWithholdingAtSource": 55.0,
                            #                     "valuatedPercentage": 99.01,
                            #                     "definition": "STOCK_OPTION_OUTSIDE_STOCK_OPTION_LAW"
                            #                 }
                            #             ]
                            #         }
                            #     ]
                            # }

                class financial_allocation_rules:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/financial-allocation-rules
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "financialAllocationRules": [
                        #         {
                        #             "allocations": {},
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class finalization_group:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/finalization-group
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/finalization-group').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # 9999

                class fictitious_seniority_dates:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/fictitious-seniority-dates
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/fictitious-seniority-dates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fictitiousSeniorityDates": [
                        #         {
                        #             "period": null,
                        #             "date": "2020-03-03"
                        #         }
                        #     ]
                        # }

                class establishment_units:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/establishment-units
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/establishment-units').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "establishmentUnits": [
                        #         {
                        #             "period": null,
                        #             "establishmentUnitNumber": 2123456789,
                        #             "region": "FLANDERS"
                        #         }
                        #     ]
                        # }

                class employment_periods:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/employment-periods
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/employment-periods').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "employmentPeriods": [
                        #         {
                        #             "contractualStartDate": "2020-03-03",
                        #             "contractualEndDate": "2020-03-03"
                        #         }
                        #     ]
                        # }

                class employment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/employment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/employment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "natureOfWork": "WHITE_COLLAR",
                        #     "nssoWorkerCode": 495,
                        #     "nssoEmployerClassCode": "010",
                        #     "jointCommittee": 200,
                        #     "retired": false,
                        #     "nssoRiskClasses": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "code": 401
                        #         }
                        #     ]
                        # }

                class company_cars:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/company-cars
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/company-cars').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "assignCompanyCars": {}
                        # }

                class commutes:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/commutes
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "commutes": [
                        #         {
                        #             "distance": 55.0,
                        #             "payoutRate": 100.0,
                        #             "frequency": "WORKING_DAYS",
                        #             "period": null,
                        #             "rateType": "MONTH",
                        #             "calculationMethod": "MONTHLY_AMOUNT",
                        #             "transportType": "PRIVATE"
                        #         }
                        #     ]
                        # }

                    class synchronize:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/occasional-employee-agreements/{id}/commutes/synchronize
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/commutes/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "impactedPeriod": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "commutes": [
                            #         {
                            #             "distance": 55.0,
                            #             "payoutRate": 100.0,
                            #             "frequency": "WORKING_DAYS",
                            #             "period": null,
                            #             "rateType": "MONTH",
                            #             "calculationMethod": "MONTHLY_AMOUNT",
                            #             "transportType": "PRIVATE"
                            #         }
                            #     ]
                            # }

                class calendar:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/calendar
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {}

                class bicycle_allowances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/bicycle-allowances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "bicycleAllowances": [
                        #         {
                        #             "distance": 55.0,
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class basic_wages:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/basic-wages
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/basic-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "basicWages": [
                        #         {
                        #             "period": null,
                        #             "fullTimeBasicWage": 15.0,
                        #             "wageAboveWageScale": 20.0,
                        #             "wageAboveWageScalePhasingOut": 30.0,
                        #             "wageType": "MONTHLY_WAGE",
                        #             "wageCategoryName": "A"
                        #         }
                        #     ]
                        # }

                class accounting_divisions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/occasional-employee-agreements/{id}/accounting-divisions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/occasional-employee-agreements/{id}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "accountingDivisions": [
                        #         {
                        #             "accountingOrganization": "ACC_DIV_1",
                        #             "accountingProfile": "02",
                        #             "costCenters": [
                        #                 {
                        #                     "value": "COST_CENTER_1",
                        #                     "decimalFraction": 1.0
                        #                 }
                        #             ],
                        #             "period": null
                        #         }
                        #     ]
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v2/occasional-employee-agreements
                """
                url = service.BASE_PATH + '/v2/occasional-employee-agreements'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "personId": "7c36226b-4535-425c-a188-0313314fee70",
                #     "serviceGroupId": "066106dc-4bc3-41cf-b1c9-723bfffc0e80",
                #     "occasionalEmployeeAgreementEssReference": "OCCASIONAL_EMPLOYEE_AGREEMENT_1",
                #     "essAgreement": "AGREEMENT_1",
                #     "employmentPeriods": [
                #         {
                #             "contractualStartDate": "2020-03-03",
                #             "contractualEndDate": "2020-03-03"
                #         }
                #     ],
                #     "payFrequency": "MONTH",
                #     "establishmentUnits": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "establishmentUnitNumber": 2123456789,
                #             "region": "FLANDERS"
                #         }
                #     ],
                #     "paymentInformation": {
                #         "paymentType": "BANK_TRANSFER",
                #         "companyBankAccount": {
                #             "iban": "BE56258083902788",
                #             "bic": "KREDBEBB"
                #         },
                #         "personBankAccount": null
                #     },
                #     "finalizationGroup": 9999,
                #     "seniorityDate": "2020-01-01",
                #     "skipGuaranteedWageConditions": true,
                #     "workingTimes": [
                #         {
                #             "period": null,
                #             "referenceDate": "2020-01-06",
                #             "fullTimeWeeklyWorkingHours": 40.0,
                #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                #             "days": [
                #                 {
                #                     "dayNumber": 1,
                #                     "employmentHours": 8.0,
                #                     "careerBreaks": [
                #                         {
                #                             "type": "PART_TIME_PARENTAL_LEAVE",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "workSuspensions": [
                #                         {
                #                             "type": "WORK_SUSPENSION_MATERNITY",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                #                 }
                #             ]
                #         }
                #     ],
                #     "employmentInformation": {
                #         "natureOfWork": "WHITE_COLLAR",
                #         "nssoWorkerCode": 495,
                #         "nssoEmployerClassCode": "010",
                #         "jointCommittee": 200,
                #         "retired": false,
                #         "nssoRiskClasses": [
                #             {
                #                 "period": null,
                #                 "code": 401
                #             }
                #         ]
                #     }
                # }

        class managing_director_agreements:
            class by_id:
                class reimbursements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/reimbursements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "reimbursements": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "PENALTIES_REIMBURSEMENT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class payment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/payment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/payment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paymentType": "BANK_TRANSFER",
                        #     "companyBankAccount": {
                        #         "iban": "BE56258083902788",
                        #         "bic": "KREDBEBB"
                        #     },
                        #     "personBankAccount": null
                        # }

                class paid_expenses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/paid-expenses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "paidExpenses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class managing_director_agreement_period:
                    class inactive_periods:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/managing-director-agreements/{id}/managing-director-agreement-period/inactive-periods
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/managing-director-agreement-period/inactive-periods').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "impactedPeriod": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "inactivePeriods": [
                            #         null
                            #     ]
                            # }

                    class change:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/managing-director-agreements/{id}/managing-director-agreement-period/change
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/managing-director-agreement-period/change').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "startDate": "2021-01-01",
                            #     "endDate": "2025-01-01"
                            # }

                class imposed_wage_advances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/imposed-wage-advances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedWageAdvances": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_tax_withholdings:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/imposed-tax-withholdings
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/imposed-tax-withholdings').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "periodicTaxWithholdings": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ],
                        #     "nonPeriodicTaxWithholdings": [
                        #         null
                        #     ]
                        # }

                class imposed_net_amounts:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/imposed-net-amounts
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/imposed-net-amounts').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedNetAmounts": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/imposed-gross-wage-elements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedGrossWageElements": [
                        #         {
                        #             "code": "0100",
                        #             "period": null,
                        #             "baseAmount": 3500,
                        #             "imposedResult": null,
                        #             "unitAmount": null,
                        #             "units": null
                        #         }
                        #     ]
                        # }

                class financial_products:
                    class stock_options:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/managing-director-agreements/{id}/financial-products/stock-options
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/financial-products/stock-options').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "stockOptionsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "stockOptions": [
                            #                 {
                            #                     "value": 55.0,
                            #                     "taxWithholdingAtSource": 55.0,
                            #                     "valuatedPercentage": 99.01,
                            #                     "definition": "STOCK_OPTION_OUTSIDE_STOCK_OPTION_LAW"
                            #                 }
                            #             ]
                            #         }
                            #     ]
                            # }

                class financial_allocation_rules:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/financial-allocation-rules
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "financialAllocationRules": [
                        #         {
                        #             "allocations": {},
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class finalization_group:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/finalization-group
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/finalization-group').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # 9999

                class extended_wage_calculation_end_date:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/extended-wage-calculation-end-date
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/extended-wage-calculation-end-date').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "date": "2021-01-01"
                        # }

                class company_cars:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/company-cars
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/company-cars').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "assignCompanyCars": {}
                        # }

                class cancel:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/cancel
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/cancel').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class accounting_divisions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/managing-director-agreements/{id}/accounting-divisions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/managing-director-agreements/{id}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "accountingDivisions": [
                        #         {
                        #             "accountingOrganization": "ACC_DIV_1",
                        #             "accountingProfile": "02",
                        #             "costCenters": [
                        #                 {
                        #                     "value": "COST_CENTER_1",
                        #                     "decimalFraction": 1.0
                        #                 }
                        #             ],
                        #             "period": null
                        #         }
                        #     ]
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v2/managing-director-agreements
                """
                url = service.BASE_PATH + '/v2/managing-director-agreements'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "managingDirectorAgreementEssReference": "MANAGING_DIRECTOR_AGREEMENT_1",
                #     "essAgreement": "MANAGING_DIRECTOR_AGREEMENT_1",
                #     "managingDirectorAgreementPeriod": {
                #         "startDate": "2021-01-01",
                #         "endDate": "2025-01-01",
                #         "inactivePeriods": [
                #             {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             }
                #         ]
                #     },
                #     "paymentInformation": {
                #         "paymentType": "BANK_TRANSFER",
                #         "companyBankAccount": {
                #             "iban": "BE56258083902788",
                #             "bic": "KREDBEBB"
                #         },
                #         "personBankAccount": null
                #     },
                #     "finalizationGroup": 9999,
                #     "personId": "7c36226b-4535-425c-a188-0313314fee70",
                #     "serviceGroupId": "066106dc-4bc3-41cf-b1c9-723bfffc0e80"
                # }

        class individual_vocational_training_agreements:
            class by_id:
                class working_times:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/working-times
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/working-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "workingTimes": [
                        #         {
                        #             "period": null,
                        #             "referenceDate": "2020-01-06",
                        #             "fullTimeWeeklyWorkingHours": 40.0,
                        #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                        #             "days": [
                        #                 {
                        #                     "dayNumber": 1,
                        #                     "employmentHours": 8.0,
                        #                     "careerBreaks": [
                        #                         {
                        #                             "type": "PART_TIME_PARENTAL_LEAVE",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "workSuspensions": [
                        #                         {
                        #                             "type": "WORK_SUSPENSION_MATERNITY",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                        #                 }
                        #             ]
                        #         }
                        #     ]
                        # }

                class reimbursements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/reimbursements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "reimbursements": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "PENALTIES_REIMBURSEMENT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class payment_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/payment-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/payment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paymentType": "BANK_TRANSFER",
                        #     "companyBankAccount": {
                        #         "iban": "BE56258083902788",
                        #         "bic": "KREDBEBB"
                        #     },
                        #     "personBankAccount": null
                        # }

                class paid_expenses:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/paid-expenses
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "paidExpenses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class individual_vocational_training_defined_employment_period:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/individual-vocational-training-defined-employment-period
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/individual-vocational-training-defined-employment-period').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "individualVocationalTrainingDefinedEmploymentPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01",
                        #         "termination": null
                        #     }
                        # }

                class imposed_wage_advances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/imposed-wage-advances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedWageAdvances": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/imposed-gross-wage-elements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedGrossWageElements": [
                        #         {
                        #             "code": "0100",
                        #             "period": null,
                        #             "baseAmount": 3500,
                        #             "imposedResult": null,
                        #             "unitAmount": null,
                        #             "units": null
                        #         }
                        #     ]
                        # }

                class financial_allocation_rules:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/financial-allocation-rules
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "financialAllocationRules": [
                        #         {
                        #             "allocations": {},
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class finalization_group:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/finalization-group
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/finalization-group').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # 9999

                class establishment_units:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/establishment-units
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/establishment-units').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "establishmentUnits": [
                        #         {
                        #             "period": null,
                        #             "establishmentUnitNumber": 2123456789,
                        #             "region": "FLANDERS"
                        #         }
                        #     ]
                        # }

                class commutes:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/commutes
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "commutes": [
                        #         {
                        #             "distance": 55.0,
                        #             "payoutRate": 100.0,
                        #             "frequency": "WORKING_DAYS",
                        #             "period": null,
                        #             "rateType": "MONTH",
                        #             "calculationMethod": "MONTHLY_AMOUNT",
                        #             "transportType": "PRIVATE"
                        #         }
                        #     ]
                        # }

                    class synchronize:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/individual-vocational-training-agreements/{id}/commutes/synchronize
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/commutes/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "impactedPeriod": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "commutes": [
                            #         {
                            #             "distance": 55.0,
                            #             "payoutRate": 100.0,
                            #             "frequency": "WORKING_DAYS",
                            #             "period": null,
                            #             "rateType": "MONTH",
                            #             "calculationMethod": "MONTHLY_AMOUNT",
                            #             "transportType": "PRIVATE"
                            #         }
                            #     ]
                            # }

                class cancel:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/cancel
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/cancel').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class calendar:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/calendar
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {}

                class bicycle_allowances:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/bicycle-allowances
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "bicycleAllowances": [
                        #         {
                        #             "distance": 55.0,
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class accounting_divisions:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/individual-vocational-training-agreements/{id}/accounting-divisions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/individual-vocational-training-agreements/{id}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "accountingDivisions": [
                        #         {
                        #             "accountingOrganization": "ACC_DIV_1",
                        #             "accountingProfile": "02",
                        #             "costCenters": [
                        #                 {
                        #                     "value": "COST_CENTER_1",
                        #                     "decimalFraction": 1.0
                        #                 }
                        #             ],
                        #             "period": null
                        #         }
                        #     ]
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v2/individual-vocational-training-agreements
                """
                url = service.BASE_PATH + '/v2/individual-vocational-training-agreements'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "personId": "7c36226b-4535-425c-a188-0313314fee70",
                #     "serviceGroupId": "066106dc-4bc3-41cf-b1c9-723bfffc0e80",
                #     "individualVocationalTrainingAgreementEssReference": "INDIVIDUAL_VOCATIONAL_TRAINING_AGREEMENT_1",
                #     "essAgreement": "INDIVIDUAL_VOCATIONAL_TRAINING_AGREEMENT_1",
                #     "jointCommittee": 200,
                #     "individualVocationalTrainingDefinedEmploymentPeriod": {
                #         "startDate": "2021-01-01",
                #         "endDate": "2025-01-01",
                #         "termination": null
                #     },
                #     "paymentInformation": {
                #         "paymentType": "BANK_TRANSFER",
                #         "companyBankAccount": {
                #             "iban": "BE56258083902788",
                #             "bic": "KREDBEBB"
                #         },
                #         "personBankAccount": null
                #     },
                #     "finalizationGroup": 9999,
                #     "establishmentUnits": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "establishmentUnitNumber": 2123456789,
                #             "region": "FLANDERS"
                #         }
                #     ],
                #     "workingTimes": [
                #         {
                #             "period": null,
                #             "referenceDate": "2020-01-06",
                #             "fullTimeWeeklyWorkingHours": 40.0,
                #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                #             "days": [
                #                 {
                #                     "dayNumber": 1,
                #                     "employmentHours": 8.0
                #                 }
                #             ]
                #         }
                #     ]
                # }

        class debt_files:
            class by_id:
                class number_of_dependent_children:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/debt-files/{id}/number-of-dependent-children
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/debt-files/{id}/number-of-dependent-children').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "numberOfDependentChildren": [
                        #         {
                        #             "period": null,
                        #             "value": 0
                        #         }
                        #     ]
                        # }

                class debts:
                    class by_debt_id:
                        class wage_confiscation:
                            class state:
                                @staticmethod
                                async def put(client, id, debt_id, data=None) -> dict:
                                    """
                                    PUT /v2/debt-files/{id}/debts/{debtId}/wage-confiscation/state
                                    Path params: id (required), debtId (required)
                                    """
                                    path_params = {
                                        'id': id,
                                        'debtId': debt_id,
                                    }
                                    url = (service.BASE_PATH + '/v2/debt-files/{id}/debts/{debtId}/wage-confiscation/state').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'PUT', url, json=data, params=query_params,
                                    )
                                    # Example request body:
                                    # {
                                    #     "executiveState": {
                                    #         "significationDate": "2020-01-01",
                                    #         "objected": false
                                    #     },
                                    #     "retainingState": null
                                    # }

                        class terminate:
                            @staticmethod
                            async def put(client, id, debt_id, data=None) -> dict:
                                """
                                PUT /v2/debt-files/{id}/debts/{debtId}/terminate
                                Path params: id (required), debtId (required)
                                """
                                path_params = {
                                    'id': id,
                                    'debtId': debt_id,
                                }
                                url = (service.BASE_PATH + '/v2/debt-files/{id}/debts/{debtId}/terminate').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )

                        class start_amount:
                            @staticmethod
                            async def put(client, id, debt_id, data=None) -> dict:
                                """
                                PUT /v2/debt-files/{id}/debts/{debtId}/start-amount
                                Path params: id (required), debtId (required)
                                """
                                path_params = {
                                    'id': id,
                                    'debtId': debt_id,
                                }
                                url = (service.BASE_PATH + '/v2/debt-files/{id}/debts/{debtId}/start-amount').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "startAmount": 2500.0
                                # }

                        class rank:
                            @staticmethod
                            async def put(client, id, debt_id, data=None) -> dict:
                                """
                                PUT /v2/debt-files/{id}/debts/{debtId}/rank
                                Path params: id (required), debtId (required)
                                """
                                path_params = {
                                    'id': id,
                                    'debtId': debt_id,
                                }
                                url = (service.BASE_PATH + '/v2/debt-files/{id}/debts/{debtId}/rank').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "rank": 1
                                # }

                        class private_deed_wage_transfer:
                            class objected:
                                @staticmethod
                                async def put(client, id, debt_id, data=None) -> dict:
                                    """
                                    PUT /v2/debt-files/{id}/debts/{debtId}/private-deed-wage-transfer/objected
                                    Path params: id (required), debtId (required)
                                    """
                                    path_params = {
                                        'id': id,
                                        'debtId': debt_id,
                                    }
                                    url = (service.BASE_PATH + '/v2/debt-files/{id}/debts/{debtId}/private-deed-wage-transfer/objected').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'PUT', url, json=data, params=query_params,
                                    )
                                    # Example request body:
                                    # {
                                    #     "objected": false
                                    # }

                        class manner_of_calculation_scales:
                            class maximum_amount_to_withhold:
                                @staticmethod
                                async def put(client, id, debt_id, data=None) -> dict:
                                    """
                                    PUT /v2/debt-files/{id}/debts/{debtId}/manner-of-calculation-scales/maximum-amount-to-withhold
                                    Path params: id (required), debtId (required)
                                    """
                                    path_params = {
                                        'id': id,
                                        'debtId': debt_id,
                                    }
                                    url = (service.BASE_PATH + '/v2/debt-files/{id}/debts/{debtId}/manner-of-calculation-scales/maximum-amount-to-withhold').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'PUT', url, json=data, params=query_params,
                                    )
                                    # Example request body:
                                    # {
                                    #     "impactedPeriod": {
                                    #         "startDate": "2021-01-01",
                                    #         "endDate": "2025-01-01"
                                    #     },
                                    #     "maximumAmountToWithholdHistory": [
                                    #         {
                                    #             "period": null,
                                    #             "amount": 2500.0
                                    #         }
                                    #     ]
                                    # }

                        class manner_of_calculation_fixed_amount:
                            class amount_to_withhold:
                                @staticmethod
                                async def put(client, id, debt_id, data=None) -> dict:
                                    """
                                    PUT /v2/debt-files/{id}/debts/{debtId}/manner-of-calculation-fixed-amount/amount-to-withhold
                                    Path params: id (required), debtId (required)
                                    """
                                    path_params = {
                                        'id': id,
                                        'debtId': debt_id,
                                    }
                                    url = (service.BASE_PATH + '/v2/debt-files/{id}/debts/{debtId}/manner-of-calculation-fixed-amount/amount-to-withhold').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'PUT', url, json=data, params=query_params,
                                    )
                                    # Example request body:
                                    # {
                                    #     "impactedPeriod": {
                                    #         "startDate": "2021-01-01",
                                    #         "endDate": "2025-01-01"
                                    #     },
                                    #     "amountToWithholdHistory": [
                                    #         {
                                    #             "period": null,
                                    #             "amount": 2500.0
                                    #         }
                                    #     ]
                                    # }

                        class juridical_procedure:
                            class payment_information:
                                @staticmethod
                                async def put(client, id, debt_id, data=None) -> dict:
                                    """
                                    PUT /v2/debt-files/{id}/debts/{debtId}/juridical-procedure/payment-information
                                    Path params: id (required), debtId (required)
                                    """
                                    path_params = {
                                        'id': id,
                                        'debtId': debt_id,
                                    }
                                    url = (service.BASE_PATH + '/v2/debt-files/{id}/debts/{debtId}/juridical-procedure/payment-information').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'PUT', url, json=data, params=query_params,
                                    )
                                    # Example request body:
                                    # {
                                    #     "paymentType": "BANK_TRANSFER",
                                    #     "companyBankAccount": {
                                    #         "iban": "BE56258083902788",
                                    #         "bic": "KREDBEBB"
                                    #     },
                                    #     "personBankAccount": null
                                    # }

                        class cancel:
                            @staticmethod
                            async def put(client, id, debt_id, data=None) -> dict:
                                """
                                PUT /v2/debt-files/{id}/debts/{debtId}/cancel
                                Path params: id (required), debtId (required)
                                """
                                path_params = {
                                    'id': id,
                                    'debtId': debt_id,
                                }
                                url = (service.BASE_PATH + '/v2/debt-files/{id}/debts/{debtId}/cancel').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )

                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v2/debt-files/{id}/debts
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/debt-files/{id}/debts').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "essReference": "DEBT_1",
                        #     "startAmount": 2500.0,
                        #     "startDate": "2020-01-01",
                        #     "mannerOfCalculation": null,
                        #     "juridicalProcedure": null,
                        #     "rank": 1
                        # }

                class collective_debt_settlements:
                    class by_collective_debt_settlement_id:
                        class rank:
                            @staticmethod
                            async def put(client, id, collective_debt_settlement_id, data=None) -> dict:
                                """
                                PUT /v2/debt-files/{id}/collective-debt-settlements/{collectiveDebtSettlementId}/rank
                                Path params: id (required), collectiveDebtSettlementId (required)
                                """
                                path_params = {
                                    'id': id,
                                    'collectiveDebtSettlementId': collective_debt_settlement_id,
                                }
                                url = (service.BASE_PATH + '/v2/debt-files/{id}/collective-debt-settlements/{collectiveDebtSettlementId}/rank').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "rank": 1
                                # }

                        class payment_information:
                            @staticmethod
                            async def put(client, id, collective_debt_settlement_id, data=None) -> dict:
                                """
                                PUT /v2/debt-files/{id}/collective-debt-settlements/{collectiveDebtSettlementId}/payment-information
                                Path params: id (required), collectiveDebtSettlementId (required)
                                """
                                path_params = {
                                    'id': id,
                                    'collectiveDebtSettlementId': collective_debt_settlement_id,
                                }
                                url = (service.BASE_PATH + '/v2/debt-files/{id}/collective-debt-settlements/{collectiveDebtSettlementId}/payment-information').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "paymentType": "BANK_TRANSFER",
                                #     "companyBankAccount": {
                                #         "iban": "BE56258083902788",
                                #         "bic": "KREDBEBB"
                                #     },
                                #     "personBankAccount": null
                                # }

                        class deactivate:
                            @staticmethod
                            async def put(client, id, collective_debt_settlement_id, data=None) -> dict:
                                """
                                PUT /v2/debt-files/{id}/collective-debt-settlements/{collectiveDebtSettlementId}/deactivate
                                Path params: id (required), collectiveDebtSettlementId (required)
                                """
                                path_params = {
                                    'id': id,
                                    'collectiveDebtSettlementId': collective_debt_settlement_id,
                                }
                                url = (service.BASE_PATH + '/v2/debt-files/{id}/collective-debt-settlements/{collectiveDebtSettlementId}/deactivate').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )

                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v2/debt-files/{id}/collective-debt-settlements
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/debt-files/{id}/collective-debt-settlements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "essReference": "COLLECTIVE_DEBT_SETTLEMENT_1",
                        #     "paymentInformation": {
                        #         "paymentType": "BANK_TRANSFER",
                        #         "companyBankAccount": {
                        #             "iban": "BE56258083902788",
                        #             "bic": "KREDBEBB"
                        #         },
                        #         "personBankAccount": null
                        #     },
                        #     "rank": 1
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v2/debt-files
                """
                url = service.BASE_PATH + '/v2/debt-files'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "essReference": "DEBT_FILE_1",
                #     "numberOfDependentChildren": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "value": 0
                #         }
                #     ],
                #     "debt": {
                #         "essReference": "DEBT_1",
                #         "startAmount": 2500.0,
                #         "startDate": "2020-01-01",
                #         "mannerOfCalculation": null,
                #         "juridicalProcedure": null,
                #         "rank": 1
                #     },
                #     "collectiveDebtSettlement": {
                #         "essReference": "COLLECTIVE_DEBT_SETTLEMENT_1",
                #         "paymentInformation": {
                #             "paymentType": "BANK_TRANSFER",
                #             "companyBankAccount": {
                #                 "iban": "BE56258083902788",
                #                 "bic": "KREDBEBB"
                #             },
                #             "personBankAccount": null
                #         },
                #         "rank": 1
                #     },
                #     "personId": "7c36226b-4535-425c-a188-0313314fee70"
                # }

        class contracts:
            class by_id:
                class service_groups:
                    class by_service_group_id:
                        class wage_calculation_service:
                            class end_date:
                                @staticmethod
                                async def put(client, id, service_group_id, data=None) -> dict:
                                    """
                                    PUT /v2/contracts/{id}/service-groups/{serviceGroupId}/wage-calculation-service/end-date
                                    Path params: id (required), serviceGroupId (required)
                                    """
                                    path_params = {
                                        'id': id,
                                        'serviceGroupId': service_group_id,
                                    }
                                    url = (service.BASE_PATH + '/v2/contracts/{id}/service-groups/{serviceGroupId}/wage-calculation-service/end-date').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'PUT', url, json=data, params=query_params,
                                    )
                                    # Example request body:
                                    # {
                                    #     "endDate": "2025-12-31"
                                    # }

                        class order_vouchers_services:
                            @staticmethod
                            async def put(client, id, service_group_id, data=None) -> dict:
                                """
                                PUT /v2/contracts/{id}/service-groups/{serviceGroupId}/order-vouchers-services
                                Path params: id (required), serviceGroupId (required)
                                """
                                path_params = {
                                    'id': id,
                                    'serviceGroupId': service_group_id,
                                }
                                url = (service.BASE_PATH + '/v2/contracts/{id}/service-groups/{serviceGroupId}/order-vouchers-services').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "orderMealVouchersService": {
                                #         "period": {
                                #             "startDate": "2021-01-01",
                                #             "endDate": "2025-01-01"
                                #         },
                                #         "provider": "SODEXO",
                                #         "orderAutomatically": true
                                #     },
                                #     "orderEcoVouchersService": null,
                                #     "orderGiftVouchersService": null,
                                #     "orderConsumptionVouchersService": {
                                #         "provider": "string",
                                #         "period": {
                                #             "startDate": "string",
                                #             "endDate": "string"
                                #         },
                                #         "orderAutomatically": true
                                #     },
                                #     "orderSportAndCultureVouchersService": null
                                # }

                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v2/contracts/{id}/service-groups
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/contracts/{id}/service-groups').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "essReference": "SERVICE_GROUP_1",
                        #     "wageCalculationServicePeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "orderMealVouchersService": {
                        #         "period": null,
                        #         "provider": "SODEXO",
                        #         "orderAutomatically": true
                        #     },
                        #     "orderEcoVouchersService": null,
                        #     "orderGiftVouchersService": null,
                        #     "orderConsumptionVouchersService": null,
                        #     "orderSportAndCultureVouchersService": null
                        # }

                class end_information:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/contracts/{id}/end-information
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/contracts/{id}/end-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "contractEndInformation": {
                        #         "endDate": "2021-01-01",
                        #         "bankruptcy": true
                        #     }
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v2/contracts
                """
                url = service.BASE_PATH + '/v2/contracts'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "essReference": "CONTRACT_1",
                #     "startDate": "string",
                #     "contractEndInformation": {
                #         "endDate": "2021-01-01",
                #         "bankruptcy": true
                #     },
                #     "serviceGroups": [
                #         {
                #             "essReference": "SERVICE_GROUP_1",
                #             "wageCalculationServicePeriod": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "orderMealVouchersService": {
                #                 "period": null,
                #                 "provider": "SODEXO",
                #                 "orderAutomatically": true
                #             },
                #             "orderEcoVouchersService": null,
                #             "orderGiftVouchersService": null,
                #             "orderConsumptionVouchersService": null,
                #             "orderSportAndCultureVouchersService": null
                #         }
                #     ],
                #     "companyId": "7c36226b-4535-425c-a188-0313314fee70"
                # }

        class company_onboardings:
            class by_id:
                class person_onboardings:
                    class by_person_onboarding_id:
                        class finish:
                            @staticmethod
                            async def put(client, id, person_onboarding_id, data=None) -> dict:
                                """
                                PUT /v2/company-onboardings/{id}/person-onboardings/{personOnboardingId}/finish
                                Path params: id (required), personOnboardingId (required)
                                """
                                path_params = {
                                    'id': id,
                                    'personOnboardingId': person_onboarding_id,
                                }
                                url = (service.BASE_PATH + '/v2/company-onboardings/{id}/person-onboardings/{personOnboardingId}/finish').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )

                        class fail:
                            @staticmethod
                            async def put(client, id, person_onboarding_id, data=None) -> dict:
                                """
                                PUT /v2/company-onboardings/{id}/person-onboardings/{personOnboardingId}/fail
                                Path params: id (required), personOnboardingId (required)
                                """
                                path_params = {
                                    'id': id,
                                    'personOnboardingId': person_onboarding_id,
                                }
                                url = (service.BASE_PATH + '/v2/company-onboardings/{id}/person-onboardings/{personOnboardingId}/fail').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "personOnboardingError": "A person onboarding error message",
                                #     "agreementOnboardingErrors": {}
                                # }

                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v2/company-onboardings/{id}/person-onboardings
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/company-onboardings/{id}/person-onboardings').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "personEssReference": "PERSON_1"
                        # }

                class finish:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/company-onboardings/{id}/finish
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/company-onboardings/{id}/finish').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class fail:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/company-onboardings/{id}/fail
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/company-onboardings/{id}/fail').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "companyOnboardingError": "A company onboarding error message"
                        # }

                class approve:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/company-onboardings/{id}/approve
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/company-onboardings/{id}/approve').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class abort:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/company-onboardings/{id}/abort
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/company-onboardings/{id}/abort').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

        class company_cars:
            class by_id:
                @staticmethod
                async def put(client, id, data=None) -> dict:
                    """
                    PUT /v2/company-cars/{id}
                    Path params: id (required)
                    """
                    path_params = {
                        'id': id,
                    }
                    url = (service.BASE_PATH + '/v2/company-cars/{id}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "licensePlate": "1-ABC-123",
                    #     "carbonDioxide": 125,
                    #     "catalogValue": 25000.0,
                    #     "fuelType": "DIESEL",
                    #     "firstRegistrationDate": "2021-01-01",
                    #     "purchaseDate": "2021-01-01",
                    #     "period": {
                    #         "startDate": "2021-01-01",
                    #         "endDate": "2025-01-01"
                    #     },
                    #     "poolCar": false,
                    #     "lightCommercialVehicle": false,
                    #     "fakeHybrid": true,
                    #     "notHybridCo2": 530
                    # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v2/company-cars
                """
                url = service.BASE_PATH + '/v2/company-cars'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "licensePlate": "1-ABC-123",
                #     "carbonDioxide": 125,
                #     "catalogValue": 25000.0,
                #     "fuelType": "DIESEL",
                #     "firstRegistrationDate": "2021-01-01",
                #     "purchaseDate": "2021-01-01",
                #     "period": {
                #         "startDate": "2021-01-01",
                #         "endDate": "2025-01-01"
                #     },
                #     "poolCar": false,
                #     "lightCommercialVehicle": false,
                #     "fakeHybrid": true,
                #     "notHybridCo2": 530,
                #     "companyCarEssReference": "COMPANY_CAR_1",
                #     "companyId": "7c36226b-4535-425c-a188-0313314fee70"
                # }

        class companies:
            class by_id:
                class social_security_employer:
                    class nsso_number:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/companies/{id}/social-security-employer/nsso-number
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/companies/{id}/social-security-employer/nsso-number').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "value": "099755284",
                            #     "inactivePeriods": [
                            #         {
                            #             "startDate": "2021-01-01",
                            #             "endDate": "2025-01-01"
                            #         }
                            #     ]
                            # }

                    class information:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/companies/{id}/social-security-employer/information
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/companies/{id}/social-security-employer/information').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "socialSecurityEmployerClasses": [
                            #         {
                            #             "code": "010",
                            #             "fsoCodes": [
                            #                 {
                            #                     "period": {
                            #                         "startDate": "2021-01-01",
                            #                         "endDate": "2025-01-01"
                            #                     },
                            #                     "fsoCode": "C",
                            #                     "whiteCollarFundSteeringCode": "string",
                            #                     "blueCollarFundSteeringCode": "string"
                            #                 }
                            #             ],
                            #             "fundInformation": [
                            #                 null
                            #             ]
                            #         }
                            #     ],
                            #     "importancyCodes": [
                            #         {
                            #             "period": null,
                            #             "importancyCode": 1
                            #         }
                            #     ]
                            # }

                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v2/companies/{id}/social-security-employer
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/companies/{id}/social-security-employer').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "nssoReference": "COMPANY_1",
                        #     "nssoNumber": {
                        #         "value": "099755284",
                        #         "inactivePeriods": [
                        #             {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             }
                        #         ]
                        #     },
                        #     "socialSecurityEmployerInformation": {
                        #         "socialSecurityEmployerClasses": [
                        #             {
                        #                 "code": "010",
                        #                 "fsoCodes": [
                        #                     {
                        #                         "period": null,
                        #                         "fsoCode": "C",
                        #                         "whiteCollarFundSteeringCode": "string",
                        #                         "blueCollarFundSteeringCode": "string"
                        #                     }
                        #                 ],
                        #                 "fundInformation": [
                        #                     null
                        #                 ]
                        #             }
                        #         ],
                        #         "importancyCodes": [
                        #             {
                        #                 "period": null,
                        #                 "importancyCode": 1
                        #             }
                        #         ]
                        #     }
                        # }

                class official_language:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/companies/{id}/official-language
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/companies/{id}/official-language').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "officialLanguage": "DUTCH"
                        # }

                class name:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/companies/{id}/name
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/companies/{id}/name').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "name": "FEGEKA"
                        # }

                class fiscal_information:
                    class fiscal_periodicity:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/companies/{id}/fiscal-information/fiscal-periodicity
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/companies/{id}/fiscal-information/fiscal-periodicity').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "fiscalPeriodicity": [
                            #         {
                            #             "startYear": 2020,
                            #             "endYear": null,
                            #             "fiscalDeclarationPeriodicity": "MONTH"
                            #         }
                            #     ]
                            # }

                    class fiscal_exemption_rights:
                        class fiscal_exemption_rights_start_up_enterprise:
                            @staticmethod
                            async def put(client, id, data=None) -> dict:
                                """
                                PUT /v2/companies/{id}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-start-up-enterprise
                                Path params: id (required)
                                """
                                path_params = {
                                    'id': id,
                                }
                                url = (service.BASE_PATH + '/v2/companies/{id}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-start-up-enterprise').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "impactedPeriod": {
                                #         "startDate": "string",
                                #         "endDate": "string"
                                #     },
                                #     "fiscalExemptionRightsStartUpEnterprise": [
                                #         {
                                #             "period": {
                                #                 "startDate": "2021-01-01",
                                #                 "endDate": "2025-01-01"
                                #             },
                                #             "cbeRegistrationDate": "2021-01-01",
                                #             "size": "MICRO"
                                #         }
                                #     ]
                                # }

                        class fiscal_exemption_rights_scientific_research:
                            @staticmethod
                            async def put(client, id, data=None) -> dict:
                                """
                                PUT /v2/companies/{id}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-scientific-research
                                Path params: id (required)
                                """
                                path_params = {
                                    'id': id,
                                }
                                url = (service.BASE_PATH + '/v2/companies/{id}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-scientific-research').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "impactedPeriod": {
                                #         "startDate": "2021-01-01",
                                #         "endDate": "2025-01-01"
                                #     },
                                #     "fiscalExemptionRightsScientificResearch": [
                                #         {
                                #             "period": null,
                                #             "smallOrMediumSizedEnterprise": true
                                #         }
                                #     ]
                                # }

                        class fiscal_exemption_rights_kmo_ipa:
                            @staticmethod
                            async def put(client, id, data=None) -> dict:
                                """
                                PUT /v2/companies/{id}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-kmo-ipa
                                Path params: id (required)
                                """
                                path_params = {
                                    'id': id,
                                }
                                url = (service.BASE_PATH + '/v2/companies/{id}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-kmo-ipa').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "impactedPeriod": {
                                #         "startDate": "2021-01-01",
                                #         "endDate": "2025-01-01"
                                #     },
                                #     "fiscalExemptionRightsKmoIpa": [
                                #         {
                                #             "period": null
                                #         }
                                #     ]
                                # }

                    class closure_date_fiscal_year:
                        @staticmethod
                        async def put(client, id, data=None) -> dict:
                            """
                            PUT /v2/companies/{id}/fiscal-information/closure-date-fiscal-year
                            Path params: id (required)
                            """
                            path_params = {
                                'id': id,
                            }
                            url = (service.BASE_PATH + '/v2/companies/{id}/fiscal-information/closure-date-fiscal-year').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "fiscalYear": 0,
                            #     "closureDate": "string"
                            # }

                class company_number:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/companies/{id}/company-number
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/companies/{id}/company-number').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "companyNumber": "0448621832"
                        # }

                class address:
                    @staticmethod
                    async def put(client, id, data=None) -> dict:
                        """
                        PUT /v2/companies/{id}/address
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/companies/{id}/address').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "street": "Dorpsstraat",
                        #     "houseNumber": "487C",
                        #     "box": "2A",
                        #     "city": "Leuven",
                        #     "postalCode": 3000,
                        #     "countryCode": "BE"
                        # }

                class transferred_employer_target_group_deductions:
                    @staticmethod
                    async def post(client, id, data=None) -> dict:
                        """
                        POST /v2/companies/{id}/transferred-employer-target-group-deductions
                        Path params: id (required)
                        """
                        path_params = {
                            'id': id,
                        }
                        url = (service.BASE_PATH + '/v2/companies/{id}/transferred-employer-target-group-deductions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "rights": {
                        #         "firstEmployeeTargetGroupDeductionRight": {
                        #             "actionRight": "APPLY",
                        #             "startDate": "2020-01-01",
                        #             "startQuarter": 20201,
                        #             "endQuarter": 20204,
                        #             "numberOfQuartersAppliedAtStart": 4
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
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "numberOfEmployees": 1
                        #         }
                        #     ]
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v2/companies
                """
                url = service.BASE_PATH + '/v2/companies'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "essReference": "COMPANY_1",
                #     "paymentReference": "ACERTANET COMPANY_1",
                #     "name": "FEGEKA",
                #     "companyNumber": "0448621832",
                #     "officialLanguage": "DUTCH",
                #     "address": {
                #         "street": "Dorpsstraat",
                #         "houseNumber": "487C",
                #         "box": "2A",
                #         "city": "Leuven",
                #         "postalCode": 3000,
                #         "countryCode": "BE"
                #     },
                #     "fiscalInformation": {
                #         "fiscalReference": "COMPANY_1",
                #         "fiscalPeriodicity": [
                #             {
                #                 "startYear": 2020,
                #                 "endYear": null,
                #                 "fiscalDeclarationPeriodicity": "MONTH"
                #             }
                #         ],
                #         "fiscalExemptionRights": {
                #             "fiscalExemptionRightsKmoIpa": [
                #                 {
                #                     "period": {
                #                         "startDate": "2021-01-01",
                #                         "endDate": "2025-01-01"
                #                     }
                #                 }
                #             ],
                #             "fiscalExemptionRightsStartUpEnterprise": [
                #                 {
                #                     "period": null,
                #                     "cbeRegistrationDate": "2021-01-01",
                #                     "size": "MICRO"
                #                 }
                #             ],
                #             "fiscalExemptionRightsScientificResearch": [
                #                 {
                #                     "period": null,
                #                     "smallOrMediumSizedEnterprise": true
                #                 }
                #             ]
                #         },
                #         "closureDateByFiscalYear": {}
                #     },
                #     "everesstStartDate": "2022-01-01"
                # }

    class v1:
        class structural_employee_agreements:
            class by_ess_reference:
                class working_times:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/working-times
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/working-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "workingTimes": [
                        #         {
                        #             "period": null,
                        #             "referenceDate": "2020-01-06",
                        #             "fullTimeWeeklyWorkingHours": 40.0,
                        #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                        #             "days": [
                        #                 {
                        #                     "dayNumber": 1,
                        #                     "employmentHours": 8.0,
                        #                     "careerBreaks": [
                        #                         {
                        #                             "type": "PART_TIME_PARENTAL_LEAVE",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "workSuspensions": [
                        #                         {
                        #                             "type": "WORK_SUSPENSION_MATERNITY",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                        #                 }
                        #             ]
                        #         }
                        #     ]
                        # }

                class transferred_wages_and_performances:
                    class synchronize:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/structural-employee-agreements/{essReference}/transferred-wages-and-performances/synchronize
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/transferred-wages-and-performances/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "calculatedWageElementsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "calculatedWageElements": [
                            #                 {
                            #                     "code": "0100",
                            #                     "amount": 2100,
                            #                     "units": 20,
                            #                     "amountBasedOnEmploymentFraction": 9700
                            #                 }
                            #             ]
                            #         }
                            #     ],
                            #     "basicWagePartsByPeriod": [
                            #         {
                            #             "period": null,
                            #             "basicWagePart": {
                            #                 "fullTimeBasicWage": 160.0,
                            #                 "wageType": "MONTHLY_WAGE"
                            #             }
                            #         }
                            #     ],
                            #     "calculatedPerformancesByDay": {},
                            #     "baremicTaxableWagesByPeriods": [
                            #         {
                            #             "period": null,
                            #             "baremicTaxableWages": {
                            #                 "baremicTaxedWage": 190.0,
                            #                 "annualBaremicTaxedWage": 180.0,
                            #                 "otherTransport": 170.0,
                            #                 "publicTransport": 160.0,
                            #                 "companyCar": 150.0
                            #             }
                            #         }
                            #     ],
                            #     "workBonusesByPeriod": [
                            #         {
                            #             "period": null,
                            #             "workBonus": 0.0
                            #         }
                            #     ]
                            # }

                    @staticmethod
                    async def post(client, ess_reference, data=None) -> dict:
                        """
                        POST /v1/structural-employee-agreements/{essReference}/transferred-wages-and-performances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/transferred-wages-and-performances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "calculatedWageElementsByPeriod": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "calculatedWageElements": [
                        #                 {
                        #                     "code": "0100",
                        #                     "amount": 2100,
                        #                     "units": 20,
                        #                     "amountBasedOnEmploymentFraction": 9700
                        #                 }
                        #             ]
                        #         }
                        #     ],
                        #     "basicWagePartsByPeriod": [
                        #         {
                        #             "period": null,
                        #             "basicWagePart": {
                        #                 "fullTimeBasicWage": 160.0,
                        #                 "wageType": "MONTHLY_WAGE"
                        #             }
                        #         }
                        #     ],
                        #     "calculatedPerformancesByDay": {},
                        #     "baremicTaxableWagesByPeriods": [
                        #         {
                        #             "period": null,
                        #             "baremicTaxableWages": {
                        #                 "baremicTaxedWage": 190.0,
                        #                 "annualBaremicTaxedWage": 180.0,
                        #                 "otherTransport": 170.0,
                        #                 "publicTransport": 160.0,
                        #                 "companyCar": 150.0
                        #             }
                        #         }
                        #     ],
                        #     "workBonusesByPeriod": [
                        #         {
                        #             "period": null,
                        #             "workBonus": 0.0
                        #         }
                        #     ]
                        # }

                class target_group_deductions:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/target-group-deductions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/target-group-deductions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "noRecentSustainableWorkExperienceFlanders": {
                        #         "startDate": "2020-01-01"
                        #     },
                        #     "elderlyUnemployedWallonia": {
                        #         "startDate": "2020-01-01"
                        #     }
                        # }

                class structural_employment_period:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/structural-employment-period
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/structural-employment-period').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "structuralEmploymentPeriod": null
                        # }

                class skip_guaranteed_wage_conditions:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/skip-guaranteed-wage-conditions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/skip-guaranteed-wage-conditions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "skipGuaranteedWageConditions": false
                        # }

                class seniority_date:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/seniority-date
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/seniority-date').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "seniorityDate": "2021-12-31"
                        # }

                class reimbursements:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/reimbursements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "reimbursements": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "PENALTIES_REIMBURSEMENT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class payment_information:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/payment-information
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/payment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paymentType": "BANK_TRANSFER",
                        #     "companyBankAccount": {
                        #         "iban": "BE56258083902788",
                        #         "bic": "KREDBEBB"
                        #     },
                        #     "personBankAccount": null
                        # }

                class pay_frequency:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/pay-frequency
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/pay-frequency').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # "MONTH"

                class paid_expenses:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/paid-expenses
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "paidExpenses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class non_recurrent_result_related_bonuses:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/non-recurrent-result-related-bonuses
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/non-recurrent-result-related-bonuses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "nonRecurrentResultRelatedBonuses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "NON_RECURRENT_RESULT_RELATED_BONUS_SAME_PAYOUT_YEAR",
                        #                 "referenceYear": 2025
                        #             }
                        #         ]
                        #     }
                        # ]

                class mobility_budgets:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/mobility-budgets
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/mobility-budgets').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "year": 2026,
                        #         "amount": 1500.0
                        #     }
                        # ]

                class imposed_wage_advances:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/imposed-wage-advances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedWageAdvances": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/imposed-gross-wage-elements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedGrossWageElements": [
                        #         {
                        #             "code": "0100",
                        #             "period": null,
                        #             "baseAmount": 3500,
                        #             "imposedResult": null,
                        #             "unitAmount": null,
                        #             "units": null
                        #         }
                        #     ]
                        # }

                class force_majeure_legal_vacation_transfer:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/force-majeure-legal-vacation-transfer
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/force-majeure-legal-vacation-transfer').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "calendarYear": 2024,
                        #     "numberOfHours": 8
                        # }

                class flexible_reward_plan:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/flexible-reward-plan
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/flexible-reward-plan').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "endOfYearWageBonusesTradeOff": [
                        #         {
                        #             "period": null,
                        #             "amount": 100.0
                        #         }
                        #     ],
                        #     "sectoralWageBonusesTradeOff": [
                        #         null
                        #     ]
                        # }

                class fiscal_exemptions_scientific_research:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/fiscal-exemptions-scientific-research
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/fiscal-exemptions-scientific-research').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fiscalExemptionsScientificResearch": [
                        #         {
                        #             "period": null,
                        #             "exemptionDecimalFraction": 0.5001,
                        #             "type": "YOUNG_INNOVATIVE_COMPANIES"
                        #         }
                        #     ]
                        # }

                class financial_products:
                    class stock_options:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/structural-employee-agreements/{essReference}/financial-products/stock-options
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/financial-products/stock-options').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "stockOptionsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "stockOptions": [
                            #                 {
                            #                     "value": 55.0,
                            #                     "taxWithholdingAtSource": 55.0,
                            #                     "valuatedPercentage": 99.01,
                            #                     "definition": "STOCK_OPTION_OUTSIDE_STOCK_OPTION_LAW"
                            #                 }
                            #             ]
                            #         }
                            #     ]
                            # }

                class financial_allocation_rules:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/financial-allocation-rules
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "financialAllocationRules": [
                        #         {
                        #             "allocations": {},
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class finalization_group:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/finalization-group
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/finalization-group').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # 9999

                class fictitious_seniority_dates:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/fictitious-seniority-dates
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/fictitious-seniority-dates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fictitiousSeniorityDates": [
                        #         {
                        #             "period": null,
                        #             "date": "2020-03-03"
                        #         }
                        #     ]
                        # }

                class establishment_units:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/establishment-units
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/establishment-units').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "establishmentUnits": [
                        #         {
                        #             "period": null,
                        #             "establishmentUnitNumber": 2123456789,
                        #             "region": "FLANDERS"
                        #         }
                        #     ]
                        # }

                class employment_information:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/employment-information
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/employment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "natureOfWork": "WHITE_COLLAR",
                        #     "nssoWorkerCode": 495,
                        #     "nssoEmployerClassCode": "010",
                        #     "jointCommittee": 200,
                        #     "retired": false,
                        #     "nssoRiskClasses": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "code": 401
                        #         }
                        #     ],
                        #     "reasonRefusedOccasionalEmploymentPeriodByDimona": "LATE_DIMONA_DECLARATION",
                        #     "salesRepresentative": true,
                        #     "apprentice": false
                        # }

                class company_cars:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/company-cars
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/company-cars').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "assignCompanyCars": {}
                        # }

                class commutes:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/commutes
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "commutes": [
                        #         {
                        #             "distance": 55.0,
                        #             "payoutRate": 100.0,
                        #             "frequency": "WORKING_DAYS",
                        #             "period": null,
                        #             "rateType": "MONTH",
                        #             "calculationMethod": "MONTHLY_AMOUNT",
                        #             "transportType": "PRIVATE"
                        #         }
                        #     ]
                        # }

                    class synchronize:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/structural-employee-agreements/{essReference}/commutes/synchronize
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/commutes/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "impactedPeriod": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "commutes": [
                            #         {
                            #             "distance": 55.0,
                            #             "payoutRate": 100.0,
                            #             "frequency": "WORKING_DAYS",
                            #             "period": null,
                            #             "rateType": "MONTH",
                            #             "calculationMethod": "MONTHLY_AMOUNT",
                            #             "transportType": "PRIVATE"
                            #         }
                            #     ]
                            # }

                class cancel:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/cancel
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/cancel').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class calendar:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/calendar
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {}

                class bicycle_allowances:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/bicycle-allowances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "bicycleAllowances": [
                        #         {
                        #             "distance": 55.0,
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class basic_wages:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/basic-wages
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/basic-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "basicWages": [
                        #         {
                        #             "period": null,
                        #             "fullTimeBasicWage": 15.0,
                        #             "wageAboveWageScale": 20.0,
                        #             "wageAboveWageScalePhasingOut": 30.0,
                        #             "wageType": "MONTHLY_WAGE",
                        #             "wageCategoryName": "A"
                        #         }
                        #     ]
                        # }

                class activation_allowance:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/activation-allowance
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/activation-allowance').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "allowance": {
                        #         "startDate": "2025-01-01",
                        #         "type": "ACTIVA_BRUSSELS",
                        #         "delayedStartDate": "2025-05-01"
                        #     }
                        # }

                class accounting_divisions:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/structural-employee-agreements/{essReference}/accounting-divisions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "accountingDivisions": [
                        #         {
                        #             "accountingOrganization": "ACC_DIV_1",
                        #             "accountingProfile": "02",
                        #             "costCenters": [
                        #                 {
                        #                     "value": "COST_CENTER_1",
                        #                     "decimalFraction": 1.0
                        #                 }
                        #             ],
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class transferred_social_risk_worker_records:
                    @staticmethod
                    async def post(client, ess_reference, data=None) -> dict:
                        """
                        POST /v1/structural-employee-agreements/{essReference}/transferred-social-risk-worker-records
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/transferred-social-risk-worker-records').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "transferSocialRiskWorkerRecords": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "nssoEmployerClassCode": 495,
                        #             "nssoWorkerCode": "010",
                        #             "transferSocialRiskOccupationRecord": {
                        #                 "period": null,
                        #                 "jointCommittee": "888.77.66",
                        #                 "workingDaysSystem": 5.0,
                        #                 "employmentFraction": {
                        #                     "numerator": 35.0,
                        #                     "denominator": 40.0
                        #                 },
                        #                 "contractType": "FULL_TIME",
                        #                 "reorganisationMeasure": 1,
                        #                 "employmentPromotion": 2,
                        #                 "workerStatus": "T",
                        #                 "retired": true,
                        #                 "apprenticeship": true,
                        #                 "remunerationMethod": "TASK",
                        #                 "positionCode": 3,
                        #                 "flyingStaffClass": "PILOT",
                        #                 "teacherPaymentMethod": "TENTH",
                        #                 "establishmentUnitNumber": 2123456789,
                        #                 "contractEmploymentFraction": null
                        #             }
                        #         }
                        #     ]
                        # }

                class transferred_social_risk_declarations:
                    @staticmethod
                    async def post(client, ess_reference, data=None) -> dict:
                        """
                        POST /v1/structural-employee-agreements/{essReference}/transferred-social-risk-declarations
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/structural-employee-agreements/{essReference}/transferred-social-risk-declarations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "lastWech002RiskStartDate": "2021-01-01",
                        #     "lastWech009RiskStartDate": "2021-01-01"
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/structural-employee-agreements
                """
                url = service.BASE_PATH + '/v1/structural-employee-agreements'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "personId": "7c36226b-4535-425c-a188-0313314fee70",
                #     "serviceGroupId": "066106dc-4bc3-41cf-b1c9-723bfffc0e80",
                #     "structuralEmployeeAgreementEssReference": "STRUCTURAL_EMPLOYEE_AGREEMENT_1",
                #     "essAgreement": "AGREEMENT_1",
                #     "structuralEmploymentPeriod": null,
                #     "payFrequency": "MONTH",
                #     "establishmentUnits": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "establishmentUnitNumber": 2123456789,
                #             "region": "FLANDERS"
                #         }
                #     ],
                #     "paymentInformation": {
                #         "paymentType": "BANK_TRANSFER",
                #         "companyBankAccount": {
                #             "iban": "BE56258083902788",
                #             "bic": "KREDBEBB"
                #         },
                #         "personBankAccount": null
                #     },
                #     "finalizationGroup": 9999,
                #     "seniorityDate": "2020-01-01",
                #     "skipGuaranteedWageConditions": true,
                #     "workingTimes": [
                #         {
                #             "period": null,
                #             "referenceDate": "2020-01-06",
                #             "fullTimeWeeklyWorkingHours": 40.0,
                #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                #             "days": [
                #                 {
                #                     "dayNumber": 1,
                #                     "employmentHours": 8.0,
                #                     "careerBreaks": [
                #                         {
                #                             "type": "PART_TIME_PARENTAL_LEAVE",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "workSuspensions": [
                #                         {
                #                             "type": "WORK_SUSPENSION_MATERNITY",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                #                 }
                #             ]
                #         }
                #     ],
                #     "employmentInformation": {
                #         "natureOfWork": "WHITE_COLLAR",
                #         "nssoWorkerCode": 495,
                #         "nssoEmployerClassCode": "010",
                #         "jointCommittee": 200,
                #         "retired": false,
                #         "nssoRiskClasses": [
                #             {
                #                 "period": null,
                #                 "code": 401
                #             }
                #         ],
                #         "reasonRefusedOccasionalEmploymentPeriodByDimona": "LATE_DIMONA_DECLARATION",
                #         "salesRepresentative": true,
                #         "apprentice": false
                #     },
                #     "forceMajeureLegalVacationTransferByCalendarYear": {}
                # }

            class identifiers:
                @staticmethod
                async def get(client, page_number=None, page_size=None, data=None) -> dict:
                    """
                    GET /v1/structural-employee-agreements/identifiers
                    Query params: page_number (optional), page_size (optional)
                    """
                    url = service.BASE_PATH + '/v1/structural-employee-agreements/identifiers'
                    query_params = {
                        'page_number': page_number,
                        'page_size': page_size,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class persons:
            class by_ess_reference:
                class vacation_certificates:
                    class by_vacation_certificate_ess_reference:
                        @staticmethod
                        async def put(client, ess_reference, vacation_certificate_ess_reference, data=None) -> dict:
                            """
                            PUT /v1/persons/{essReference}/vacation-certificates/{vacationCertificateEssReference}
                            Path params: essReference (required), vacationCertificateEssReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                                'vacationCertificateEssReference': vacation_certificate_ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/persons/{essReference}/vacation-certificates/{vacationCertificateEssReference}').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "period": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "employments": [
                            #         {
                            #             "period": null,
                            #             "employmentFraction": {
                            #                 "numerator": 35.0,
                            #                 "denominator": 40.0
                            #             },
                            #             "nonAssimilatedHours": 10,
                            #             "youthAndSeniorVacationHours": 3
                            #         }
                            #     ],
                            #     "takenVacations": [
                            #         {
                            #             "period": null,
                            #             "employmentFraction": null,
                            #             "takenVacationHours": 10
                            #         }
                            #     ],
                            #     "blueCollarInformation": {
                            #         "totalGrossVacationPay": 180.0,
                            #         "grossYearWage108Percent": 190.0
                            #     },
                            #     "whiteCollarInformation": {
                            #         "singleVacationPay": 10.0,
                            #         "doubleVacationPay": 11.0,
                            #         "supplementaryDoubleVacationPay": 12.0,
                            #         "interim": true
                            #     },
                            #     "calculationDate": "2020-01-01"
                            # }

                class transferred_legal_vacation_force_majeures_from_certificates:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/transferred-legal-vacation-force-majeures-from-certificates
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/transferred-legal-vacation-force-majeures-from-certificates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedYears": [
                        #         0
                        #     ],
                        #     "transferredLegalVacationForceMajeuresFromCertificates": [
                        #         {
                        #             "yearOfOrigin": 2024,
                        #             "employmentFraction": {
                        #                 "numerator": 35.0,
                        #                 "denominator": 40.0
                        #             },
                        #             "numberOfDaysPerWeek": 5,
                        #             "currentBalance": 24.0,
                        #             "originalBalance": 32.0,
                        #             "expiryDate": "2026-12-31"
                        #         }
                        #     ]
                        # }

                class ssin:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/ssin
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/ssin').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "ssin": 93051822361
                        # }

                class settlements_behaviour:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/settlements-behaviour
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/settlements-behaviour').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "netAmountToRecoverEnabled": true,
                        #     "netDirectCompensationEnabled": true
                        # }

                class refused_full_time_employments:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/refused-full-time-employments
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/refused-full-time-employments').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "refusedFullTimeEmployments": [
                        #         {
                        #             "year": 2020,
                        #             "month": "JANUARY"
                        #         }
                        #     ]
                        # }

                class progressive_work_resumption_permissions:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/progressive-work-resumption-permissions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/progressive-work-resumption-permissions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "progressiveWorkResumptionPermissions": [
                        #         {
                        #             "initialMedicalAbsenceDate": "2023-01-01",
                        #             "period": null,
                        #             "initialMedicalAbsenceOrigin": "PRIVATE",
                        #             "initialMedicalAbsenceReason": "ILLNESS"
                        #         }
                        #     ]
                        # }

                class name:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/name
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/name').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "firstName": "Anne",
                        #     "lastName": "Van A"
                        # }

                class languages:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/languages
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/languages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "officialLanguage": "DUTCH",
                        #     "usedLanguage": "DUTCH"
                        # }

                class involuntary_part_times:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/involuntary-part-times
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/involuntary-part-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "involuntaryPartTimes": [
                        #         {
                        #             "code": "WITH_GUARANTEED_INCOME_BENEFIT",
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class fiscal_volunteerisms:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/fiscal-volunteerisms
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/fiscal-volunteerisms').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fiscalVolunteerisms": [
                        #         {
                        #             "amount": 1000,
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class fiscal_situations:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/fiscal-situations
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/fiscal-situations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "fiscalSituations": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "currentCivilState": "MARRIED",
                        #             "disabled": false,
                        #             "partner": {
                        #                 "incomeCode": "PROFESSIONAL_INCOME",
                        #                 "disabled": false,
                        #                 "birthDate": "1987-06-22"
                        #             },
                        #             "dependents": {
                        #                 "dependentChildren": 3,
                        #                 "disabledDependentChildren": 0,
                        #                 "elderlyDependents": 2,
                        #                 "elderlyDisabledDependents": 0,
                        #                 "elderlyDependentsInNeedOfCare": 0,
                        #                 "otherDependents": 1,
                        #                 "otherDisabledDependents": 0
                        #             },
                        #             "youngEmployee": false
                        #         }
                        #     ]
                        # }

                class calendars:
                    class simulate:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/persons/{essReference}/calendars/simulate
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/persons/{essReference}/calendars/simulate').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "calendarDaysByAgreement": {}
                            # }

                class birth_date:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/birth-date
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/birth-date').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "birthDate": "1993-05-18"
                        # }

                class belgian_regions:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/belgian-regions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/belgian-regions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "belgianRegions": [
                        #         {
                        #             "region": "FLEMISH_REGION",
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class address:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/persons/{essReference}/address
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/address').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "street": "Dorpsstraat",
                        #     "houseNumber": "487C",
                        #     "box": "2A",
                        #     "city": "Leuven",
                        #     "postalCode": 3000,
                        #     "countryCode": "BE"
                        # }

                class transferred_person_social_risk_declarations:
                    @staticmethod
                    async def post(client, ess_reference, data=None) -> dict:
                        """
                        POST /v1/persons/{essReference}/transferred-person-social-risk-declarations
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/persons/{essReference}/transferred-person-social-risk-declarations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "incompleteWorkResumptionDeclaration": true
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/persons
                """
                url = service.BASE_PATH + '/v1/persons'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "personName": {
                #         "firstName": "Anne",
                #         "lastName": "Van A"
                #     },
                #     "birthDate": "1993-05-18",
                #     "essReference": "PERSON_1",
                #     "ssin": 93051822361,
                #     "languages": {
                #         "officialLanguage": "DUTCH",
                #         "usedLanguage": "DUTCH"
                #     },
                #     "fiscalSituations": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "currentCivilState": "MARRIED",
                #             "disabled": false,
                #             "partner": {
                #                 "incomeCode": "PROFESSIONAL_INCOME",
                #                 "disabled": false,
                #                 "birthDate": "1987-06-22"
                #             },
                #             "dependents": {
                #                 "dependentChildren": 3,
                #                 "disabledDependentChildren": 0,
                #                 "elderlyDependents": 2,
                #                 "elderlyDisabledDependents": 0,
                #                 "elderlyDependentsInNeedOfCare": 0,
                #                 "otherDependents": 1,
                #                 "otherDisabledDependents": 0
                #             },
                #             "youngEmployee": false
                #         }
                #     ],
                #     "address": {
                #         "street": "Dorpsstraat",
                #         "houseNumber": "487C",
                #         "box": "2A",
                #         "city": "Leuven",
                #         "postalCode": 3000,
                #         "countryCode": "BE"
                #     },
                #     "settlementsBehaviour": {
                #         "netAmountToRecoverEnabled": true,
                #         "netDirectCompensationEnabled": true
                #     },
                #     "companyEssReference": "COMPANY_1"
                # }

            class vacation_certificates:
                class identifiers:
                    @staticmethod
                    async def get(client, page_number=None, page_size=None, data=None) -> dict:
                        """
                        GET /v1/persons/vacation-certificates/identifiers
                        Query params: page_number (optional), page_size (optional)
                        """
                        url = service.BASE_PATH + '/v1/persons/vacation-certificates/identifiers'
                        query_params = {
                            'page_number': page_number,
                            'page_size': page_size,
                        }
                        # Remove optional query params with None
                        query_params = {k: v for k, v in query_params.items() if v is not None} or None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class identifiers:
                @staticmethod
                async def get(client, page_number=None, page_size=None, data=None) -> dict:
                    """
                    GET /v1/persons/identifiers
                    Query params: page_number (optional), page_size (optional)
                    """
                    url = service.BASE_PATH + '/v1/persons/identifiers'
                    query_params = {
                        'page_number': page_number,
                        'page_size': page_size,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class occasional_employee_agreements:
            class by_ess_reference:
                class working_times:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/working-times
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/working-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "workingTimes": [
                        #         {
                        #             "period": null,
                        #             "referenceDate": "2020-01-06",
                        #             "fullTimeWeeklyWorkingHours": 40.0,
                        #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                        #             "days": [
                        #                 {
                        #                     "dayNumber": 1,
                        #                     "employmentHours": 8.0,
                        #                     "careerBreaks": [
                        #                         {
                        #                             "type": "PART_TIME_PARENTAL_LEAVE",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "workSuspensions": [
                        #                         {
                        #                             "type": "WORK_SUSPENSION_MATERNITY",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                        #                 }
                        #             ]
                        #         }
                        #     ]
                        # }

                class skip_guaranteed_wage_conditions:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/skip-guaranteed-wage-conditions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/skip-guaranteed-wage-conditions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "skipGuaranteedWageConditions": false
                        # }

                class seniority_date:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/seniority-date
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/seniority-date').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "seniorityDate": "2021-12-31"
                        # }

                class reimbursements:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/reimbursements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "reimbursements": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "PENALTIES_REIMBURSEMENT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class payment_information:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/payment-information
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/payment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paymentType": "BANK_TRANSFER",
                        #     "companyBankAccount": {
                        #         "iban": "BE56258083902788",
                        #         "bic": "KREDBEBB"
                        #     },
                        #     "personBankAccount": null
                        # }

                class pay_frequency:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/pay-frequency
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/pay-frequency').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # "MONTH"

                class paid_expenses:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/paid-expenses
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "paidExpenses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class non_recurrent_result_related_bonuses:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/non-recurrent-result-related-bonuses
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/non-recurrent-result-related-bonuses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "nonRecurrentResultRelatedBonuses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "NON_RECURRENT_RESULT_RELATED_BONUS_SAME_PAYOUT_YEAR",
                        #                 "referenceYear": 2025
                        #             }
                        #         ]
                        #     }
                        # ]

                class imposed_wage_advances:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/imposed-wage-advances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedWageAdvances": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/imposed-gross-wage-elements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedGrossWageElements": [
                        #         {
                        #             "code": "0100",
                        #             "period": null,
                        #             "baseAmount": 3500,
                        #             "imposedResult": null,
                        #             "unitAmount": null,
                        #             "units": null
                        #         }
                        #     ]
                        # }

                class fiscal_exemptions_scientific_research:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/fiscal-exemptions-scientific-research
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/fiscal-exemptions-scientific-research').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fiscalExemptionsScientificResearch": [
                        #         {
                        #             "period": null,
                        #             "exemptionDecimalFraction": 0.5001,
                        #             "type": "YOUNG_INNOVATIVE_COMPANIES"
                        #         }
                        #     ]
                        # }

                class financial_products:
                    class stock_options:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/occasional-employee-agreements/{essReference}/financial-products/stock-options
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/financial-products/stock-options').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "stockOptionsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "stockOptions": [
                            #                 {
                            #                     "value": 55.0,
                            #                     "taxWithholdingAtSource": 55.0,
                            #                     "valuatedPercentage": 99.01,
                            #                     "definition": "STOCK_OPTION_OUTSIDE_STOCK_OPTION_LAW"
                            #                 }
                            #             ]
                            #         }
                            #     ]
                            # }

                class financial_allocation_rules:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/financial-allocation-rules
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "financialAllocationRules": [
                        #         {
                        #             "allocations": {},
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class finalization_group:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/finalization-group
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/finalization-group').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # 9999

                class fictitious_seniority_dates:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/fictitious-seniority-dates
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/fictitious-seniority-dates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "fictitiousSeniorityDates": [
                        #         {
                        #             "period": null,
                        #             "date": "2020-03-03"
                        #         }
                        #     ]
                        # }

                class establishment_units:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/establishment-units
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/establishment-units').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "establishmentUnits": [
                        #         {
                        #             "period": null,
                        #             "establishmentUnitNumber": 2123456789,
                        #             "region": "FLANDERS"
                        #         }
                        #     ]
                        # }

                class employment_periods:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/employment-periods
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/employment-periods').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "employmentPeriods": [
                        #         {
                        #             "contractualStartDate": "2020-03-03",
                        #             "contractualEndDate": "2020-03-03"
                        #         }
                        #     ]
                        # }

                class employment_information:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/employment-information
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/employment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "natureOfWork": "WHITE_COLLAR",
                        #     "nssoWorkerCode": 495,
                        #     "nssoEmployerClassCode": "010",
                        #     "jointCommittee": 200,
                        #     "retired": false,
                        #     "nssoRiskClasses": [
                        #         {
                        #             "period": {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "code": 401
                        #         }
                        #     ]
                        # }

                class company_cars:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/company-cars
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/company-cars').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "assignCompanyCars": {}
                        # }

                class commutes:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/commutes
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "commutes": [
                        #         {
                        #             "distance": 55.0,
                        #             "payoutRate": 100.0,
                        #             "frequency": "WORKING_DAYS",
                        #             "period": null,
                        #             "rateType": "MONTH",
                        #             "calculationMethod": "MONTHLY_AMOUNT",
                        #             "transportType": "PRIVATE"
                        #         }
                        #     ]
                        # }

                    class synchronize:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/occasional-employee-agreements/{essReference}/commutes/synchronize
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/commutes/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "impactedPeriod": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "commutes": [
                            #         {
                            #             "distance": 55.0,
                            #             "payoutRate": 100.0,
                            #             "frequency": "WORKING_DAYS",
                            #             "period": null,
                            #             "rateType": "MONTH",
                            #             "calculationMethod": "MONTHLY_AMOUNT",
                            #             "transportType": "PRIVATE"
                            #         }
                            #     ]
                            # }

                class calendar:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/calendar
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {}

                class bicycle_allowances:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/bicycle-allowances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "bicycleAllowances": [
                        #         {
                        #             "distance": 55.0,
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class basic_wages:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/basic-wages
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/basic-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "basicWages": [
                        #         {
                        #             "period": null,
                        #             "fullTimeBasicWage": 15.0,
                        #             "wageAboveWageScale": 20.0,
                        #             "wageAboveWageScalePhasingOut": 30.0,
                        #             "wageType": "MONTHLY_WAGE",
                        #             "wageCategoryName": "A"
                        #         }
                        #     ]
                        # }

                class accounting_divisions:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/occasional-employee-agreements/{essReference}/accounting-divisions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/occasional-employee-agreements/{essReference}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "accountingDivisions": [
                        #         {
                        #             "accountingOrganization": "ACC_DIV_1",
                        #             "accountingProfile": "02",
                        #             "costCenters": [
                        #                 {
                        #                     "value": "COST_CENTER_1",
                        #                     "decimalFraction": 1.0
                        #                 }
                        #             ],
                        #             "period": null
                        #         }
                        #     ]
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/occasional-employee-agreements
                """
                url = service.BASE_PATH + '/v1/occasional-employee-agreements'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "personId": "7c36226b-4535-425c-a188-0313314fee70",
                #     "serviceGroupId": "066106dc-4bc3-41cf-b1c9-723bfffc0e80",
                #     "occasionalEmployeeAgreementEssReference": "OCCASIONAL_EMPLOYEE_AGREEMENT_1",
                #     "essAgreement": "AGREEMENT_1",
                #     "employmentPeriods": [
                #         {
                #             "contractualStartDate": "2020-03-03",
                #             "contractualEndDate": "2020-03-03"
                #         }
                #     ],
                #     "payFrequency": "MONTH",
                #     "establishmentUnits": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "establishmentUnitNumber": 2123456789,
                #             "region": "FLANDERS"
                #         }
                #     ],
                #     "paymentInformation": {
                #         "paymentType": "BANK_TRANSFER",
                #         "companyBankAccount": {
                #             "iban": "BE56258083902788",
                #             "bic": "KREDBEBB"
                #         },
                #         "personBankAccount": null
                #     },
                #     "finalizationGroup": 9999,
                #     "seniorityDate": "2020-01-01",
                #     "skipGuaranteedWageConditions": true,
                #     "workingTimes": [
                #         {
                #             "period": null,
                #             "referenceDate": "2020-01-06",
                #             "fullTimeWeeklyWorkingHours": 40.0,
                #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                #             "days": [
                #                 {
                #                     "dayNumber": 1,
                #                     "employmentHours": 8.0,
                #                     "careerBreaks": [
                #                         {
                #                             "type": "PART_TIME_PARENTAL_LEAVE",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "workSuspensions": [
                #                         {
                #                             "type": "WORK_SUSPENSION_MATERNITY",
                #                             "hours": 8.0
                #                         }
                #                     ],
                #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                #                 }
                #             ]
                #         }
                #     ],
                #     "employmentInformation": {
                #         "natureOfWork": "WHITE_COLLAR",
                #         "nssoWorkerCode": 495,
                #         "nssoEmployerClassCode": "010",
                #         "jointCommittee": 200,
                #         "retired": false,
                #         "nssoRiskClasses": [
                #             {
                #                 "period": null,
                #                 "code": 401
                #             }
                #         ]
                #     }
                # }

            class identifiers:
                @staticmethod
                async def get(client, page_number=None, page_size=None, data=None) -> dict:
                    """
                    GET /v1/occasional-employee-agreements/identifiers
                    Query params: page_number (optional), page_size (optional)
                    """
                    url = service.BASE_PATH + '/v1/occasional-employee-agreements/identifiers'
                    query_params = {
                        'page_number': page_number,
                        'page_size': page_size,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class managing_director_agreements:
            class by_ess_reference:
                class reimbursements:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/reimbursements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "reimbursements": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "PENALTIES_REIMBURSEMENT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class payment_information:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/payment-information
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/payment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paymentType": "BANK_TRANSFER",
                        #     "companyBankAccount": {
                        #         "iban": "BE56258083902788",
                        #         "bic": "KREDBEBB"
                        #     },
                        #     "personBankAccount": null
                        # }

                class paid_expenses:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/paid-expenses
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "paidExpenses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class managing_director_agreement_period:
                    class inactive_periods:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/managing-director-agreements/{essReference}/managing-director-agreement-period/inactive-periods
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/managing-director-agreement-period/inactive-periods').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "impactedPeriod": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "inactivePeriods": [
                            #         null
                            #     ]
                            # }

                    class change:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/managing-director-agreements/{essReference}/managing-director-agreement-period/change
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/managing-director-agreement-period/change').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "startDate": "2021-01-01",
                            #     "endDate": "2025-01-01"
                            # }

                class imposed_wage_advances:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/imposed-wage-advances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedWageAdvances": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_tax_withholdings:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/imposed-tax-withholdings
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/imposed-tax-withholdings').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "periodicTaxWithholdings": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ],
                        #     "nonPeriodicTaxWithholdings": [
                        #         null
                        #     ]
                        # }

                class imposed_net_amounts:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/imposed-net-amounts
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/imposed-net-amounts').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedNetAmounts": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/imposed-gross-wage-elements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedGrossWageElements": [
                        #         {
                        #             "code": "0100",
                        #             "period": null,
                        #             "baseAmount": 3500,
                        #             "imposedResult": null,
                        #             "unitAmount": null,
                        #             "units": null
                        #         }
                        #     ]
                        # }

                class financial_products:
                    class stock_options:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/managing-director-agreements/{essReference}/financial-products/stock-options
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/financial-products/stock-options').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "stockOptionsByPeriod": [
                            #         {
                            #             "period": {
                            #                 "startDate": "2021-01-01",
                            #                 "endDate": "2025-01-01"
                            #             },
                            #             "stockOptions": [
                            #                 {
                            #                     "value": 55.0,
                            #                     "taxWithholdingAtSource": 55.0,
                            #                     "valuatedPercentage": 99.01,
                            #                     "definition": "STOCK_OPTION_OUTSIDE_STOCK_OPTION_LAW"
                            #                 }
                            #             ]
                            #         }
                            #     ]
                            # }

                class financial_allocation_rules:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/financial-allocation-rules
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "financialAllocationRules": [
                        #         {
                        #             "allocations": {},
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class finalization_group:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/finalization-group
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/finalization-group').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # 9999

                class extended_wage_calculation_end_date:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/extended-wage-calculation-end-date
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/extended-wage-calculation-end-date').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "date": "2021-01-01"
                        # }

                class company_cars:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/company-cars
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/company-cars').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "assignCompanyCars": {}
                        # }

                class cancel:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/cancel
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/cancel').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class accounting_divisions:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/managing-director-agreements/{essReference}/accounting-divisions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/managing-director-agreements/{essReference}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "accountingDivisions": [
                        #         {
                        #             "accountingOrganization": "ACC_DIV_1",
                        #             "accountingProfile": "02",
                        #             "costCenters": [
                        #                 {
                        #                     "value": "COST_CENTER_1",
                        #                     "decimalFraction": 1.0
                        #                 }
                        #             ],
                        #             "period": null
                        #         }
                        #     ]
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/managing-director-agreements
                """
                url = service.BASE_PATH + '/v1/managing-director-agreements'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "managingDirectorAgreementEssReference": "MANAGING_DIRECTOR_AGREEMENT_1",
                #     "essAgreement": "MANAGING_DIRECTOR_AGREEMENT_1",
                #     "managingDirectorAgreementPeriod": {
                #         "startDate": "2021-01-01",
                #         "endDate": "2025-01-01",
                #         "inactivePeriods": [
                #             {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             }
                #         ]
                #     },
                #     "paymentInformation": {
                #         "paymentType": "BANK_TRANSFER",
                #         "companyBankAccount": {
                #             "iban": "BE56258083902788",
                #             "bic": "KREDBEBB"
                #         },
                #         "personBankAccount": null
                #     },
                #     "finalizationGroup": 9999,
                #     "personEssReference": "PERSON_1",
                #     "serviceGroupEssReference": "SERVICE_GROUP_1"
                # }

            class identifiers:
                @staticmethod
                async def get(client, page_number=None, page_size=None, data=None) -> dict:
                    """
                    GET /v1/managing-director-agreements/identifiers
                    Query params: page_number (optional), page_size (optional)
                    """
                    url = service.BASE_PATH + '/v1/managing-director-agreements/identifiers'
                    query_params = {
                        'page_number': page_number,
                        'page_size': page_size,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class individual_vocational_training_agreements:
            class by_ess_reference:
                class working_times:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/working-times
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/working-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "workingTimes": [
                        #         {
                        #             "period": null,
                        #             "referenceDate": "2020-01-06",
                        #             "fullTimeWeeklyWorkingHours": 40.0,
                        #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                        #             "days": [
                        #                 {
                        #                     "dayNumber": 1,
                        #                     "employmentHours": 8.0,
                        #                     "careerBreaks": [
                        #                         {
                        #                             "type": "PART_TIME_PARENTAL_LEAVE",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "workSuspensions": [
                        #                         {
                        #                             "type": "WORK_SUSPENSION_MATERNITY",
                        #                             "hours": 8.0
                        #                         }
                        #                     ],
                        #                     "medicalAbsenceOfProgressiveWorkResumptionHours": 8.0
                        #                 }
                        #             ]
                        #         }
                        #     ]
                        # }

                class reimbursements:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/reimbursements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "reimbursements": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "PENALTIES_REIMBURSEMENT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class payment_information:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/payment-information
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/payment-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "paymentType": "BANK_TRANSFER",
                        #     "companyBankAccount": {
                        #         "iban": "BE56258083902788",
                        #         "bic": "KREDBEBB"
                        #     },
                        #     "personBankAccount": null
                        # }

                class paid_expenses:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/paid-expenses
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # [
                        #     {
                        #         "period": {
                        #             "startDate": "2021-01-01",
                        #             "endDate": "2025-01-01"
                        #         },
                        #         "paidExpenses": [
                        #             {
                        #                 "amount": 100.0,
                        #                 "definition": "EXPENSES_WITH_RECEIPTS_PAID_OUT"
                        #             }
                        #         ]
                        #     }
                        # ]

                class individual_vocational_training_defined_employment_period:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/individual-vocational-training-defined-employment-period
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/individual-vocational-training-defined-employment-period').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "individualVocationalTrainingDefinedEmploymentPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01",
                        #         "termination": null
                        #     }
                        # }

                class imposed_wage_advances:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/imposed-wage-advances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedWageAdvances": [
                        #         {
                        #             "period": null,
                        #             "amount": 500.99
                        #         }
                        #     ]
                        # }

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/imposed-gross-wage-elements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "imposedGrossWageElements": [
                        #         {
                        #             "code": "0100",
                        #             "period": null,
                        #             "baseAmount": 3500,
                        #             "imposedResult": null,
                        #             "unitAmount": null,
                        #             "units": null
                        #         }
                        #     ]
                        # }

                class financial_allocation_rules:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/financial-allocation-rules
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "financialAllocationRules": [
                        #         {
                        #             "allocations": {},
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class finalization_group:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/finalization-group
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/finalization-group').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # 9999

                class establishment_units:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/establishment-units
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/establishment-units').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "establishmentUnits": [
                        #         {
                        #             "period": null,
                        #             "establishmentUnitNumber": 2123456789,
                        #             "region": "FLANDERS"
                        #         }
                        #     ]
                        # }

                class commutes:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/commutes
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "commutes": [
                        #         {
                        #             "distance": 55.0,
                        #             "payoutRate": 100.0,
                        #             "frequency": "WORKING_DAYS",
                        #             "period": null,
                        #             "rateType": "MONTH",
                        #             "calculationMethod": "MONTHLY_AMOUNT",
                        #             "transportType": "PRIVATE"
                        #         }
                        #     ]
                        # }

                    class synchronize:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/individual-vocational-training-agreements/{essReference}/commutes/synchronize
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/commutes/synchronize').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "impactedPeriod": {
                            #         "startDate": "2021-01-01",
                            #         "endDate": "2025-01-01"
                            #     },
                            #     "commutes": [
                            #         {
                            #             "distance": 55.0,
                            #             "payoutRate": 100.0,
                            #             "frequency": "WORKING_DAYS",
                            #             "period": null,
                            #             "rateType": "MONTH",
                            #             "calculationMethod": "MONTHLY_AMOUNT",
                            #             "transportType": "PRIVATE"
                            #         }
                            #     ]
                            # }

                class cancel:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/cancel
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/cancel').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class calendar:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/calendar
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {}

                class bicycle_allowances:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/bicycle-allowances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "bicycleAllowances": [
                        #         {
                        #             "distance": 55.0,
                        #             "period": null
                        #         }
                        #     ]
                        # }

                class accounting_divisions:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/individual-vocational-training-agreements/{essReference}/accounting-divisions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/individual-vocational-training-agreements/{essReference}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "period": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "accountingDivisions": [
                        #         {
                        #             "accountingOrganization": "ACC_DIV_1",
                        #             "accountingProfile": "02",
                        #             "costCenters": [
                        #                 {
                        #                     "value": "COST_CENTER_1",
                        #                     "decimalFraction": 1.0
                        #                 }
                        #             ],
                        #             "period": null
                        #         }
                        #     ]
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/individual-vocational-training-agreements
                """
                url = service.BASE_PATH + '/v1/individual-vocational-training-agreements'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "personId": "7c36226b-4535-425c-a188-0313314fee70",
                #     "serviceGroupId": "066106dc-4bc3-41cf-b1c9-723bfffc0e80",
                #     "individualVocationalTrainingAgreementEssReference": "INDIVIDUAL_VOCATIONAL_TRAINING_AGREEMENT_1",
                #     "essAgreement": "INDIVIDUAL_VOCATIONAL_TRAINING_AGREEMENT_1",
                #     "jointCommittee": 200,
                #     "individualVocationalTrainingDefinedEmploymentPeriod": {
                #         "startDate": "2021-01-01",
                #         "endDate": "2025-01-01",
                #         "termination": null
                #     },
                #     "paymentInformation": {
                #         "paymentType": "BANK_TRANSFER",
                #         "companyBankAccount": {
                #             "iban": "BE56258083902788",
                #             "bic": "KREDBEBB"
                #         },
                #         "personBankAccount": null
                #     },
                #     "finalizationGroup": 9999,
                #     "establishmentUnits": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "establishmentUnitNumber": 2123456789,
                #             "region": "FLANDERS"
                #         }
                #     ],
                #     "workingTimes": [
                #         {
                #             "period": null,
                #             "referenceDate": "2020-01-06",
                #             "fullTimeWeeklyWorkingHours": 40.0,
                #             "referenceFullTimeWeeklyWorkingHours": 40.0,
                #             "days": [
                #                 {
                #                     "dayNumber": 1,
                #                     "employmentHours": 8.0
                #                 }
                #             ]
                #         }
                #     ]
                # }

            class identifiers:
                @staticmethod
                async def get(client, page_number=None, page_size=None, data=None) -> dict:
                    """
                    GET /v1/individual-vocational-training-agreements/identifiers
                    Query params: page_number (optional), page_size (optional)
                    """
                    url = service.BASE_PATH + '/v1/individual-vocational-training-agreements/identifiers'
                    query_params = {
                        'page_number': page_number,
                        'page_size': page_size,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class debt_files:
            class by_debt_file_ess_reference:
                class number_of_dependent_children:
                    @staticmethod
                    async def put(client, debt_file_ess_reference, data=None) -> dict:
                        """
                        PUT /v1/debt-files/{debt-file-ess-reference}/number-of-dependent-children
                        Path params: debt-file-ess-reference (required)
                        """
                        path_params = {
                            'debt-file-ess-reference': debt_file_ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/number-of-dependent-children').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "impactedPeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "numberOfDependentChildren": [
                        #         {
                        #             "period": null,
                        #             "value": 0
                        #         }
                        #     ]
                        # }

                class debts:
                    class by_debt_ess_reference:
                        class wage_confiscation:
                            class state:
                                @staticmethod
                                async def put(client, debt_file_ess_reference, debt_ess_reference, data=None) -> dict:
                                    """
                                    PUT /v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/wage-confiscation/state
                                    Path params: debt-file-ess-reference (required), debt-ess-reference (required)
                                    """
                                    path_params = {
                                        'debt-file-ess-reference': debt_file_ess_reference,
                                        'debt-ess-reference': debt_ess_reference,
                                    }
                                    url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/wage-confiscation/state').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'PUT', url, json=data, params=query_params,
                                    )
                                    # Example request body:
                                    # {
                                    #     "executiveState": {
                                    #         "significationDate": "2020-01-01",
                                    #         "objected": false
                                    #     },
                                    #     "retainingState": null
                                    # }

                        class terminate:
                            @staticmethod
                            async def put(client, debt_file_ess_reference, debt_ess_reference, data=None) -> dict:
                                """
                                PUT /v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/terminate
                                Path params: debt-file-ess-reference (required), debt-ess-reference (required)
                                """
                                path_params = {
                                    'debt-file-ess-reference': debt_file_ess_reference,
                                    'debt-ess-reference': debt_ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/terminate').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )

                        class start_amount:
                            @staticmethod
                            async def put(client, debt_file_ess_reference, debt_ess_reference, data=None) -> dict:
                                """
                                PUT /v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/start-amount
                                Path params: debt-file-ess-reference (required), debt-ess-reference (required)
                                """
                                path_params = {
                                    'debt-file-ess-reference': debt_file_ess_reference,
                                    'debt-ess-reference': debt_ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/start-amount').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "startAmount": 2500.0
                                # }

                        class rank:
                            @staticmethod
                            async def put(client, debt_file_ess_reference, debt_ess_reference, data=None) -> dict:
                                """
                                PUT /v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/rank
                                Path params: debt-file-ess-reference (required), debt-ess-reference (required)
                                """
                                path_params = {
                                    'debt-file-ess-reference': debt_file_ess_reference,
                                    'debt-ess-reference': debt_ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/rank').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "rank": 1
                                # }

                        class private_deed_wage_transfer:
                            class objected:
                                @staticmethod
                                async def put(client, debt_file_ess_reference, debt_ess_reference, data=None) -> dict:
                                    """
                                    PUT /v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/private-deed-wage-transfer/objected
                                    Path params: debt-file-ess-reference (required), debt-ess-reference (required)
                                    """
                                    path_params = {
                                        'debt-file-ess-reference': debt_file_ess_reference,
                                        'debt-ess-reference': debt_ess_reference,
                                    }
                                    url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/private-deed-wage-transfer/objected').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'PUT', url, json=data, params=query_params,
                                    )
                                    # Example request body:
                                    # {
                                    #     "objected": false
                                    # }

                        class manner_of_calculation_scales:
                            class maximum_amount_to_withhold:
                                @staticmethod
                                async def put(client, debt_file_ess_reference, debt_ess_reference, data=None) -> dict:
                                    """
                                    PUT /v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/manner-of-calculation-scales/maximum-amount-to-withhold
                                    Path params: debt-file-ess-reference (required), debt-ess-reference (required)
                                    """
                                    path_params = {
                                        'debt-file-ess-reference': debt_file_ess_reference,
                                        'debt-ess-reference': debt_ess_reference,
                                    }
                                    url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/manner-of-calculation-scales/maximum-amount-to-withhold').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'PUT', url, json=data, params=query_params,
                                    )
                                    # Example request body:
                                    # {
                                    #     "impactedPeriod": {
                                    #         "startDate": "2021-01-01",
                                    #         "endDate": "2025-01-01"
                                    #     },
                                    #     "maximumAmountToWithholdHistory": [
                                    #         {
                                    #             "period": null,
                                    #             "amount": 2500.0
                                    #         }
                                    #     ]
                                    # }

                        class manner_of_calculation_fixed_amount:
                            class amount_to_withhold:
                                @staticmethod
                                async def put(client, debt_file_ess_reference, debt_ess_reference, data=None) -> dict:
                                    """
                                    PUT /v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/manner-of-calculation-fixed-amount/amount-to-withhold
                                    Path params: debt-file-ess-reference (required), debt-ess-reference (required)
                                    """
                                    path_params = {
                                        'debt-file-ess-reference': debt_file_ess_reference,
                                        'debt-ess-reference': debt_ess_reference,
                                    }
                                    url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/manner-of-calculation-fixed-amount/amount-to-withhold').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'PUT', url, json=data, params=query_params,
                                    )
                                    # Example request body:
                                    # {
                                    #     "impactedPeriod": {
                                    #         "startDate": "2021-01-01",
                                    #         "endDate": "2025-01-01"
                                    #     },
                                    #     "amountToWithholdHistory": [
                                    #         {
                                    #             "period": null,
                                    #             "amount": 2500.0
                                    #         }
                                    #     ]
                                    # }

                        class juridical_procedure:
                            class payment_information:
                                @staticmethod
                                async def put(client, debt_file_ess_reference, debt_ess_reference, data=None) -> dict:
                                    """
                                    PUT /v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/juridical-procedure/payment-information
                                    Path params: debt-file-ess-reference (required), debt-ess-reference (required)
                                    """
                                    path_params = {
                                        'debt-file-ess-reference': debt_file_ess_reference,
                                        'debt-ess-reference': debt_ess_reference,
                                    }
                                    url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/juridical-procedure/payment-information').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'PUT', url, json=data, params=query_params,
                                    )
                                    # Example request body:
                                    # {
                                    #     "paymentType": "BANK_TRANSFER",
                                    #     "companyBankAccount": {
                                    #         "iban": "BE56258083902788",
                                    #         "bic": "KREDBEBB"
                                    #     },
                                    #     "personBankAccount": null
                                    # }

                        class cancel:
                            @staticmethod
                            async def put(client, debt_file_ess_reference, debt_ess_reference, data=None) -> dict:
                                """
                                PUT /v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/cancel
                                Path params: debt-file-ess-reference (required), debt-ess-reference (required)
                                """
                                path_params = {
                                    'debt-file-ess-reference': debt_file_ess_reference,
                                    'debt-ess-reference': debt_ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/debts/{debt-ess-reference}/cancel').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )

                    @staticmethod
                    async def post(client, debt_file_ess_reference, data=None) -> dict:
                        """
                        POST /v1/debt-files/{debt-file-ess-reference}/debts
                        Path params: debt-file-ess-reference (required)
                        """
                        path_params = {
                            'debt-file-ess-reference': debt_file_ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/debts').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "essReference": "DEBT_1",
                        #     "startAmount": 2500.0,
                        #     "startDate": "2020-01-01",
                        #     "mannerOfCalculation": null,
                        #     "juridicalProcedure": null,
                        #     "rank": 1
                        # }

                class collective_debt_settlements:
                    class by_collective_debt_settlement_ess_reference:
                        class rank:
                            @staticmethod
                            async def put(client, debt_file_ess_reference, collective_debt_settlement_ess_reference, data=None) -> dict:
                                """
                                PUT /v1/debt-files/{debt-file-ess-reference}/collective-debt-settlements/{collective-debt-settlement-ess-reference}/rank
                                Path params: debt-file-ess-reference (required), collective-debt-settlement-ess-reference (required)
                                """
                                path_params = {
                                    'debt-file-ess-reference': debt_file_ess_reference,
                                    'collective-debt-settlement-ess-reference': collective_debt_settlement_ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/collective-debt-settlements/{collective-debt-settlement-ess-reference}/rank').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "rank": 1
                                # }

                        class payment_information:
                            @staticmethod
                            async def put(client, debt_file_ess_reference, collective_debt_settlement_ess_reference, data=None) -> dict:
                                """
                                PUT /v1/debt-files/{debt-file-ess-reference}/collective-debt-settlements/{collective-debt-settlement-ess-reference}/payment-information
                                Path params: debt-file-ess-reference (required), collective-debt-settlement-ess-reference (required)
                                """
                                path_params = {
                                    'debt-file-ess-reference': debt_file_ess_reference,
                                    'collective-debt-settlement-ess-reference': collective_debt_settlement_ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/collective-debt-settlements/{collective-debt-settlement-ess-reference}/payment-information').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "paymentType": "BANK_TRANSFER",
                                #     "companyBankAccount": {
                                #         "iban": "BE56258083902788",
                                #         "bic": "KREDBEBB"
                                #     },
                                #     "personBankAccount": null
                                # }

                        class deactivate:
                            @staticmethod
                            async def put(client, debt_file_ess_reference, collective_debt_settlement_ess_reference, data=None) -> dict:
                                """
                                PUT /v1/debt-files/{debt-file-ess-reference}/collective-debt-settlements/{collective-debt-settlement-ess-reference}/deactivate
                                Path params: debt-file-ess-reference (required), collective-debt-settlement-ess-reference (required)
                                """
                                path_params = {
                                    'debt-file-ess-reference': debt_file_ess_reference,
                                    'collective-debt-settlement-ess-reference': collective_debt_settlement_ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/collective-debt-settlements/{collective-debt-settlement-ess-reference}/deactivate').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )

                    @staticmethod
                    async def post(client, debt_file_ess_reference, data=None) -> dict:
                        """
                        POST /v1/debt-files/{debt-file-ess-reference}/collective-debt-settlements
                        Path params: debt-file-ess-reference (required)
                        """
                        path_params = {
                            'debt-file-ess-reference': debt_file_ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/debt-files/{debt-file-ess-reference}/collective-debt-settlements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "essReference": "COLLECTIVE_DEBT_SETTLEMENT_1",
                        #     "paymentInformation": {
                        #         "paymentType": "BANK_TRANSFER",
                        #         "companyBankAccount": {
                        #             "iban": "BE56258083902788",
                        #             "bic": "KREDBEBB"
                        #         },
                        #         "personBankAccount": null
                        #     },
                        #     "rank": 1
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/debt-files
                """
                url = service.BASE_PATH + '/v1/debt-files'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "essReference": "DEBT_FILE_1",
                #     "numberOfDependentChildren": [
                #         {
                #             "period": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "value": 0
                #         }
                #     ],
                #     "debt": {
                #         "essReference": "DEBT_1",
                #         "startAmount": 2500.0,
                #         "startDate": "2020-01-01",
                #         "mannerOfCalculation": null,
                #         "juridicalProcedure": null,
                #         "rank": 1
                #     },
                #     "collectiveDebtSettlement": {
                #         "essReference": "COLLECTIVE_DEBT_SETTLEMENT_1",
                #         "paymentInformation": {
                #             "paymentType": "BANK_TRANSFER",
                #             "companyBankAccount": {
                #                 "iban": "BE56258083902788",
                #                 "bic": "KREDBEBB"
                #             },
                #             "personBankAccount": null
                #         },
                #         "rank": 1
                #     },
                #     "personEssReference": "PERSON_1"
                # }

            class identifiers:
                @staticmethod
                async def get(client, page_number=None, page_size=None, data=None) -> dict:
                    """
                    GET /v1/debt-files/identifiers
                    Query params: page_number (optional), page_size (optional)
                    """
                    url = service.BASE_PATH + '/v1/debt-files/identifiers'
                    query_params = {
                        'page_number': page_number,
                        'page_size': page_size,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class contracts:
            class by_contract_ess_reference:
                class service_groups:
                    class by_service_group_ess_reference:
                        class wage_calculation_service:
                            class end_date:
                                @staticmethod
                                async def put(client, contract_ess_reference, service_group_ess_reference, data=None) -> dict:
                                    """
                                    PUT /v1/contracts/{contractEssReference}/service-groups/{serviceGroupEssReference}/wage-calculation-service/end-date
                                    Path params: contractEssReference (required), serviceGroupEssReference (required)
                                    """
                                    path_params = {
                                        'contractEssReference': contract_ess_reference,
                                        'serviceGroupEssReference': service_group_ess_reference,
                                    }
                                    url = (service.BASE_PATH + '/v1/contracts/{contractEssReference}/service-groups/{serviceGroupEssReference}/wage-calculation-service/end-date').format(**path_params)
                                    query_params = None
                                    return await client.request(
                                        'PUT', url, json=data, params=query_params,
                                    )
                                    # Example request body:
                                    # {
                                    #     "endDate": "2025-12-31"
                                    # }

                        class order_vouchers_services:
                            @staticmethod
                            async def put(client, contract_ess_reference, service_group_ess_reference, data=None) -> dict:
                                """
                                PUT /v1/contracts/{contractEssReference}/service-groups/{serviceGroupEssReference}/order-vouchers-services
                                Path params: contractEssReference (required), serviceGroupEssReference (required)
                                """
                                path_params = {
                                    'contractEssReference': contract_ess_reference,
                                    'serviceGroupEssReference': service_group_ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/contracts/{contractEssReference}/service-groups/{serviceGroupEssReference}/order-vouchers-services').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "orderMealVouchersService": {
                                #         "period": {
                                #             "startDate": "2021-01-01",
                                #             "endDate": "2025-01-01"
                                #         },
                                #         "provider": "SODEXO",
                                #         "orderAutomatically": true
                                #     },
                                #     "orderEcoVouchersService": null,
                                #     "orderGiftVouchersService": null,
                                #     "orderConsumptionVouchersService": {
                                #         "provider": "string",
                                #         "period": {
                                #             "startDate": "string",
                                #             "endDate": "string"
                                #         },
                                #         "orderAutomatically": true
                                #     },
                                #     "orderSportAndCultureVouchersService": null
                                # }

                    @staticmethod
                    async def post(client, contract_ess_reference, data=None) -> dict:
                        """
                        POST /v1/contracts/{contractEssReference}/service-groups
                        Path params: contractEssReference (required)
                        """
                        path_params = {
                            'contractEssReference': contract_ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/contracts/{contractEssReference}/service-groups').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "essReference": "SERVICE_GROUP_1",
                        #     "wageCalculationServicePeriod": {
                        #         "startDate": "2021-01-01",
                        #         "endDate": "2025-01-01"
                        #     },
                        #     "orderMealVouchersService": {
                        #         "period": null,
                        #         "provider": "SODEXO",
                        #         "orderAutomatically": true
                        #     },
                        #     "orderEcoVouchersService": null,
                        #     "orderGiftVouchersService": null,
                        #     "orderConsumptionVouchersService": null,
                        #     "orderSportAndCultureVouchersService": null
                        # }

                class end_information:
                    @staticmethod
                    async def put(client, contract_ess_reference, data=None) -> dict:
                        """
                        PUT /v1/contracts/{contractEssReference}/end-information
                        Path params: contractEssReference (required)
                        """
                        path_params = {
                            'contractEssReference': contract_ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/contracts/{contractEssReference}/end-information').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "contractEndInformation": {
                        #         "endDate": "2021-01-01",
                        #         "bankruptcy": true
                        #     }
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/contracts
                """
                url = service.BASE_PATH + '/v1/contracts'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "essReference": "CONTRACT_1",
                #     "startDate": "string",
                #     "contractEndInformation": {
                #         "endDate": "2021-01-01",
                #         "bankruptcy": true
                #     },
                #     "serviceGroups": [
                #         {
                #             "essReference": "SERVICE_GROUP_1",
                #             "wageCalculationServicePeriod": {
                #                 "startDate": "2021-01-01",
                #                 "endDate": "2025-01-01"
                #             },
                #             "orderMealVouchersService": {
                #                 "period": null,
                #                 "provider": "SODEXO",
                #                 "orderAutomatically": true
                #             },
                #             "orderEcoVouchersService": null,
                #             "orderGiftVouchersService": null,
                #             "orderConsumptionVouchersService": null,
                #             "orderSportAndCultureVouchersService": null
                #         }
                #     ],
                #     "companyEssReference": "COMPANY_1"
                # }

            class identifiers:
                @staticmethod
                async def get(client, page_number=None, page_size=None, data=None) -> dict:
                    """
                    GET /v1/contracts/identifiers
                    Query params: page_number (optional), page_size (optional)
                    """
                    url = service.BASE_PATH + '/v1/contracts/identifiers'
                    query_params = {
                        'page_number': page_number,
                        'page_size': page_size,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class companycars:
            class by_ess_reference:
                @staticmethod
                async def put(client, ess_reference, data=None) -> dict:
                    """
                    PUT /v1/companycars/{essReference}
                    Path params: essReference (required)
                    """
                    path_params = {
                        'essReference': ess_reference,
                    }
                    url = (service.BASE_PATH + '/v1/companycars/{essReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "licensePlate": "1-ABC-123",
                    #     "carbonDioxide": 125,
                    #     "catalogValue": 25000.0,
                    #     "fuelType": "DIESEL",
                    #     "firstRegistrationDate": "2021-01-01",
                    #     "purchaseDate": "2021-01-01",
                    #     "period": {
                    #         "startDate": "2021-01-01",
                    #         "endDate": "2025-01-01"
                    #     },
                    #     "poolCar": false,
                    #     "lightCommercialVehicle": false,
                    #     "fakeHybrid": true,
                    #     "notHybridCo2": 530
                    # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/companycars
                """
                url = service.BASE_PATH + '/v1/companycars'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "licensePlate": "1-ABC-123",
                #     "carbonDioxide": 125,
                #     "catalogValue": 25000.0,
                #     "fuelType": "DIESEL",
                #     "firstRegistrationDate": "2021-01-01",
                #     "purchaseDate": "2021-01-01",
                #     "period": {
                #         "startDate": "2021-01-01",
                #         "endDate": "2025-01-01"
                #     },
                #     "poolCar": false,
                #     "lightCommercialVehicle": false,
                #     "fakeHybrid": true,
                #     "notHybridCo2": 530,
                #     "companyCarEssReference": "COMPANY_CAR_1",
                #     "companyEssReference": "COMPANY_1"
                # }

        class company_onboardings:
            class by_company_ess_reference:
                class person_onboardings:
                    class by_person_ess_reference:
                        class finish:
                            @staticmethod
                            async def put(client, company_ess_reference, person_ess_reference, data=None) -> dict:
                                """
                                PUT /v1/company-onboardings/{companyEssReference}/person-onboardings/{personEssReference}/finish
                                Path params: companyEssReference (required), personEssReference (required)
                                """
                                path_params = {
                                    'companyEssReference': company_ess_reference,
                                    'personEssReference': person_ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/company-onboardings/{companyEssReference}/person-onboardings/{personEssReference}/finish').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )

                        class fail:
                            @staticmethod
                            async def put(client, company_ess_reference, person_ess_reference, data=None) -> dict:
                                """
                                PUT /v1/company-onboardings/{companyEssReference}/person-onboardings/{personEssReference}/fail
                                Path params: companyEssReference (required), personEssReference (required)
                                """
                                path_params = {
                                    'companyEssReference': company_ess_reference,
                                    'personEssReference': person_ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/company-onboardings/{companyEssReference}/person-onboardings/{personEssReference}/fail').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "personOnboardingError": "A person onboarding error message",
                                #     "agreementOnboardingErrors": {}
                                # }

                    @staticmethod
                    async def post(client, company_ess_reference, data=None) -> dict:
                        """
                        POST /v1/company-onboardings/{companyEssReference}/person-onboardings
                        Path params: companyEssReference (required)
                        """
                        path_params = {
                            'companyEssReference': company_ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/company-onboardings/{companyEssReference}/person-onboardings').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "personEssReference": "PERSON_1"
                        # }

                class finish:
                    @staticmethod
                    async def put(client, company_ess_reference, data=None) -> dict:
                        """
                        PUT /v1/company-onboardings/{companyEssReference}/finish
                        Path params: companyEssReference (required)
                        """
                        path_params = {
                            'companyEssReference': company_ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/company-onboardings/{companyEssReference}/finish').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class fail:
                    @staticmethod
                    async def put(client, company_ess_reference, data=None) -> dict:
                        """
                        PUT /v1/company-onboardings/{companyEssReference}/fail
                        Path params: companyEssReference (required)
                        """
                        path_params = {
                            'companyEssReference': company_ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/company-onboardings/{companyEssReference}/fail').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "companyOnboardingError": "A company onboarding error message"
                        # }

                class approve:
                    @staticmethod
                    async def put(client, company_ess_reference, data=None) -> dict:
                        """
                        PUT /v1/company-onboardings/{companyEssReference}/approve
                        Path params: companyEssReference (required)
                        """
                        path_params = {
                            'companyEssReference': company_ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/company-onboardings/{companyEssReference}/approve').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

                class abort:
                    @staticmethod
                    async def put(client, company_ess_reference, data=None) -> dict:
                        """
                        PUT /v1/company-onboardings/{companyEssReference}/abort
                        Path params: companyEssReference (required)
                        """
                        path_params = {
                            'companyEssReference': company_ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/company-onboardings/{companyEssReference}/abort').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/company-onboardings
                """
                url = service.BASE_PATH + '/v1/company-onboardings'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "companyEssReference": "COMPANY_1",
                #     "expectedOnboardedPersonEssReferences": [
                #         "string"
                #     ]
                # }

            class identifiers:
                @staticmethod
                async def get(client, page_number=None, page_size=None, data=None) -> dict:
                    """
                    GET /v1/company-onboardings/identifiers
                    Query params: page_number (optional), page_size (optional)
                    """
                    url = service.BASE_PATH + '/v1/company-onboardings/identifiers'
                    query_params = {
                        'page_number': page_number,
                        'page_size': page_size,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class companies:
            class by_ess_reference:
                class social_security_employer:
                    class nsso_number:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/companies/{essReference}/social-security-employer/nsso-number
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/companies/{essReference}/social-security-employer/nsso-number').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "value": "099755284",
                            #     "inactivePeriods": [
                            #         {
                            #             "startDate": "2021-01-01",
                            #             "endDate": "2025-01-01"
                            #         }
                            #     ]
                            # }

                    class information:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/companies/{essReference}/social-security-employer/information
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/companies/{essReference}/social-security-employer/information').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "socialSecurityEmployerClasses": [
                            #         {
                            #             "code": "010",
                            #             "fsoCodes": [
                            #                 {
                            #                     "period": {
                            #                         "startDate": "2021-01-01",
                            #                         "endDate": "2025-01-01"
                            #                     },
                            #                     "fsoCode": "C",
                            #                     "whiteCollarFundSteeringCode": "string",
                            #                     "blueCollarFundSteeringCode": "string"
                            #                 }
                            #             ],
                            #             "fundInformation": [
                            #                 null
                            #             ]
                            #         }
                            #     ],
                            #     "importancyCodes": [
                            #         {
                            #             "period": null,
                            #             "importancyCode": 1
                            #         }
                            #     ]
                            # }

                    @staticmethod
                    async def post(client, ess_reference, data=None) -> dict:
                        """
                        POST /v1/companies/{essReference}/social-security-employer
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/companies/{essReference}/social-security-employer').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "nssoReference": "COMPANY_1",
                        #     "nssoNumber": {
                        #         "value": "099755284",
                        #         "inactivePeriods": [
                        #             {
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             }
                        #         ]
                        #     },
                        #     "socialSecurityEmployerInformation": {
                        #         "socialSecurityEmployerClasses": [
                        #             {
                        #                 "code": "010",
                        #                 "fsoCodes": [
                        #                     {
                        #                         "period": null,
                        #                         "fsoCode": "C",
                        #                         "whiteCollarFundSteeringCode": "string",
                        #                         "blueCollarFundSteeringCode": "string"
                        #                     }
                        #                 ],
                        #                 "fundInformation": [
                        #                     null
                        #                 ]
                        #             }
                        #         ],
                        #         "importancyCodes": [
                        #             {
                        #                 "period": null,
                        #                 "importancyCode": 1
                        #             }
                        #         ]
                        #     }
                        # }

                class official_language:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/companies/{essReference}/official-language
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/companies/{essReference}/official-language').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "officialLanguage": "DUTCH"
                        # }

                class name:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/companies/{essReference}/name
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/companies/{essReference}/name').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "name": "FEGEKA"
                        # }

                class fiscal_information:
                    class fiscal_periodicity:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/companies/{essReference}/fiscal-information/fiscal-periodicity
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/companies/{essReference}/fiscal-information/fiscal-periodicity').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "fiscalPeriodicity": [
                            #         {
                            #             "startYear": 2020,
                            #             "endYear": null,
                            #             "fiscalDeclarationPeriodicity": "MONTH"
                            #         }
                            #     ]
                            # }

                    class fiscal_exemption_rights:
                        class fiscal_exemption_rights_start_up_enterprise:
                            @staticmethod
                            async def put(client, ess_reference, data=None) -> dict:
                                """
                                PUT /v1/companies/{essReference}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-start-up-enterprise
                                Path params: essReference (required)
                                """
                                path_params = {
                                    'essReference': ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/companies/{essReference}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-start-up-enterprise').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "impactedPeriod": {
                                #         "startDate": "string",
                                #         "endDate": "string"
                                #     },
                                #     "fiscalExemptionRightsStartUpEnterprise": [
                                #         {
                                #             "period": {
                                #                 "startDate": "2021-01-01",
                                #                 "endDate": "2025-01-01"
                                #             },
                                #             "cbeRegistrationDate": "2021-01-01",
                                #             "size": "MICRO"
                                #         }
                                #     ]
                                # }

                        class fiscal_exemption_rights_scientific_research:
                            @staticmethod
                            async def put(client, ess_reference, data=None) -> dict:
                                """
                                PUT /v1/companies/{essReference}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-scientific-research
                                Path params: essReference (required)
                                """
                                path_params = {
                                    'essReference': ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/companies/{essReference}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-scientific-research').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "impactedPeriod": {
                                #         "startDate": "2021-01-01",
                                #         "endDate": "2025-01-01"
                                #     },
                                #     "fiscalExemptionRightsScientificResearch": [
                                #         {
                                #             "period": null,
                                #             "smallOrMediumSizedEnterprise": true
                                #         }
                                #     ]
                                # }

                        class fiscal_exemption_rights_kmo_ipa:
                            @staticmethod
                            async def put(client, ess_reference, data=None) -> dict:
                                """
                                PUT /v1/companies/{essReference}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-kmo-ipa
                                Path params: essReference (required)
                                """
                                path_params = {
                                    'essReference': ess_reference,
                                }
                                url = (service.BASE_PATH + '/v1/companies/{essReference}/fiscal-information/fiscal-exemption-rights/fiscal-exemption-rights-kmo-ipa').format(**path_params)
                                query_params = None
                                return await client.request(
                                    'PUT', url, json=data, params=query_params,
                                )
                                # Example request body:
                                # {
                                #     "impactedPeriod": {
                                #         "startDate": "2021-01-01",
                                #         "endDate": "2025-01-01"
                                #     },
                                #     "fiscalExemptionRightsKmoIpa": [
                                #         {
                                #             "period": null
                                #         }
                                #     ]
                                # }

                    class closure_date_fiscal_year:
                        @staticmethod
                        async def put(client, ess_reference, data=None) -> dict:
                            """
                            PUT /v1/companies/{essReference}/fiscal-information/closure-date-fiscal-year
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/v1/companies/{essReference}/fiscal-information/closure-date-fiscal-year').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PUT', url, json=data, params=query_params,
                            )
                            # Example request body:
                            # {
                            #     "fiscalYear": 0,
                            #     "closureDate": "string"
                            # }

                class company_number:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/companies/{essReference}/company-number
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/companies/{essReference}/company-number').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "companyNumber": "0448621832"
                        # }

                class address:
                    @staticmethod
                    async def put(client, ess_reference, data=None) -> dict:
                        """
                        PUT /v1/companies/{essReference}/address
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/companies/{essReference}/address').format(**path_params)
                        query_params = None
                        return await client.request(
                            'PUT', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "street": "Dorpsstraat",
                        #     "houseNumber": "487C",
                        #     "box": "2A",
                        #     "city": "Leuven",
                        #     "postalCode": 3000,
                        #     "countryCode": "BE"
                        # }

                class transferred_employer_target_group_deductions:
                    @staticmethod
                    async def post(client, ess_reference, data=None) -> dict:
                        """
                        POST /v1/companies/{essReference}/transferred-employer-target-group-deductions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/v1/companies/{essReference}/transferred-employer-target-group-deductions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )
                        # Example request body:
                        # {
                        #     "rights": {
                        #         "firstEmployeeTargetGroupDeductionRight": {
                        #             "actionRight": "APPLY",
                        #             "startDate": "2020-01-01",
                        #             "startQuarter": 20201,
                        #             "endQuarter": 20204,
                        #             "numberOfQuartersAppliedAtStart": 4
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
                        #                 "startDate": "2021-01-01",
                        #                 "endDate": "2025-01-01"
                        #             },
                        #             "numberOfEmployees": 1
                        #         }
                        #     ]
                        # }

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/companies
                """
                url = service.BASE_PATH + '/v1/companies'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "essReference": "COMPANY_1",
                #     "paymentReference": "ACERTANET COMPANY_1",
                #     "name": "FEGEKA",
                #     "companyNumber": "0448621832",
                #     "officialLanguage": "DUTCH",
                #     "address": {
                #         "street": "Dorpsstraat",
                #         "houseNumber": "487C",
                #         "box": "2A",
                #         "city": "Leuven",
                #         "postalCode": 3000,
                #         "countryCode": "BE"
                #     },
                #     "fiscalInformation": {
                #         "fiscalReference": "COMPANY_1",
                #         "fiscalPeriodicity": [
                #             {
                #                 "startYear": 2020,
                #                 "endYear": null,
                #                 "fiscalDeclarationPeriodicity": "MONTH"
                #             }
                #         ],
                #         "fiscalExemptionRights": {
                #             "fiscalExemptionRightsKmoIpa": [
                #                 {
                #                     "period": {
                #                         "startDate": "2021-01-01",
                #                         "endDate": "2025-01-01"
                #                     }
                #                 }
                #             ],
                #             "fiscalExemptionRightsStartUpEnterprise": [
                #                 {
                #                     "period": null,
                #                     "cbeRegistrationDate": "2021-01-01",
                #                     "size": "MICRO"
                #                 }
                #             ],
                #             "fiscalExemptionRightsScientificResearch": [
                #                 {
                #                     "period": null,
                #                     "smallOrMediumSizedEnterprise": true
                #                 }
                #             ]
                #         },
                #         "closureDateByFiscalYear": {}
                #     },
                #     "everesstStartDate": "2022-01-01"
                # }

            class identifiers:
                @staticmethod
                async def get(client, page_number=None, page_size=None, data=None) -> dict:
                    """
                    GET /v1/companies/identifiers
                    Query params: page_number (optional), page_size (optional)
                    """
                    url = service.BASE_PATH + '/v1/companies/identifiers'
                    query_params = {
                        'page_number': page_number,
                        'page_size': page_size,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class ess_reference:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /v1/companies/ess-reference
                    """
                    url = service.BASE_PATH + '/v1/companies/ess-reference'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class synchronize:
            class vacation_certificates:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/vacation-certificates
                    """
                    url = service.BASE_PATH + '/v1/synchronize/vacation-certificates'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class transferred_wages_and_performances:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/transferred-wages-and-performances
                    """
                    url = service.BASE_PATH + '/v1/synchronize/transferred-wages-and-performances'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class structural_employee_agreements:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/structural-employee-agreements
                    """
                    url = service.BASE_PATH + '/v1/synchronize/structural-employee-agreements'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class social_security_employers:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/social-security-employers
                    """
                    url = service.BASE_PATH + '/v1/synchronize/social-security-employers'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class reimbursements:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/reimbursements
                    """
                    url = service.BASE_PATH + '/v1/synchronize/reimbursements'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class persons:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/persons
                    """
                    url = service.BASE_PATH + '/v1/synchronize/persons'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class occasional_employee_agreements:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/occasional-employee-agreements
                    """
                    url = service.BASE_PATH + '/v1/synchronize/occasional-employee-agreements'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class managing_director_agreements:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/managing-director-agreements
                    """
                    url = service.BASE_PATH + '/v1/synchronize/managing-director-agreements'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class involuntary_part_times:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/involuntary-part-times
                    """
                    url = service.BASE_PATH + '/v1/synchronize/involuntary-part-times'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class individual_vocational_training_agreements:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/individual-vocational-training-agreements
                    """
                    url = service.BASE_PATH + '/v1/synchronize/individual-vocational-training-agreements'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class imposed_gross_wage_elements:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/imposed-gross-wage-elements
                    """
                    url = service.BASE_PATH + '/v1/synchronize/imposed-gross-wage-elements'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class contracts:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/contracts
                    """
                    url = service.BASE_PATH + '/v1/synchronize/contracts'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class company_cars:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/company-cars
                    """
                    url = service.BASE_PATH + '/v1/synchronize/company-cars'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class companies:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/companies
                    """
                    url = service.BASE_PATH + '/v1/synchronize/companies'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class calendars:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /v1/synchronize/calendars
                    """
                    url = service.BASE_PATH + '/v1/synchronize/calendars'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

        class company_cars:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /v1/company-cars
                """
                url = service.BASE_PATH + '/v1/company-cars'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "licensePlate": "1-ABC-123",
                #     "carbonDioxide": 125,
                #     "catalogValue": 25000.0,
                #     "fuelType": "DIESEL",
                #     "firstRegistrationDate": "2021-01-01",
                #     "purchaseDate": "2021-01-01",
                #     "period": {
                #         "startDate": "2021-01-01",
                #         "endDate": "2025-01-01"
                #     },
                #     "poolCar": false,
                #     "lightCommercialVehicle": false,
                #     "fakeHybrid": true,
                #     "notHybridCo2": 530,
                #     "companyCarEssReference": "COMPANY_CAR_1",
                #     "companyEssReference": "COMPANY_1"
                # }

            class identifiers:
                @staticmethod
                async def get(client, page_number=None, page_size=None, data=None) -> dict:
                    """
                    GET /v1/company-cars/identifiers
                    Query params: page_number (optional), page_size (optional)
                    """
                    url = service.BASE_PATH + '/v1/company-cars/identifiers'
                    query_params = {
                        'page_number': page_number,
                        'page_size': page_size,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class person_onboardings:
            class identifiers:
                @staticmethod
                async def get(client, page_number=None, page_size=None, data=None) -> dict:
                    """
                    GET /v1/person-onboardings/identifiers
                    Query params: page_number (optional), page_size (optional)
                    """
                    url = service.BASE_PATH + '/v1/person-onboardings/identifiers'
                    query_params = {
                        'page_number': page_number,
                        'page_size': page_size,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

    class test_support:
        class integration_events:
            @staticmethod
            async def get_get_all_integration_events(client, max_amount_of_results=None, data=None) -> dict:
                """
                GET /test-support/integration-events
                Summary: Get all integration events
                Query params: maxAmountOfResults (optional)
                """
                url = service.BASE_PATH + '/test-support/integration-events'
                query_params = {
                    'maxAmountOfResults': max_amount_of_results,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /test-support/integration-events
                """
                url = service.BASE_PATH + '/test-support/integration-events'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )

        class vacation_certificates:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/vacation-certificates
                """
                url = service.BASE_PATH + '/test-support/vacation-certificates'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_ess_reference:
                @staticmethod
                async def get(client, ess_reference, data=None) -> dict:
                    """
                    GET /test-support/vacation-certificates/{essReference}
                    Path params: essReference (required)
                    """
                    path_params = {
                        'essReference': ess_reference,
                    }
                    url = (service.BASE_PATH + '/test-support/vacation-certificates/{essReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class structural_employee_agreements:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/structural-employee-agreements
                """
                url = service.BASE_PATH + '/test-support/structural-employee-agreements'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_ess_reference:
                @staticmethod
                async def get(client, ess_reference, data=None) -> dict:
                    """
                    GET /test-support/structural-employee-agreements/{essReference}
                    Path params: essReference (required)
                    """
                    path_params = {
                        'essReference': ess_reference,
                    }
                    url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class transferred_wages_and_performances:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/transferred-wages-and-performances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/transferred-wages-and-performances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class transferred_social_risk_worker_records:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/transferred-social-risk-worker-records
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/transferred-social-risk-worker-records').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class transferred_social_risk_declarations:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/transferred-social-risk-declarations
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/transferred-social-risk-declarations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class target_group_deductions:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/target-group-deductions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/target-group-deductions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class remunerated_with_variable_wages:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/remunerated-with-variable-wages
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/remunerated-with-variable-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class reimbursements:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/reimbursements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class paid_expenses:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/paid-expenses
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class non_recurrent_result_related_bonuses:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/non-recurrent-result-related-bonuses
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/non-recurrent-result-related-bonuses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class mobility_budgets:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/mobility-budgets
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/mobility-budgets').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class mobility_allowances:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/mobility-allowances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/mobility-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class imposed_wage_advances:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/imposed-wage-advances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/imposed-gross-wage-elements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class id:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/id
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/id').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class flexible_reward_plan:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/flexible-reward-plan
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/flexible-reward-plan').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class fiscal_exemptions_scientific_research:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/fiscal-exemptions-scientific-research
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/fiscal-exemptions-scientific-research').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class financial_products:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/financial-products
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/financial-products').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class financial_allocation_rules:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/financial-allocation-rules
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class fictitious_seniority_dates:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/fictitious-seniority-dates
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/fictitious-seniority-dates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class company_cars:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/company-cars
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/company-cars').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class commutes:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/commutes
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class calendar:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/calendar
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class bicycle_allowances:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/bicycle-allowances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class basic_wages:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/basic-wages
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/basic-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class activation_allowance:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/activation-allowance
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/activation-allowance').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class accounting_divisions:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/structural-employee-agreements/{essReference}/accounting-divisions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/structural-employee-agreements/{essReference}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class fictitious_seniority_dates:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/structural-employee-agreements/fictitious-seniority-dates
                    """
                    url = service.BASE_PATH + '/test-support/structural-employee-agreements/fictitious-seniority-dates'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class company_cars:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/structural-employee-agreements/company-cars
                    """
                    url = service.BASE_PATH + '/test-support/structural-employee-agreements/company-cars'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class accounting_divisions:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/structural-employee-agreements/accounting-divisions
                    """
                    url = service.BASE_PATH + '/test-support/structural-employee-agreements/accounting-divisions'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class public_events:
            @staticmethod
            async def get(client, topic=None, max_amount_of_results=None, data=None) -> dict:
                """
                GET /test-support/public-events
                Query params: topic (optional), maxAmountOfResults (optional)
                """
                url = service.BASE_PATH + '/test-support/public-events'
                query_params = {
                    'topic': topic,
                    'maxAmountOfResults': max_amount_of_results,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class payload:
                @staticmethod
                async def get(client, topic=None, max_amount_of_results=None, data=None) -> dict:
                    """
                    GET /test-support/public-events/payload
                    Query params: topic (optional), maxAmountOfResults (optional)
                    """
                    url = service.BASE_PATH + '/test-support/public-events/payload'
                    query_params = {
                        'topic': topic,
                        'maxAmountOfResults': max_amount_of_results,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class persons:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/persons
                """
                url = service.BASE_PATH + '/test-support/persons'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_ess_reference:
                @staticmethod
                async def get(client, ess_reference, data=None) -> dict:
                    """
                    GET /test-support/persons/{essReference}
                    Path params: essReference (required)
                    """
                    path_params = {
                        'essReference': ess_reference,
                    }
                    url = (service.BASE_PATH + '/test-support/persons/{essReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class vacation_certificates:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/persons/{essReference}/vacation-certificates
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/persons/{essReference}/vacation-certificates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                    class by_vacation_certificate_ess_reference:
                        @staticmethod
                        async def get(client, ess_reference, vacation_certificate_ess_reference, data=None) -> dict:
                            """
                            GET /test-support/persons/{essReference}/vacation-certificates/{vacationCertificateEssReference}
                            Path params: essReference (required), vacationCertificateEssReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                                'vacationCertificateEssReference': vacation_certificate_ess_reference,
                            }
                            url = (service.BASE_PATH + '/test-support/persons/{essReference}/vacation-certificates/{vacationCertificateEssReference}').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

                class transferred_person_social_risk_declarations:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/persons/{essReference}/transferred-person-social-risk-declarations
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/persons/{essReference}/transferred-person-social-risk-declarations').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class transferred_legal_vacation_force_majeures_from_certificates:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/persons/{essReference}/transferred-legal-vacation-force-majeures-from-certificates
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/persons/{essReference}/transferred-legal-vacation-force-majeures-from-certificates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class progressive_work_resumption_permissions:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/persons/{essReference}/progressive-work-resumption-permissions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/persons/{essReference}/progressive-work-resumption-permissions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class involuntary_part_times:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/persons/{essReference}/involuntary-part-times
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/persons/{essReference}/involuntary-part-times').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class id:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/persons/{essReference}/id
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/persons/{essReference}/id').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class fiscal_volunteerisms:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/persons/{essReference}/fiscal-volunteerisms
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/persons/{essReference}/fiscal-volunteerisms').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class belgian_regions:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/persons/{essReference}/belgian-regions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/persons/{essReference}/belgian-regions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class involuntary_part_times:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/persons/involuntary-part-times
                    """
                    url = service.BASE_PATH + '/test-support/persons/involuntary-part-times'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class fiscal_volunteerisms:
                @staticmethod
                async def get(client, data=None) -> dict:
                    """
                    GET /test-support/persons/fiscal-volunteerisms
                    """
                    url = service.BASE_PATH + '/test-support/persons/fiscal-volunteerisms'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class occasional_employee_agreements:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/occasional-employee-agreements
                """
                url = service.BASE_PATH + '/test-support/occasional-employee-agreements'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_ess_reference:
                @staticmethod
                async def get(client, ess_reference, data=None) -> dict:
                    """
                    GET /test-support/occasional-employee-agreements/{essReference}
                    Path params: essReference (required)
                    """
                    path_params = {
                        'essReference': ess_reference,
                    }
                    url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class remunerated_with_variable_wages:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/remunerated-with-variable-wages
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/remunerated-with-variable-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class reimbursements:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/reimbursements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class paid_expenses:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/paid-expenses
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class non_recurrent_result_related_bonuses:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/non-recurrent-result-related-bonuses
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/non-recurrent-result-related-bonuses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class mobility_allowances:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/mobility-allowances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/mobility-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class imposed_wage_advances:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/imposed-wage-advances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/imposed-gross-wage-elements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class id:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/id
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/id').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class fiscal_exemptions_scientific_research:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/fiscal-exemptions-scientific-research
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/fiscal-exemptions-scientific-research').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class financial_products:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/financial-products
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/financial-products').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class financial_allocation_rules:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/financial-allocation-rules
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class fictitious_seniority_dates:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/fictitious-seniority-dates
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/fictitious-seniority-dates').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class company_cars:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/company-cars
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/company-cars').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class commutes:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/commutes
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class calendar:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/calendar
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class bicycle_allowances:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/bicycle-allowances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class basic_wages:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/basic-wages
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/basic-wages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class accounting_divisions:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/occasional-employee-agreements/{essReference}/accounting-divisions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/occasional-employee-agreements/{essReference}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class managing_director_agreements:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/managing-director-agreements
                """
                url = service.BASE_PATH + '/test-support/managing-director-agreements'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_ess_reference:
                @staticmethod
                async def get(client, ess_reference, data=None) -> dict:
                    """
                    GET /test-support/managing-director-agreements/{essReference}
                    Path params: essReference (required)
                    """
                    path_params = {
                        'essReference': ess_reference,
                    }
                    url = (service.BASE_PATH + '/test-support/managing-director-agreements/{essReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class reimbursements:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/managing-director-agreements/{essReference}/reimbursements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/managing-director-agreements/{essReference}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class paid_expenses:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/managing-director-agreements/{essReference}/paid-expenses
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/managing-director-agreements/{essReference}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class imposed_wage_advances:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/managing-director-agreements/{essReference}/imposed-wage-advances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/managing-director-agreements/{essReference}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class imposed_tax_withholdings:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/managing-director-agreements/{essReference}/imposed-tax-withholdings
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/managing-director-agreements/{essReference}/imposed-tax-withholdings').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class imposed_net_amounts:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/managing-director-agreements/{essReference}/imposed-net-amounts
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/managing-director-agreements/{essReference}/imposed-net-amounts').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/managing-director-agreements/{essReference}/imposed-gross-wage-elements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/managing-director-agreements/{essReference}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class id:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/managing-director-agreements/{essReference}/id
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/managing-director-agreements/{essReference}/id').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class financial_products:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/managing-director-agreements/{essReference}/financial-products
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/managing-director-agreements/{essReference}/financial-products').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class financial_allocation_rules:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/managing-director-agreements/{essReference}/financial-allocation-rules
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/managing-director-agreements/{essReference}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class company_cars:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/managing-director-agreements/{essReference}/company-cars
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/managing-director-agreements/{essReference}/company-cars').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class accounting_divisions:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/managing-director-agreements/{essReference}/accounting-divisions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/managing-director-agreements/{essReference}/accounting-divisions').format(**path_params)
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

        class individual_vocational_training_agreements:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/individual-vocational-training-agreements
                """
                url = service.BASE_PATH + '/test-support/individual-vocational-training-agreements'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_ess_reference:
                @staticmethod
                async def get(client, ess_reference, data=None) -> dict:
                    """
                    GET /test-support/individual-vocational-training-agreements/{essReference}
                    Path params: essReference (required)
                    """
                    path_params = {
                        'essReference': ess_reference,
                    }
                    url = (service.BASE_PATH + '/test-support/individual-vocational-training-agreements/{essReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class reimbursements:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/individual-vocational-training-agreements/{essReference}/reimbursements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/individual-vocational-training-agreements/{essReference}/reimbursements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class paid_expenses:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/individual-vocational-training-agreements/{essReference}/paid-expenses
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/individual-vocational-training-agreements/{essReference}/paid-expenses').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class imposed_wage_advances:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/individual-vocational-training-agreements/{essReference}/imposed-wage-advances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/individual-vocational-training-agreements/{essReference}/imposed-wage-advances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class imposed_gross_wage_elements:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/individual-vocational-training-agreements/{essReference}/imposed-gross-wage-elements
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/individual-vocational-training-agreements/{essReference}/imposed-gross-wage-elements').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class id:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/individual-vocational-training-agreements/{essReference}/id
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/individual-vocational-training-agreements/{essReference}/id').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class financial_allocation_rules:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/individual-vocational-training-agreements/{essReference}/financial-allocation-rules
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/individual-vocational-training-agreements/{essReference}/financial-allocation-rules').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class commutes:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/individual-vocational-training-agreements/{essReference}/commutes
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/individual-vocational-training-agreements/{essReference}/commutes').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class calendar:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/individual-vocational-training-agreements/{essReference}/calendar
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/individual-vocational-training-agreements/{essReference}/calendar').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class bicycle_allowances:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/individual-vocational-training-agreements/{essReference}/bicycle-allowances
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/individual-vocational-training-agreements/{essReference}/bicycle-allowances').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class accounting_divisions:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/individual-vocational-training-agreements/{essReference}/accounting-divisions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/individual-vocational-training-agreements/{essReference}/accounting-divisions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class debt_files:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/debt-files
                """
                url = service.BASE_PATH + '/test-support/debt-files'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_ess_reference:
                @staticmethod
                async def get(client, ess_reference, data=None) -> dict:
                    """
                    GET /test-support/debt-files/{essReference}
                    Path params: essReference (required)
                    """
                    path_params = {
                        'essReference': ess_reference,
                    }
                    url = (service.BASE_PATH + '/test-support/debt-files/{essReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class id:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/debt-files/{essReference}/id
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/debt-files/{essReference}/id').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class debts:
                class by_ess_reference:
                    class id:
                        @staticmethod
                        async def get(client, ess_reference, data=None) -> dict:
                            """
                            GET /test-support/debt-files/debts/{essReference}/id
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/test-support/debt-files/debts/{essReference}/id').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

            class collective_debt_settlements:
                class by_ess_reference:
                    class id:
                        @staticmethod
                        async def get(client, ess_reference, data=None) -> dict:
                            """
                            GET /test-support/debt-files/collective-debt-settlements/{essReference}/id
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/test-support/debt-files/collective-debt-settlements/{essReference}/id').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

        class contracts:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/contracts
                """
                url = service.BASE_PATH + '/test-support/contracts'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_ess_reference:
                @staticmethod
                async def get(client, ess_reference, data=None) -> dict:
                    """
                    GET /test-support/contracts/{essReference}
                    Path params: essReference (required)
                    """
                    path_params = {
                        'essReference': ess_reference,
                    }
                    url = (service.BASE_PATH + '/test-support/contracts/{essReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class id:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/contracts/{essReference}/id
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/contracts/{essReference}/id').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class service_groups:
                class by_ess_reference:
                    class id:
                        @staticmethod
                        async def get(client, ess_reference, data=None) -> dict:
                            """
                            GET /test-support/contracts/service-groups/{essReference}/id
                            Path params: essReference (required)
                            """
                            path_params = {
                                'essReference': ess_reference,
                            }
                            url = (service.BASE_PATH + '/test-support/contracts/service-groups/{essReference}/id').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

        class companycars:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/companycars
                """
                url = service.BASE_PATH + '/test-support/companycars'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_ess_reference:
                class id:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/companycars/{essReference}/id
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/companycars/{essReference}/id').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class company_onboardings:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/company-onboardings
                """
                url = service.BASE_PATH + '/test-support/company-onboardings'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_company_ess_reference:
                class id:
                    @staticmethod
                    async def get(client, company_ess_reference, data=None) -> dict:
                        """
                        GET /test-support/company-onboardings/{companyEssReference}/id
                        Path params: companyEssReference (required)
                        """
                        path_params = {
                            'companyEssReference': company_ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/company-onboardings/{companyEssReference}/id').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class person_onboardings:
                class by_person_ess_reference:
                    class id:
                        @staticmethod
                        async def get(client, person_ess_reference, data=None) -> dict:
                            """
                            GET /test-support/company-onboardings/personOnboardings/{personEssReference}/id
                            Path params: personEssReference (required)
                            """
                            path_params = {
                                'personEssReference': person_ess_reference,
                            }
                            url = (service.BASE_PATH + '/test-support/company-onboardings/personOnboardings/{personEssReference}/id').format(**path_params)
                            query_params = None
                            return await client.request(
                                'GET', url, json=data, params=query_params,
                            )

        class companies:
            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /test-support/companies
                """
                url = service.BASE_PATH + '/test-support/companies'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class by_ess_reference:
                @staticmethod
                async def get(client, ess_reference, data=None) -> dict:
                    """
                    GET /test-support/companies/{essReference}
                    Path params: essReference (required)
                    """
                    path_params = {
                        'essReference': ess_reference,
                    }
                    url = (service.BASE_PATH + '/test-support/companies/{essReference}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                class transferred_employer_target_group_deductions:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/companies/{essReference}/transferred-employer-target-group-deductions
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/companies/{essReference}/transferred-employer-target-group-deductions').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class social_security:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/companies/{essReference}/social-security
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/companies/{essReference}/social-security').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

                class id:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/companies/{essReference}/id
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/companies/{essReference}/id').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        class agreements:
            class by_ess_reference:
                class id:
                    @staticmethod
                    async def get(client, ess_reference, data=None) -> dict:
                        """
                        GET /test-support/agreements/{essReference}/id
                        Path params: essReference (required)
                        """
                        path_params = {
                            'essReference': ess_reference,
                        }
                        url = (service.BASE_PATH + '/test-support/agreements/{essReference}/id').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )
