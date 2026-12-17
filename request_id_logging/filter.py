"""Logging filter that stamps every record with the current request id."""

import contextvars
import logging
import uuid

_DEFAULTS = {
    "field": "request_id",
    "generate": True,
    "header": "X-Request-Id",
}

_request_id = contextvars.ContextVar("request_id", default=None)


def configure(partial):
    """Merge runtime defaults."""
    if isinstance(partial, dict):
        _DEFAULTS.update(partial)


def get_defaults():
    """Return a copy of the current defaults."""
    return dict(_DEFAULTS)


def new_request_id():
    """Return a fresh identifier."""
    return uuid.uuid4().hex[:16]


def set_request_id(value=None):
    """Set the id for the current context and return it."""
    rid = value if value else (new_request_id() if _DEFAULTS["generate"] else None)
    _request_id.set(rid)
    return rid


def get_request_id():
    """Return the id of the current context, if any."""
    return _request_id.get()


def clear_request_id():
    """Remove the id from the current context."""
    _request_id.set(None)


class RequestIdFilter(logging.Filter):
    """Adds ``record.request_id`` to every record that passes through."""

    def __init__(self, field=None, default="-"):
        super().__init__()
        self._field = field or _DEFAULTS["field"]
        self._default = default

    def filter(self, record):
        setattr(record, self._field, get_request_id() or self._default)
        return True


class RequestIdFormatter(logging.Formatter):
    """Formatter that understands ``%(request_id)s``."""

    def format(self, record):
        if not hasattr(record, _DEFAULTS["field"]):
            setattr(record, _DEFAULTS["field"], get_request_id() or "-")
        return super().format(record)


def install(logger=None, field=None, level=None):
    """Attach the filter to a logger (root by default) and return it."""
    target = logger or logging.getLogger()
    target.addFilter(RequestIdFilter(field=field))
    if level is not None:
        target.setLevel(level)
    return target
