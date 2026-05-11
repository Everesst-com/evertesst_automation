import asyncio
import logging
import json
from types import SimpleNamespace
from fnmatch import fnmatch
from .response_wrapper import ResponseWrapper

logger = logging.getLogger(__name__)


class MockAuthManager:
    """Stub AuthManager that always returns a fake token."""

    def __init__(self, token: str = "mock-token"):
        self._token = token

    async def get_token(self):
        return self._token


class MockAsyncClient:
    """Lightweight mock for AsyncClient with wildcard URL support."""

    def __init__(self, base_url: str = "https://mock.api", token: str = "mock-token"):
        self.base_url = base_url.rstrip("/")
        self.auth = MockAuthManager(token)
        self._responses = []  # store tuples: (method, url_pattern, response)
        self._calls = []  # store call history

    def add_response(
        self,
        method: str,
        url_pattern: str,
        *,
        status: int = 200,
        body=None,
        headers=None,
    ):
        """
        Register or replace a fake response.
        Supports wildcard patterns in the URL, e.g., "/users/*".
        If the same (method, url_pattern) is added again, the latest one wins.
        """
        headers = headers or {}
        full_pattern = f"{self.base_url}/{url_pattern.lstrip('/')}"
        response = ResponseWrapper(
            status=status,
            headers=headers,
            body=body,
            raw=str(body),
        )

        # Remove any previous response for same method + pattern
        before = len(self._responses)
        self._responses = [
            (m, p, r)
            for (m, p, r) in self._responses
            if not (m == method.upper() and p == full_pattern)
        ]
        after = len(self._responses)
        if before != after:
            logger.debug(
                "Updated existing response for %s %s",
                method.upper(),
                full_pattern,
            )

        # Add the new one
        self._responses.append((method.upper(), full_pattern, response))
        logger.debug(
            "Added response for %s %s -> %s",
            method.upper(),
            full_pattern,
            body,
        )

    async def request(self, method: str, url: str, **kwargs):
        """Request"""
        method = method.upper()
        full_url = (
            url if url.startswith("http") else f"{self.base_url}/{url.lstrip('/')}"
        )
        self._calls.append(SimpleNamespace(method=method, url=full_url, kwargs=kwargs))

        # Log the request info for debugging
        body = kwargs.get("json") or kwargs.get("data") or None
        if isinstance(body, (dict, list)):
            body_str = json.dumps(body, indent=2)
        else:
            body_str = str(body) if body is not None else None

        logger.debug(
            "%s %s | headers=%s | body=%s",
            method,
            full_url,
            kwargs.get("headers"),
            body_str,
        )

        await asyncio.sleep(0)  # simulate async behavior

        # Find first matching response by wildcard pattern
        for registered_method, pattern, resp in self._responses:
            if method == registered_method and fnmatch(full_url, pattern):
                logger.debug(
                    "Matched pattern %s for %s -> %s",
                    pattern,
                    full_url,
                    resp.body,
                )
                return resp

        # Default fallback if no match
        logger.debug(
            "No registered response for %s %s — returning default",
            method,
            full_url,
        )
        return ResponseWrapper(
            status=200,
            headers={"Content-Type": "application/json"},
            body={"mock": True, "method": method, "url": full_url},
            raw='{"mock": true}',
        )

    # Convenience methods (mirror AsyncClient)
    async def get(self, url, **kwargs):
        """mock get"""
        return await self.request("GET", url, **kwargs)

    async def post(self, url, **kwargs):
        """mock post"""
        return await self.request("POST", url, **kwargs)

    async def put(self, url, **kwargs):
        """mock put"""
        return await self.request("PUT", url, **kwargs)

    async def delete(self, url, **kwargs):
        """mock delete"""
        return await self.request("DELETE", url, **kwargs)

    async def patch(self, url, **kwargs):
        """mock patch"""
        return await self.request("PATCH", url, **kwargs)

    async def close(self):
        """mock close"""
        logger.debug("Mock client closed")

    def get_calls(self):
        """Return a list of recorded calls for assertions."""
        return list(self._calls)
