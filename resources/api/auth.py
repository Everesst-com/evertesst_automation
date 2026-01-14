import asyncio
import time
import logging
import httpx

logger = logging.getLogger(__name__)


class AuthManager:
    def __init__(
        self,
        client: httpx.AsyncClient,
        token_url,
        username,
        password,
        client_id,
        client_secret,
    ):
        self.client = client
        self.token_url = token_url
        self.username = username
        self.password = password
        self.client_id = client_id
        self.client_secret = client_secret

        self._token: str | None = None
        self._expiry: float = 0
        self._lock = asyncio.Lock()

    async def get_token(self) -> str:
        """Return cached token if valid, otherwise fetch a new one."""
        async with self._lock:
            now = time.time()
            if self._token and now < self._expiry - 10:
                logger.debug(
                    "Using cached token, expires in %.0f seconds", self._expiry - now
                )
                return self._token

            logger.info("Fetching new access token from %s", self.token_url)
            payload = {
                "grant_type": "password",
                "username": self.username,
                "password": self.password,
                "client_id": self.client_id,
                "client_secret": self.client_secret,
            }
            resp = await self.client.post(self.token_url, data=payload)
            resp.raise_for_status()
            data = resp.json()
            self._token = data["access_token"]
            self._expiry = now + data.get("expires_in", 3600)
            logger.info(
                "Obtained new token, expires in %.0f seconds",
                data.get("expires_in", 3600),
            )
            return self._token
