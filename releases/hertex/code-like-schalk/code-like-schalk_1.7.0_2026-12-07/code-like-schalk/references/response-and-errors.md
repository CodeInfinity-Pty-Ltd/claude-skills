# Response Envelope, Errors & Logging

The uniform envelope is the backbone of the architecture. Read this when writing any route-reachable function, or deciding what a route/controller returns.

## The envelope

```python
{
    "success": bool,       # whether the operation succeeded
    "code": int,           # HTTP-style status the endpoint will return
    "msg": str,            # short human-readable message of what was done
    "error": str | None,   # populated only when code is NOT 2xx
    # ...any number of extra fields: the result payload, counts, ids, lists, etc.
}
```

Why: the layer above returns `(response, response["code"])` to the framework (`return resp, resp["code"]` in a Flask controller; `return response.json(resp, resp["code"])` in a Tina4 route), so `code` must live inside the envelope.

## Status codes

| Situation | code |
|-----------|------|
| Success | `200` (or `201` on create where appropriate) |
| Bad / missing input, validation failure | `400` |
| Not found | `404` |
| Forbidden / protected resource | `403` |
| External dependency not configured | `503` |
| External dependency unreachable / "unknown" | `502` |
| Caught unexpected exception | `500` |

On `success: False`, set `error`. On `success: True`, `error` is `None`/omitted. **Queue processors:** a deliberately skipped message returns `success:True, code:200` with `data={"skip_entry": True}`. **Always use a standard code from this table — never invent one.**

## Endpoint-facing vs internal: envelope or `-> bool`

The envelope is for anything that **can be reached from an endpoint**. A purely internal helper that just needs to tell its caller pass/fail does **not** return the envelope — it returns a plain `bool` (`def fn(...) -> bool:`). If a function's return shape is the envelope it is (or may become) endpoint-facing; if it's a bare `bool` it is internal and typically raises (or returns a safe default) on error rather than carrying a `code`/`msg`.

Three `-> bool` flavours (from the third-party-sink notification service):

```python
# 1. Pure predicate — compute and return; no try/except when nothing can fail
def _is_within_cooldown(last_notification, now, cooldown_sec) -> bool:
    return last_notification > (now - timedelta(seconds=cooldown_sec))

# 2. Check with a safe fallback — on error, log and return a safe default (don't raise)
def _notification_limit_has_been_reached(notification_type) -> bool:
    try:
        ...
        return True
    except Exception as e:
        Log.error("Could not check notification limit", error=str(e))
        return False                      # safe default, let the caller carry on

# 3. Side-effecting "did it work" — True on success (incl. deliberate skips), catch -> log -> False
def process_notification(...) -> bool:
    try:
        if env_config.SUPPRESS_NOTIFICATIONS:
            return True                   # deliberately skipped is still "fine"
        return kafka_config.start_to_produce(...)["success"]
    except Exception as e:
        Log.error("Could not process notification", error=str(e))
        return False
```

Error handling for an internal `-> bool` is per what the caller needs: a pure predicate just returns the comparison; otherwise **log and return a safe boolean default, or raise** — it's not forced to raise.

## Signalling client errors: raise, don't return

Client errors are **raised**, never returned as a `400`/`403` inline. Validation — and the `extract_*_from_data` helpers — `raise` a built-in exception, and a single ordered catch ladder at the bottom of the function maps it to a code. This is the one way, in every file (new and old).

```python
try:
    settings = validate_and_extract_search_data(data)   # helpers raise ValueError / PermissionError
    ...                                                  # the work
    return {"success": True, "code": 200, "msg": "...", ...}
except PermissionError as e:
    return {"success": False, "code": 403, "msg": "...", "error": str(e)}
except ValueError as e:
    return {"success": False, "code": 400, "msg": "...", "error": str(e)}
except Exception as e:
    logger.error({"msg": "...", "error": str(e)})
    return {"success": False, "code": 500, "msg": "...", "error": "Internal Error"}   # 500 masked on the way out
```

Rules:
- **Order matters** — the specific exceptions (`PermissionError`, `ValueError`) come **before** the catch-all `Exception`.
- Only the `500` branch **logs and masks**; the `400`/`403` branches carry the real `str(e)` (it's the client's own bad input).
- **Reach for an existing exception before writing your own.** `ValueError` for bad input, `PermissionError` for forbidden, plus `KeyError`/`TypeError`/etc. where they fit. Define a custom exception only as a last resort, once you've checked and none of the existing ones fits.
- **Use the standard status codes — never invent one.** Map to the closest existing code from the table above; the envelope `code` is always a known HTTP code.

## Two ways to build it

### 1. `OperationResult` dataclass — default for new / Tina4 projects (and any file already using it)

A small dataclass that logs on construction and merges a `data` dict into the top-level response:

