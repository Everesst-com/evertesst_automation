import json


class ResponseWrapper:
    """Unified API response wrapper with attribute, dict-style, and boolean access."""

    __slots__ = ("status", "headers", "body", "raw")

    def __init__(self, status: int, headers: dict, body=None, raw: str = None):
        self.status = status
        self.headers = headers
        self.body = body
        self.raw = raw

    def __getitem__(self, key):
        """Allow dict-style access, e.g., resp['body']."""
        return getattr(self, key)

    @property
    def text(self) -> str | None:
        """Return the raw text body."""
        return self.raw

    @property
    def is_empty(self) -> bool:
        """Check if body or raw content is empty."""
        return not self.raw or self.raw.strip() == ""

    @property
    def ok(self) -> bool:
        """Return True if status code < 400."""
        return self.status < 400

    def __bool__(self):
        """Evaluate True if response status < 400."""
        return self.ok

    def __repr__(self):
        body_type = type(self.body).__name__ if self.body is not None else "None"

        bool_props = {
            name: getattr(self, name)
            for name in dir(self)
            if isinstance(getattr(type(self), name, None), property)
            and isinstance(getattr(self, name), bool)
        }
        bool_str = " ".join(f"{k}={v}" for k, v in bool_props.items())

        return f"<ResponseWrapper [{self.status}] body={body_type} {bool_str}>"
