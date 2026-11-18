import asyncio
import time
from datetime import datetime

import httpx
from resources.config.loader import ConfigLoader

class SftpGoError(Exception):
    """Raised for connection, authentication or API errors."""

class SftpGoClient:
    def __init__(
        self,
        base_url: str,
        username: str,
        password: str,
        timeout: float = 10.0,
        verify=True
    ):
        self._username = username
        self._password = password
        self._token: str | None = None
        self._client = httpx.AsyncClient(
            base_url=base_url.rstrip("/"), timeout=timeout, verify=verify
        )

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        await self.aclose()

    async def aclose(self):
        """
        helper for closing
        """
        await self._client.aclose()

    @classmethod
    def from_config(cls, env: str) -> "SftpGoClient":
        """
        Load the correct config
        """
        sftp = ConfigLoader().load(env)["sftp"]          # placeholder keys
        return cls(f"https://{sftp['host']}", sftp["username"], sftp["password"])

    async def _send(self, method: str, url: str, **kwargs) -> httpx.Response:
        try:
            return await self._client.request(method, url, **kwargs)
        except httpx.RequestError as e:
            raise SftpGoError(f"Cannot reach {self._client.base_url}{url}: {e!r}") from e

    async def _authenticate(self) -> None:
        r = await self._send("GET", "/api/v2/user/token",
            auth=(self._username, self._password))
        if r.status_code != 200:
            raise SftpGoError(f"Authentication failed ({r.status_code}): {r.text}")
        self._token = r.json()["access_token"]

    async def _authed(self, method: str, url: str, **kwargs) -> httpx.Response:
        if self._token is None:
            await self._authenticate()
        headers = lambda: {"Authorization": f"Bearer {self._token}"}
        r = await self._send(method, url, headers=headers(), **kwargs)
        if r.status_code == 401:  # token expired: re-authenticate once
            await self._authenticate()
            r = await self._send(method, url, headers=headers(), **kwargs)
        if r.is_error:
            raise SftpGoError(f"{method} {url} failed ({r.status_code}): {r.text}")
        return r

    async def list_folder(self, folder: str) -> list[dict]:
        """
        List folder
        """
        r = await self._authed("GET", "/api/v2/user/dirs", params={"path": folder})
        return r.json() or []

    async def wait_for_files(
        self,
        folder: str,
        expected: list[str] | None = None,
        timeout: float = 60,
        interval: float = 5,
        filename_contains: str | None = None,
    ) -> list[str]:
        """Poll until all expected files exist (or any file, if expected is None).
        Connection/auth errors fail immediately; only 'files not there yet' retries."""
        deadline = time.monotonic() + timeout
        names: list[str] = []
        while True:
            names = [e["name"] for e in await self.list_folder(folder)]
            matching_names = [
                name for name in names
                if filename_contains is None or filename_contains in name
            ]
            if (not expected and matching_names) or (
                expected and set(expected) <= set(matching_names)
            ):
                return matching_names
            if time.monotonic() >= deadline:
                missing_description = expected or (
                    f"a filename containing '{filename_contains}'"
                    if filename_contains
                    else "any files"
                )
                raise AssertionError(
                    f"Folder '{folder}' did not contain {missing_description} "
                    f"within {timeout}s. Found: {names}"
                )
            await asyncio.sleep(interval)

def _folder_for(application: str, env: str) -> str:
    folders = ConfigLoader().load(env)["sftp"]["directories"]  # placeholder
    try:
        return folders[application]
    except KeyError:
        raise ValueError(
            f"No SFTP folder configured for application '{application}' "
            f"in env '{env}'. Known: {sorted(folders)}"
        ) from None


async def check_sftp_folder_contains_files(
    application:str,
    env:str,
    expected_files=None,
    timeout=60,
    interval=5,
    filter_current_date=False,
):
    """
    Helper for checking the sftp folder contains files
    """
    folder = _folder_for(application, env)
    filename_contains = datetime.now().strftime("%Y%m%d") if filter_current_date else None
    async with SftpGoClient.from_config(env) as client:
        return await client.wait_for_files(
            folder,
            expected_files,
            float(timeout),
            float(interval),
            filename_contains=filename_contains,
        )