```python
@dataclass
class OperationResult:
    success: bool
    code: int
    msg: str
    error: Optional[str] = None
    data: Optional[dict] = None
    levels_back: int = 0          # adjusts which caller is named in the log when built a frame deeper

    def __post_init__(self):
        caller = inspect.stack()[2 + self.levels_back].function
        if not self.success:
            Log.error(f"[{caller}] failed: code:{self.code}, msg:{self.msg}, error:{self.error}")
        else:
            Log.debug(f"[{caller}] ok: code:{self.code}, msg:{self.msg}")

    def to_dict(self, mask_internal_error: bool = _MASK_DEFAULT) -> dict:
        # _MASK_DEFAULT is derived from ENVIRONMENT (True in production, False in dev/staging), so a
        # 500's real error is masked on output in prod and kept in dev/staging. The real error is
        # always logged in __post_init__, so nothing is lost; pass the arg explicitly to override.
        error = "Internal Error" if (mask_internal_error and self.code == 500) else self.error
        result = {"success": self.success, "code": self.code, "msg": self.msg, "error": error}
        if self.data:
            result.update(self.data)
        return result
```

Usage: `return OperationResult(success=True, code=200, msg="Created", data={"id": new_id}).to_dict()`.

**Masking 500s.** A 500's real error must never leave an endpoint, but it's useful in logs. The real error is always logged; only the *outgoing* message is masked. Where that masking happens depends on how the envelope is built:

- **`OperationResult` (newer code):** `to_dict(mask_internal_error=...)` — the **default is derived from `ENVIRONMENT`**: masks in production, keeps the real error in `dev`/`staging`. The real error is always logged in `__post_init__`, so nothing is lost; pass `mask_internal_error=True`/`False` explicitly only to override the environment default (e.g. an internal caller that needs the real error regardless of environment).
- **Plain dict / other code (Flask):** **always mask a 500 inline** — the service's own `except Exception` logs the real `str(e)` and returns `"error": "Internal Error"`. The `error_service` handlers do the same.

`400`/`403` are never masked — they carry the client's own bad input.

### 2. Plain dict literal — the older Flask services

```python
return {"success": True, "code": 200, "msg": "Availability retrieved", "sku": sku}
```

(Client errors in the body **raise** rather than returning a `400` inline — see *Signalling client errors* above.) Match the surrounding file — don't introduce `OperationResult` into a literal-based file or vice versa without reason.

## The error service (Flask)

Routes and controllers delegate their outer `except` to a shared `error_service`:
- Route: `except Exception as e: return error_service.handle_route_exception(e)`
- Controller: `except Exception as e: return error_service.handle_controller_exception(e)`

Contract: each handler returns the `(envelope, 500)` tuple with the 500's `error` **masked** to `"Internal Error"` (the real `str(e)` goes to the log and the notification, never to the endpoint), and fires a (rate-limited) error notification. The controller handler also records which function failed (`sys._getframe(1).f_code.co_name`). Full shapes and the notification/cooldown side: [`errors-and-notifications.md`](errors-and-notifications.md).

## The `get_*` / `fetch_*` pairing

When a function is both exposed through a route and reused internally, split it:
- `get_<thing>()` → returns the **envelope** (`{success, code, msg, ...}`), for route-reachable use.
- `fetch_<thing>(...)` → returns the **raw value** (list/dict), for internal callers; may accept an existing `conn`/`cursor` to compose inside a transaction.

## Logging

**A log call is either a one-liner or structured** — never a hand-built `"msg: …, error: …"` string.
- **One-liner** when there's only a message: `logger.error("Could not reach Cylindo")` / `Log.error("Could not reach Cylindo")`.
- **Structured** when it carries data (an error, ids, context):
  - **Flask** passes a **dict**: `logger.error({"msg": "Error submitting data", "error": str(e)})`. **Don't include a `location` key** — the shared logger already stamps the call site (the function name) onto every line, so setting `location` by hand only duplicates it.
  - **Tina4** passes a **message + kwargs** (`Log` doesn't take a dict): `Log.error("Could not parse timestamp", error=str(e))`.

Other rules:
- **Flask:** **import** the shared logger — `from config.logging_config import logger` — never instantiate or create your own at the top of the file (the logging-config module builds it once with its handlers/config; a per-file logger loses that). A per-module `get_custom_logger("<mod>_logger")` survives in older code — treat it as legacy and switch it to the shared import when you touch the file; the shared import is the rule.
- **Tina4:** `Log` from `tina4_python.debug` (`Log.debug/info/warning/error`).
- Keep the log `msg` aligned with the envelope `msg`. Log a **warning** (not error) for recoverable "left prior data alone / skipping" cases.

## Checklist for a route-reachable function

- [ ] Validates inputs first; bad input **raises** (`ValueError`/`PermissionError`), caught by the ladder → `400`/`403`.
- [ ] DB work in connection/`Database()` blocks; `commit`/`rollback` on writes.
- [ ] Logs a structured dict / `Log` call and returns a `500` envelope on unexpected exceptions.
- [ ] Returns `502`/`503` (not a data wipe) when an external dep is down/unconfigured.
- [ ] Guards destructive bulk operations and protected resources.
- [ ] Every return path is the envelope — no bare values, no exceptions escaping to the layer above except truly unexpected ones.
