# request-id-logging

Adds a request id to every log record without threading the value through your
call stack. The id lives in a `contextvars` slot, so each request (or task)
sees its own value.

## Install

```sh
pip install request-id-logging
```

## Usage

```python
import logging
from request_id_logging import install, set_request_id, RequestIdFormatter

logger = logging.getLogger("app")
install(logger)

handler = logging.StreamHandler()
handler.setFormatter(RequestIdFormatter("%(request_id)s %(levelname)s %(message)s"))
logger.addHandler(handler)

def handle(request):
    set_request_id(request.headers.get("X-Request-Id"))
    logger.info("handling request")
```

Every record now carries `record.request_id`; `-` when no id is active.

## API

| member | description |
| --- | --- |
| `set_request_id(value=None)` | set the id, generating one when omitted |
| `get_request_id()` | current id or `None` |
| `clear_request_id()` | remove the id |
| `new_request_id()` | fresh 16 character id |
| `RequestIdFilter(field=None, default="-")` | logging filter |
| `RequestIdFormatter(fmt)` | formatter that fills in the field |
| `install(logger=None, field=None, level=None)` | attach the filter |

## Notes

- The id is stored in a `ContextVar`, so threads, asyncio tasks and
  `contextvars.copy_context()` all see independent values.
- Pass an empty string to `set_request_id` to disable generation.

## License

MIT
