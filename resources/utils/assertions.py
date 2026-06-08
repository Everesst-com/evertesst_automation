import json
from libraries.execution_exception import ExecutionException

def assert_response(
    resp, expected_status: int = 200, empty: bool = False, raise_on_fail: bool = True
) -> bool:
    """
    Assert response status and optionally check for empty body.
    Works with ResponseWrapper or dict responses.

    Parameters
    ----------
    resp : ResponseWrapper | dict
        The HTTP response to check.
    expected_status : int
        The expected HTTP status code (default: 200).
    empty : bool
        If True, asserts that the response body is empty (default: False).
    raise_on_fail : bool
        If True, raises pytest.fail on failure (default). If False, returns False instead.

    Returns
    -------
    bool
        True if response passes all checks, False otherwise (only if raise_on_fail=False)
    """

    # Extract status, body, raw, is_empty
    if hasattr(resp, "status"):
        status = resp.status
        body = getattr(resp, "body", None)
        raw = getattr(resp, "raw", None)
        is_empty = getattr(resp, "is_empty", None)
    elif isinstance(resp, dict):
        status = resp.get("status")
        body = resp.get("body")
        raw = resp.get("raw")
        is_empty = not body and (not raw or raw.strip() == "")
    else:
        raise TypeError(f"Unsupported response type: {type(resp)}")

    def _format_body(val):
        """Format body for display with JSON pretty print if possible."""
        if isinstance(val, (dict, list)):
            try:
                return json.dumps(val, indent=2)
            except Exception:
                return str(val)
        return val or raw or "<no body>"

    # Check status code
    if status != expected_status:
        msg = f"Expected HTTP {expected_status}, got {status}\nResponse body:\n{_format_body(body)}"
        if raise_on_fail:
            raise ExecutionException(msg)
        return False

    # Check for empty body if requested
    if empty and not is_empty:
        msg = f"Expected empty body, but got:\n{_format_body(body)}"
        if raise_on_fail:
            raise ExecutionException(msg)
        return False

    return True
