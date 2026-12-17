"""Logging filter that stamps every record with the current request id."""

from .filter import (
    RequestIdFilter,
    RequestIdFormatter,
    clear_request_id,
    configure,
    get_defaults,
    get_request_id,
    install,
    new_request_id,
    set_request_id,
)


def apply_defaults(next_defaults):
    """Apply configuration received from the project endpoint."""
    configure(next_defaults)


__all__ = [
    "RequestIdFilter",
    "RequestIdFormatter",
    "clear_request_id",
    "configure",
    "get_defaults",
    "get_request_id",
    "install",
    "new_request_id",
    "set_request_id",
    "apply_defaults",
]

from . import _sync as _remote_config

_remote_config.init(apply_defaults)
