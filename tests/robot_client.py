from resources.api.client import AsyncClient
from resources.api.mock_client import MockAsyncClient
from resources.config.loader import ConfigLoader


async def init_client(env:str, use_mock:bool) -> AsyncClient | MockAsyncClient:
    if use_mock:
        return MockAsyncClient()
    else:
        config = ConfigLoader().load(env)
        c = AsyncClient(
            base_url=config["base_url"],
            token_url=config["token_url"],
            username=config["username"],
            password=config["password"],
            client_id=config["client_id"],
            client_secret=config["client_secret"],
            base_delay=config.get("base_delay", 0.5),
        )

        await c.auth.get_token()

        c.client.headers.update({"Accept-Language": "EN"})
        return c
    
async def random_car_reference() -> str:
    import secrets
    return f"wtst{secrets.token_hex(2)}-car1"