class service:
    BASE_PATH = '/employer-social-security-integration-event-publishing-component'
    class test_support:
        class performance_bulk:
            class finalize:
                @staticmethod
                async def put_start_finalization(client, data=None) -> dict:
                    """
                    PUT /test-support/performance-bulk/finalize
                    Summary: Start finalization
                    """
                    url = service.BASE_PATH + '/test-support/performance-bulk/finalize'
                    query_params = None
                    return await client.request(
                        'PUT', url, json=data, params=query_params,
                    )

            class start:
                @staticmethod
                async def post_start_bulk(client, data=None) -> dict:
                    """
                    POST /test-support/performance-bulk/start
                    Summary: Start bulk
                    """
                    url = service.BASE_PATH + '/test-support/performance-bulk/start'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )

            class set_up:
                @staticmethod
                async def post_set_up_bulk(client, data=None) -> dict:
                    """
                    POST /test-support/performance-bulk/set-up
                    Summary: Set-up bulk
                    """
                    url = service.BASE_PATH + '/test-support/performance-bulk/set-up'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # {
                    #     "employers": 0,
                    #     "employeesPerEmployer": 0,
                    #     "employmentsPerEmployee": 0,
                    #     "numberOfCompanyPoolCarsPerEmployer": 0,
                    #     "numberOfCompanyNonPoolCarsPerEmployer": 0,
                    #     "firstWagePeriodStartDate": "string",
                    #     "wagePeriodsToCalculate": 0,
                    #     "wageCalculationsPerWagePeriod": 0
                    # }

        class integration_event:
            @staticmethod
            async def get(client, event_type, max_amount_of_results=None, data=None) -> dict:
                """
                GET /test-support/integration-event
                Query params: eventType (required), maxAmountOfResults (optional)
                """
                url = service.BASE_PATH + '/test-support/integration-event'
                query_params = {
                    'eventType': event_type,
                    'maxAmountOfResults': max_amount_of_results,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if event_type is None:
                    raise ValueError('Query parameter "eventType" is required')
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class internal_checks_performed_events:
                @staticmethod
                async def get(client, employee_id, quarter, data=None) -> dict:
                    """
                    GET /test-support/integration-event/internal-checks-performed-events
                    Query params: employeeId (required), quarter (required)
                    """
                    url = service.BASE_PATH + '/test-support/integration-event/internal-checks-performed-events'
                    query_params = {
                        'employeeId': employee_id,
                        'quarter': quarter,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if employee_id is None:
                        raise ValueError('Query parameter "employeeId" is required')
                    if quarter is None:
                        raise ValueError('Query parameter "quarter" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class employer_social_security_calculated_for_employee_event:
                @staticmethod
                async def get(client, wage_calculation_id, data=None) -> dict:
                    """
                    GET /test-support/integration-event/employer-social-security-calculated-for-employee-event
                    Query params: wageCalculationId (required)
                    """
                    url = service.BASE_PATH + '/test-support/integration-event/employer-social-security-calculated-for-employee-event'
                    query_params = {
                        'wageCalculationId': wage_calculation_id,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if wage_calculation_id is None:
                        raise ValueError('Query parameter "wageCalculationId" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class database_access:
            class tables:
                @staticmethod
                async def get_get_all_table_names_from_database(client, data=None) -> dict:
                    """
                    GET /test-support/database-access/tables
                    Summary: Get all table names from database
                    """
                    url = service.BASE_PATH + '/test-support/database-access/tables'
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            class table:
                @staticmethod
                async def get_get_all_data_from_specified_table(client, table_name, data=None) -> dict:
                    """
                    GET /test-support/database-access/table
                    Summary: Get all data from specified table
                    Query params: tableName (required)
                    """
                    url = service.BASE_PATH + '/test-support/database-access/table'
                    query_params = {
                        'tableName': table_name,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if table_name is None:
                        raise ValueError('Query parameter "tableName" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )
