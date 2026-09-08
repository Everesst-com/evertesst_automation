import logging
import asyncio
import time
import re
import json
from collections import defaultdict
import httpx
from resources.api.auth import AuthManager
from resources.api.response_wrapper import ResponseWrapper

logger = logging.getLogger(__name__)
endpoint_hits = defaultdict(lambda: {"count": 0, "status": []})

class AsyncClient:
    def __init__(
        self,
        base_url,
        token_url,
        username,
        password,
        client_id,
        client_secret,
        base_delay=0,
        ess_correlation_id:str|None = None
    ):
        self.base_url = base_url
        self.base_delay = base_delay
        self.client = httpx.AsyncClient(base_url=base_url, timeout=10.0)
        self.ess_correlation_id = ess_correlation_id
        self.auth = AuthManager(
            client=self.client,
            token_url=token_url,
            username=username,
            password=password,
            client_id=client_id,
            client_secret=client_secret,
        )

    def normalize_url(self, url):
        """
        This function will replace the references
        """
        DYNAMIC_SEGMENT_PATTERN = re.compile(
            r'(?<=/)' # preceded by /
            r'('
            r'(?:CONT-)?[a-z0-9]{0,4}tst(?:-)?[a-z0-9]+(?:-0)?(?:-car1)?'
            r'|(?:CONT-)?[a-z0-9]{0,4}wech(?:-)?[a-z0-9]+(?:-0)?(?:-car1)?'
            r'|(?:CONT-)?[a-z0-9]{0,4}dmfa(?:-)?[a-z0-9]+(?:-0)?(?:-car1)?'
            r'|(?:CONT-)?[a-z0-9]{0,4}evt(?:-)?[a-z0-9]+(?:-0)?(?:-car1)?'
            r'|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'  # UUID
            r')',
            re.IGNORECASE
        )
        return DYNAMIC_SEGMENT_PATTERN.sub("{reference}", url)

    def track(self,method, url, passed=True):
        """
        Tracks the url
        """
        key = f"{method.upper()} {self.normalize_url(url)}"
        endpoint_hits[key]["count"] += 1
        endpoint_hits[key]["status"].append("PASS" if passed else "FAIL")

    async def _unwrap_response(self, resp: httpx.Response) -> ResponseWrapper:
        """Wrap the raw HTTP response into a ResponseWrapper."""
        try:
            body = resp.json() if resp.content else None
        except httpx.RequestError as e:
            logger.debug(f"resp.json() failed with: {e}")
            try:
                # Quote the unquoted base64 payload values
                fixed_text = re.sub(
                    r'("payload":)(eJ[A-Za-z0-9+/=]+)',
                    r'\1"\2"',
                    resp.text
                )
                body = json.loads(fixed_text)
                logger.debug(f"Successfully parsed after fixing payload fields, type: {type(body)}")
            except json.JSONDecodeError as e2:
                logger.error(f"json.loads also failed with: {e2}")
                body = resp.text  # only truly non-JSON responses end up here

        return ResponseWrapper(
            status=resp.status_code,
            headers=dict(resp.headers),
            body=body,
            raw=resp.text
        )

    async def _log_request_error(
        self, request: httpx.Request, response: httpx.Response | None = None
    ):
        """Log request and optionally response for errors."""
        try:
            # Log request body
            req_body = request.content
            if req_body:
                req_body = (
                    req_body.decode() if isinstance(req_body, bytes) else str(req_body)
                )
            logger.error("Failed request: %s %s", request.method, request.url)
            logger.error("Request headers: %s", dict(request.headers))
            logger.error("Request body: %s", req_body)

            # Log response if available
            if response is not None:
                logger.error("Response status: %d", response.status_code)
                logger.error("Response body: %s", response.text)
        except httpx.RequestError as ex:
            logger.warning("Failed to log request/response details: %s", ex)

    def get_base_url(self) -> str:
        """Get url"""
        return self.base_url

    async def request(self, method, url, **kwargs):
        """
        The Request
        """
        max_retries = 3
        backoff = 1
        base_delay = kwargs.pop("base_delay", self.base_delay)

        for attempt in range(max_retries):
            token = await self.auth.get_token()
            headers = kwargs.pop("headers", {})
            if method != "GET":
                if not self.ess_correlation_id:
                    logger.debug(f'The correlation_id id will be: {self.ess_correlation_id}')
                    headers["ess_correlation_id"] = self.ess_correlation_id
            headers["Authorization"] = f"Bearer {token}"
            kwargs["headers"] = headers

            start_time = time.monotonic()
            try:
                resp = await self.client.request(method, url, **kwargs)
                self.track(method, url, passed=resp.is_success)
                elapsed = time.monotonic() - start_time

                # Log request body for debugging
                req_body = None
                if hasattr(resp.request, 'content') and resp.request.content:
                    req_body = resp.request.content
                    if isinstance(req_body, bytes):
                        req_body = req_body.decode('utf-8', errors='replace')

                # Log response body for debugging
                resp_body = None
                if resp.content:
                    try:
                        resp_body = json.loads(resp.content)
                    except json.JSONDecodeError as e:
                        logger.warning("Failed to decode response body as JSON: %s", e)
                        resp_body = resp.text

                # Log request body before making the request
                if req_body:
                    logger.debug("Request body: %s", req_body)

                logger.info(
                    "HTTP %s %s completed in %.2fs → %d",
                    method.upper(),
                    url,
                    elapsed,
                    resp.status_code,
                )

                # Log response body after the request
                if resp_body:
                    logger.debug("Response body: %s", resp_body)

                # Retryable status codes
                if resp.status_code in (429, 500, 502, 503, 504):
                    raise httpx.HTTPStatusError(
                        f"Retryable error {resp.status_code}",
                        request=resp.request,
                        response=resp,
                    )

                # Log error response if it's not successful
                if resp.is_error:
                    await self._log_request_error(resp.request, resp)

                # Add standard delay before returning successful response
                await asyncio.sleep(base_delay)
                return await self._unwrap_response(resp)

            except (httpx.HTTPStatusError, httpx.TransportError) as e:
                elapsed = time.monotonic() - start_time
                if attempt < max_retries - 1:
                    logger.debug(
                        "Retryable request failure: %s (%.2fs) — retrying in %ds (attempt %d/%d)",
                        e,
                        elapsed,
                        backoff,
                        attempt + 1,
                        max_retries,
                    )
                    await asyncio.sleep(backoff)
                    backoff *= 2
                else:
                    # Log the last failed request
                    if hasattr(e, "request"):
                        await self._log_request_error(
                            e.request, getattr(e, "response", None)
                        )

                    logger.error(
                        "Request failed after %d attempts (%.2fs): %s",
                        max_retries,
                        elapsed,
                        e,
                    )
                    raise

    async def get(self, url, **kwargs):
        """The get"""
        return await self.request("GET", url, **kwargs)

    async def post(self, url, **kwargs):
        """The post"""
        return await self.request("POST", url, **kwargs)

    async def put(self, url, **kwargs):
        """The put"""
        return await self.request("PUT", url, **kwargs)

    async def delete(self, url, **kwargs):
        """The delete"""
        return await self.request("DELETE", url, **kwargs)

    async def patch(self, url, **kwargs):
        """The patch"""
        return await self.request("PATCH", url, **kwargs)

    async def close(self):
        """The close function"""
        logger.debug("Closing HTTP client")
        await self.client.aclose()
