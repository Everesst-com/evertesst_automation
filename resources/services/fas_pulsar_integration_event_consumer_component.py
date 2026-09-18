class service:
    BASE_PATH = '/fas-pulsar-integration-event-consumer-component'
    class blockedmessagestream:
        class by_topic:
            class by_message_key:
                class resume:
                    @staticmethod
                    async def post(client, topic, message_key, data=None) -> dict:
                        """
                        POST /blockedmessagestream/{topic}/{messageKey}/resume
                        Path params: topic (required), messageKey (required)
                        """
                        path_params = {
                            'topic': topic,
                            'messageKey': message_key,
                        }
                        url = (service.BASE_PATH + '/blockedmessagestream/{topic}/{messageKey}/resume').format(**path_params)
                        query_params = None
                        return await client.request(
                            'POST', url, json=data, params=query_params,
                        )

                class messages:
                    @staticmethod
                    async def get(client, topic, message_key, data=None) -> dict:
                        """
                        GET /blockedmessagestream/{topic}/{messageKey}/messages
                        Path params: topic (required), messageKey (required)
                        """
                        path_params = {
                            'topic': topic,
                            'messageKey': message_key,
                        }
                        url = (service.BASE_PATH + '/blockedmessagestream/{topic}/{messageKey}/messages').format(**path_params)
                        query_params = None
                        return await client.request(
                            'GET', url, json=data, params=query_params,
                        )

        @staticmethod
        async def get(client, data=None) -> dict:
            """
            GET /blockedmessagestream
            """
            url = service.BASE_PATH + '/blockedmessagestream'
            query_params = None
            return await client.request(
                'GET', url, json=data, params=query_params,
            )
