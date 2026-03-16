class service:
    BASE_PATH = '/fas-pulsar-integration-event-consumer-component'
    class bypassmessage:
        class message_keys:
            class by_message_key:
                class resume:
                    @staticmethod
                    async def post(client, message_key, data=None) -> dict:
                        """
                        POST /bypassmessage/message-keys/{messageKey}/resume
                        Path params: messageKey (required)
                        """
                        path_params = {
                            'messageKey': message_key,
                        }
                        url = (service.BASE_PATH + '/bypassmessage/message-keys/{messageKey}/resume').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

                @staticmethod
                async def get(client, message_key, data=None) -> dict:
                    """
                    GET /bypassmessage/message-keys/{messageKey}
                    Path params: messageKey (required)
                    """
                    path_params = {
                        'messageKey': message_key,
                    }
                    url = (service.BASE_PATH + '/bypassmessage/message-keys/{messageKey}').format(**path_params)
                    query_params = None
                    return await client.request(
                        'GET', url, json=data, params=query_params,
                    )

            @staticmethod
            async def get(client, data=None) -> dict:
                """
                GET /bypassmessage/message-keys
                """
                url = service.BASE_PATH + '/bypassmessage/message-keys'
                query_params = None
                return await client.request(
                    'GET', url, json=data, params=query_params,
                )
