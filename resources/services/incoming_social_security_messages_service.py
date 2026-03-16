class service:
    BASE_PATH = '/incoming-social-security-messages-service'
    class test_support:
        class nsso_messages:
            @staticmethod
            async def post(client, data=None) -> dict:
                """
                POST /test-support/nsso-messages
                """
                url = service.BASE_PATH + '/test-support/nsso-messages'
                query_params = None
                return await client.request(
                    'POST', url, json=data, params=query_params,
                )
                # Example request body:
                # {
                #     "fileName": "string",
                #     "origin": "string",
                #     "lastModified": "string"
                # }

            class by_id:
                class change_external_delete_status:
                    class by_status:
                        @staticmethod
                        async def patch(client, id, status, data=None) -> dict:
                            """
                            PATCH /test-support/nsso-messages/{id}/change-external-delete-status/{status}
                            Path params: id (required), status (required)
                            """
                            path_params = {
                                'id': id,
                                'status': status,
                            }
                            url = (service.BASE_PATH + '/test-support/nsso-messages/{id}/change-external-delete-status/{status}').format(**path_params)
                            query_params = None
                            return await client.request(
                                'PATCH', url, json=data, params=query_params,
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

    class v1:
        class nsso_message:
            @staticmethod
            async def get(client, start_date=None, end_date=None, status=None, origin=None, file_name=None, data=None) -> dict:
                """
                GET /v1/nsso-message
                Query params: startDate (optional), endDate (optional), status (optional), origin (optional), fileName (optional)
                """
                url = service.BASE_PATH + '/v1/nsso-message'
                query_params = {
                    'startDate': start_date,
                    'endDate': end_date,
                    'status': status,
                    'origin': origin,
                    'fileName': file_name,
                }
                # Remove optional query params with None
                query_params = {k: v for k, v in query_params.items() if v is not None} or None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )

            class sftp:
                class by_sftp_source:
                    @staticmethod
                    async def get(client, sftp_source, data=None) -> dict:
                        """
                        GET /v1/nsso-message/sftp/{sftpSource}
                        Path params: sftpSource (required)
                        """
                        path_params = {
                            'sftpSource': sftp_source,
                        }
                        url = (service.BASE_PATH + '/v1/nsso-message/sftp/{sftpSource}').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

            class by_incoming_origin:
                @staticmethod
                async def delete(client, incoming_origin, data=None) -> dict:
                    """
                    DELETE /v1/nsso-message/{incomingOrigin}
                    Path params: incomingOrigin (required)
                    """
                    path_params = {
                        'incomingOrigin': incoming_origin,
                    }
                    url = (service.BASE_PATH + '/v1/nsso-message/{incomingOrigin}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'DELETE', url, json=data, params=query_params,
                    )
