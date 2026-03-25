class service:
    BASE_PATH = '/payment-file-service'
    class test_support:
        class events:
            class publish:
                @staticmethod
                async def post(client, data=None) -> dict:
                    """
                    POST /test-support/events/publish
                    """
                    url = service.BASE_PATH + '/test-support/events/publish'
                    query_params = None
                    return await client.request(
                        'POST', url, json=data, params=query_params,
                    )
                    # Example request body:
                    # "string"

        class sftp:
            class by_filename:
                @staticmethod
                async def get(client, filename, directory, data=None) -> dict:
                    """
                    GET /test-support/sftp/{filename}
                    Path params: filename (required)
                    Query params: directory (required)
                    """
                    path_params = {
                        'filename': filename,
                    }
                    url = (service.BASE_PATH + '/test-support/sftp/{filename}').format(**path_params)
                    query_params = {
                        'directory': directory,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if directory is None:
                        raise ValueError('Query parameter "directory" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

                @staticmethod
                async def delete(client, filename, directory, data=None) -> dict:
                    """
                    DELETE /test-support/sftp/{filename}
                    Path params: filename (required)
                    Query params: directory (required)
                    """
                    path_params = {
                        'filename': filename,
                    }
                    url = (service.BASE_PATH + '/test-support/sftp/{filename}').format(**path_params)
                    query_params = {
                        'directory': directory,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if directory is None:
                        raise ValueError('Query parameter "directory" is required')
                    return await client.request(
                        'DELETE', url, json=data, params=query_params,
                    )

            class get_file_names:
                @staticmethod
                async def get(client, directory, data=None) -> dict:
                    """
                    GET /test-support/sftp/get-file-names
                    Query params: directory (required)
                    """
                    url = service.BASE_PATH + '/test-support/sftp/get-file-names'
                    query_params = {
                        'directory': directory,
                    }
                    # Remove optional query params with None
                    query_params = {k: v for k, v in query_params.items() if v is not None} or None
                    if directory is None:
                        raise ValueError('Query parameter "directory" is required')
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

        class payment_file:
            @staticmethod
            async def get(client, company_ess_reference, data=None) -> dict:
                """
                GET /test-support/payment-file
                Query params: companyEssReference (required)
                """
                url = service.BASE_PATH + '/test-support/payment-file'
                query_params = {
                    'companyEssReference': company_ess_reference,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                if company_ess_reference is None:
                    raise ValueError('Query parameter "companyEssReference" is required')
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
