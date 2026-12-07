# Layered Architecture

The full detail behind the layering in `SKILL.md`. Two flavours — **Flask** (older projects) and **Tina4** (new projects) — share one spine: the thing that does the work returns the response envelope, and the layer above returns `(envelope, envelope["code"])` to the framework.

Identify the flavour before writing: `flask_smorest` / `MethodView` / `src/controllers/` → Flask; `tina4_python` / `@get(...)` / `src/app/classes/*Operations.py` → Tina4. The code below is distilled to show the shape — apply the pattern, don't copy it literally.

---

## Flask flavour (older projects)

```
route (*_routes.py)  ->  controller (*_controller.py)  ->  service (*_service.py)  ->  class/helper
```

Never let a route call a service directly, never put logic in a controller, never let a class touch the database.

Typical source tree: `src/routes/`, `src/controllers/`, `src/services/` (+ `services/helpers/`), `src/classes/`, `config/`.

### Route — `*_routes.py`
A module-level `Blueprint`; one `class XController(MethodView)` per route. Auth decorator first, then `@<bp>.response(200)`. The handler **docstring documents the full request body and full response shape** (the envelope as `{code, data: {...}}`) — it is the API documentation. The body reads input, calls the controller, and wraps the outer `except` in the error service.

```python
cylindo_route = Blueprint("Cylindo", "cylindo", description="Functionality for Cylindo")

@cylindo_route.route('/cylindo/products/<string:sku>/availability', methods=["GET"])
class CylindoAvailability(MethodView):
    @authenticate_token(roles=["superuser", "admin", "staff"])
    @cylindo_route.response(200)
    def get(self, sku):
        """
        Returns stored availability for a sku.
        :param sku: the product sku to look up.
        :return: { code: int, data: { "success": bool, "code": int, "msg": str,
                   "error": str|None, "sku": str, "available": bool } }
        """
        try:
            return cylindo_controller.request_get_availability(sku)
        except Exception as e:
            return error_service.handle_route_exception(e)
```

For public-or-logged-in endpoints, use the optional-auth decorator variant (continue anonymously when no token is present) instead of the strict one.

### Controller — `*_controller.py`

One function per route-reachable service function, named `request_<service-function-name>`:

Purely connects endpoints to service files.

Only additional features allowed is caching responses.

The standard `try/except error_service.handle_controller_exception(e)` wrapper is boilerplate every controller carries — not a third "job", just how an unexpected exception becomes the `(envelope, 500)`.

Group functions under `# ===== MAJOR SECTION =====` / `# ----- MINOR SECTION -----` banners mirroring the route groups.

#### Standard example:

```python
def request_get_some_data(some_id: str):
    try:
        resp = some_service.get_some_data(some_id)
        return resp, resp["code"]
    except Exception as e:
        return error_service.handle_controller_exception(e)
```

#### Example of cache:

```python
def request_get_some_data(some_id: str):
    try:
        cached = caching_service.load_data(some_id)
        if cached:
            return cached
        
        resp = some_service.get_some_data(some_id)
        if resp["success"]:
            caching_service.cache_data(some_id, resp)

        return resp
    except Exception as e:
        return error_service.handle_controller_exception(e)
```

#### Example of cache invalidation:

```python
def request_update_some_data(some_id: str, data: dict):
    try:
        resp = some_service.update_some_data(some_id, data)
        if resp["success"]:
            caching_service.invalidate_cache(some_id)

        return resp
    except Exception as e:
        return error_service.handle_controller_exception(e)
```

### Service — `*_service.py`

Four top-level sections, using the two-tier banners (`# ===== MAJOR =====` / `# ----- sub -----`):

1. **imports**
2. **`# ===== GLOBAL VARIABLES =====`** — module-level **hard-coded** things only; env comes from `env_config`, never re-read here. Sub-sections as needed: `# ----- SQL -----` (constants), `# ----- CLIENT -----` (reused API clients), and an optional `# ----- DATA MODEL -----` comment block. Don't *create* a logger here — Flask imports the shared logger from the logging-config module (`from config.logging_config import logger`); Tina4 uses `Log` from `tina4_python.debug`.
3. **`# ===== FUNCTIONALITY =====`** — the public functions; sub-sections as needed.
4. **`# ===== UTILITY =====`** — `_`-prefixed private helpers; sub-sections as needed. When this section grows too big, extract it to a sibling helpers file named after the folder the service lives in (e.g. a service in `printing/` → `printing_helpers.py`). A large domain feature splits into its own folder: a `<domain>_core_service.py` orchestrator plus siblings `<domain>_helpers.py`, `<domain>_sql_helpers.py` (extracted SQL), and `<domain>_values.py` (constants) — the multi-filter feature is structured this way, with the core service importing the three helper modules. When you carve up a big service this way, make the extracted `<domain>_helpers.py` a **leaf** — constants + shared id helpers that import **nothing** from the service graph. Break any resulting import cycle with a **function-local lazy import** (import the sibling *inside* the function that needs it, not at module top) so the leaf stays load-time clean, and add a **guard test that imports each module in a fresh subprocess** and asserts the leaf pulls in no service modules. Treat the split as a **pure move** — no logic, SQL, docstring, or envelope-shape changes in the same commit — so the diff reviews as a no-op.

> **Helper files don't have to follow the four-part layout.** A helper file that gathers many unrelated helpers is grouped however reads best — maybe several `# ===== ... =====` sections of its own. The one firm rule across every file: major sections get `# ===== = =====` banners, sub-sections get `# ----- - -----`.

```python
import psycopg2.extras
from config import database as db_config
from config.logging_config import logger          # import the shared logger — don't create one per file

# ===== GLOBAL VARIABLES =====

# ----- SQL -----  (module constants; or inline triple-quoted in the function — keep a file consistent)
_SELECT_AVAILABILITY = """
    SELECT sku, is_available FROM product.cylindo_data WHERE sku = %s;
"""

# ===== FUNCTIONALITY =====

def get_availability(sku: str) -> dict:
    with db_config.create_db_connection_ro() as conn:          # ro for reads, rw for writes
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            try:
                if not sku:
                    raise ValueError("No sku provided")        # client errors RAISE -> caught as 400
                cur.execute(_SELECT_AVAILABILITY, (sku,))
                row = cur.fetchone()
                if not row:
                    return {"success": True, "code": 200, "msg": "No data for sku", "sku": sku, "available": False}
                return _availability_response(row)
            except ValueError as e:
                conn.rollback()
                return {"success": False, "code": 400, "msg": "Could not get availability", "error": str(e)}
            except Exception as e:
                conn.rollback()
                logger.error({"msg": "Could not get availability", "error": str(e)})
                return {"success": False, "code": 500, "msg": "Could not get availability", "error": "Internal Error"}

# ===== UTILITY =====

def _availability_response(row) -> dict:
    return {"success": True, "code": 200, "msg": "Availability retrieved",
            "sku": row["sku"], "available": bool(row["is_available"])}
```

**Open the connection and cursor *outside* the `try`** (as above): the `with ...create_db_connection...()` and the `with conn.cursor(...)` sit above the function's `try`. That keeps `conn.rollback()` clean in the `except`, and lets a connection failure propagate up to the controller (which always alerts on DB connection issues) instead of being masked as a `500` inside the function. Put the cursor inside the `try` only when it genuinely reads better — situational, not a rule.

Write paths wrap work in a `try` that does `conn.commit()` on success and `conn.rollback()` in the `except`. The body never returns a `400` at each check — validation (the `extract_*_from_data` helpers) **raises** for bad input (`ValueError`) and forbidden (`PermissionError`), and the function ends with one ordered catch ladder that maps the exception to a code: `except PermissionError -> 403`, then `except ValueError -> 400` (both carry the real `str(e)`), then the catch-all `except Exception -> 500` (logs + masks). See [`response-and-errors.md`](response-and-errors.md). On an external dependency being down or returning "unknown", return `502`/`503` — **never** downgrade or wipe stored data. Guard destructive bulk operations (e.g. refuse to mass-deactivate when an upstream list came back empty).

### Building SQL from named parts
For a query assembled in pieces, concatenate the named SQL fragments **and** concatenate their param lists in the **same order**, and docstring the binding order:

```python
base_query = full_select + full_from + where_sql + order_by_sql + query_pagination
cursor.execute(base_query, select_params + where_params + pagination_params)   # order must match
```

Builders return `(sql, params)` tuples (`get_select_statements(...) -> tuple[str, str]`), and a builder whose param binds **ahead** of the WHERE clause says so in its docstring. A tuple-keyed dispatch dict can pick the right shape builder (`{(True, True): _promo_published_from, ...}`).

### Values / constants files — `*_values.py`
Constants that back a feature live in a `*_values.py` sibling. Conventions: a dict constant **opens with a schema comment** documenting the value shape, then groups entries under inline `# SECTION` comments; **derived and precompiled constants** live here too (`DIMENSION_FILTER_FIELDS = {f for f, _ in ...SIZING_FIELD_DATA}`, `SKU_PATTERN = re.compile(r'^[A-Za-z]{3}\d{5}$')`), consumed as `multi_filter_values.SKU_PATTERN.match(...)`.

### Class — `classes/*.py`
A thin wrapper around **one** external system. Holds connection config, reuses a session with retries, exposes `is_configured()` + small call methods, returns plain data (the *service* decides the envelope). **No database access.**

```python
class CylindoClient:
    def __init__(self, customer_id=None, base_url=None, timeout=None):
        self.customer_id = customer_id or env_config.CYLINDO_CUSTOMER_ID
        self.base_url = base_url or env_config.CYLINDO_BASE_URL
        self.timeout = timeout or env_config.CYLINDO_TIMEOUT_SEC
        self.session = self._build_session()      # requests.Session + Retry/HTTPAdapter

    def is_configured(self) -> bool:
        return bool(self.customer_id) and bool(self.base_url)

    def get_product_configuration(self, product_code: str):
        resp = self.session.get(f"{self.base_url}/{self.customer_id}/products/{quote(product_code)}/configuration",
                                 timeout=self.timeout)
        if resp.status_code == 404:
            return False, None                     # not rendered — a known "no", not an error
        resp.raise_for_status()                    # other non-2xx raises -> caller treats as "unknown"
        config = resp.json()
        return bool(config.get("enabled")), config
```

**Class internal layout** (same house style): a `# ===== OBJECT FIELDS =====` block declaring the typed attributes, a `# ===== CORE =====` section with `__init__`, then `# ----- sub -----` banners grouping the methods, private methods `_`-prefixed. Note the leaning, though: for domain logic Schalk generally prefers **module-level functions over a class** — the multi-filter feature was deliberately refactored out of a class (`MultiFilterCore`) into a service module. Reach for a class only where it genuinely fits: wrapping one external system (above), or a Tina4 operation-class entry point. (A class-style reference of that rejected multi-filter sits in the workspace at `../example-files/batch_4_2026-11-28/` for the layout only.)

### Config — `config/*.py`
Typed env helpers under `# ===== HELPERS =====`, then `# ===== ENV VARIABLES =====` with the variables grouped under `# ----- BASIC -----` / `# ----- KAFKA -----` / `# ----- SETTINGS -----` / `# ----- URLS -----` sub-sections. Normalise URL envs with `.rstrip("/")` so a trailing slash is harmless. A connection module exposes `create_db_connection_ro()` / `create_db_connection_rw()` (read URL falls back to the write URL when unset) and may cache a pooled engine for a second database. Document non-obvious operational choices in comments (e.g. read-path `lock_timeout`/`statement_timeout` to turn an indefinite lock wait into a loggable error).

**Single-service vs multi-service.** The module-level `config/*.py` above is the single-service shape — prefer it when nothing inherits the config (a module is already a namespace). In a multi-service project with a shared utilities package, config is instead a `BaseEnvConfig` **class** in the shared package, subclassed per service (`class EnvConfig(BaseEnvConfig): ...` adding only that service's settings), attributes grouped under `# ----- SECTION -----` banners, derived URLs as guarded class attributes (`X_URL = f"{BASE}/..." if BASE else None`). Either way the typed readers are the shared, public `get_env_str/bool/int/float`, each delegating to the **one central casting module** — never per-file `_get_*_env` reimplementations.

---

## Tina4 flavour (new projects)

The controller layer collapses: routes call **operation-class methods** that return the envelope directly. **Use the `tina4-*` skills and the Tina4 CLI for framework mechanics** (routing, ORM, `Database`, middleware); this section only covers how Schalk's conventions sit on top.

```
route (routes/*.py, @get/@post + @middleware(Auth))  ->  operation class method  ->  helper / Database()
```

Typical source tree: `routes/`, `src/app/classes/` (`*Operations`, clients, `OperationResult`), `src/app/services/` (`process_*`), `src/app/helpers/`, `src/app/middleware/` (`*Auth`), `src/config/`, `src/orm/`.

**Multi-service projects** hoist the cross-cutting pieces into one installable shared package (e.g. `healio_utilities`) every service imports: `OperationResult`, the `BaseEnvConfig` base, env/param/cast helpers, cache + auth helpers (`RoleAuth`, `authenticate_header`), the queue producer/consumer base, and ORM base entries. Services import from it rather than each keeping a copy — a copied-in piece is a finding.

### Route — `routes/*.py`
Decorator stack (`@noauth()` + `@middleware(SomeAuth)` + `@get/@post/@put`), async `(request, response)`, a docstring documenting the response envelope, a `Log.debug("Route has been hit: ...")`, input from `request.body.get(...)` / `request.session.get("current_user")`, then an operation-class call returned via `response.json(resp, resp["code"])`.

```python
@noauth()
@middleware(GiftCardManagerAuth)
@post("/api/v1/gift-cards/{gift_card_number}/redeem")
async def redeem_gift_card(gift_card_number: str, request, response):
    """... docstring documenting the response envelope ..."""
    Log.debug("Route has been hit: .../redeem")
    amount = request.body.get("amount")
    resp = GiftCardOperations().process_gift_card_transaction(gift_card_number, amount)
    return response.json(resp, resp["code"])
```

When the route itself must reject (e.g. no current user in session), return `response.json(OperationResult(success=False, code=400, msg=..., error=...).to_dict())`.

### Operation classes — `app/classes/*Operations.py`
The business entry point (e.g. `GiftCardOperations`, a `ShopifyGiftCardOperations` subclass, `PricePointOperations` for an external system). Methods return the envelope via `OperationResult(...).to_dict()`. Conventions:

- **Banners** follow the house convention — `# ===== OBJECT FIELDS =====` / `# ===== CORE =====` as majors, method groups as `# ----- PUBLIC FUNCTIONS -----` / `# ----- PRIVATE FUNCTIONS -----` / `# ----- INTERNAL OPERATIONS -----` subs.
- **Config and required-field lists are `UPPER_SNAKE` class constants** — `PricePointOperations.ENDPOINTS`, `ShopifyGiftCardOperations.REQUIRED_FIELDS_*` / `OPTIONAL_FIELDS_*` — not inline literals.
- **`__init__` grabs `self.db = Database()`** and composes sibling Operations it delegates to.
- **Instantiated fresh per request** — the route does `GiftCardOperations()` on each call.
- **Variant flows subclass + `super()`** — `class ShopifyGiftCardOperations(GiftCardOperations)` reuses the base and overrides where the flow differs.
- **`_error_result()` private helper** collapses the failure path: it rolls back and returns `OperationResult(success=False, ..., levels_back=1).to_dict()` — `levels_back` bumps the frame so the auto-log still names the real caller, not the helper.

```python
class ShopifyGiftCardOperations(GiftCardOperations):
    REQUIRED_FIELDS_SHOPIFY = ["number", "value"]
    OPTIONAL_FIELDS_SHOPIFY = {"message": None}

    def create_from_shopify(self, data: dict) -> dict:
        extracted = self._extract_new_gift_card_data_shopify(data)   # raises ValueError -> 400 upstream
        create_resp = self._create_gift_card(extracted)
        if not create_resp["success"]:
            return create_resp
        image_resp = self._attach_image(extracted["number"])
        if not image_resp["success"]:
            self._delete_gift_card(extracted["number"])              # compensate: no single txn across commits
            return image_resp
        return OperationResult(success=True, code=201, msg="Created").to_dict()

    def _error_result(self, code, msg, error) -> dict:
        self.db.rollback()
        return OperationResult(success=False, code=code, msg=msg, error=error, levels_back=1).to_dict()
```

### ORM models — `src/orm/*.py` (only where used)
**Prefer straight SQL over the ORM** — hand-written SQL is the default (it also keeps a multi-step write in one real transaction instead of the manual compensation above). Where an ORM model *is* used: `table_name = "schema.table"`, callable `default=lambda: …` for computed defaults, and a hand-written `to_dict(include=None, case="snake")` that enriches with related/computed data (e.g. joining in a media URL). `Model().find({...})` returns a `ModelCollection` (a list), so index `[0]` for a single row.

### Middleware — `app/middleware/*Auth.py`
A middleware class with `before_auth(request, response)` that short-circuits `OPTIONS` with a `200`, delegates to `authenticate_header(header, roles, request)` (which returns the envelope), and lets the shared helper populate the session's current user. **Current preferred shape: one roles-parameterized `RoleAuth`** — `@middleware(RoleAuth(["superuser","admin","user"]))`, with `[]` meaning "any authenticated user" — instead of a bare class per role-set. (The older shape was a separate class per purpose differing only by its roles list, e.g. `GiftCardManagerAuth` → `["gift-card-manager","shopify"]`, `TradeUserAuth` → `["trade"]`.) Applied via the decorator stack `@noauth()` + `@middleware(...)` + `@get(...)`. See [`auth-and-caching.md`](auth-and-caching.md).

### Services — `app/services/*.py`
Same section layout as Flask services (imports → `# ===== GLOBAL VARIABLES =====` → `# ===== FUNCTIONALITY =====` → `# ===== UTILITY =====`). `process_*` functions turn a payload into a result, returning the envelope. For queue processors, a message to skip returns `success:True, code:200, data={"skip_entry": True}`:

```python
def process_product_update(payload: dict) -> dict:
    try:
        export_object = payload.get("export_object")
        if not export_object:
            return OperationResult(success=True, code=200, msg="No export object, skipping entry",
                                   data={"skip_entry": True}).to_dict()
        # ...business rules / gating (env-driven: published, synced, deleted, access)...
        return OperationResult(success=True, code=200, msg="Returning export object",
                               data={"export_object": export_object}).to_dict()
    except Exception as e:
        return OperationResult(success=False, code=500, msg="Could not process payload",
                               error=str(e), data={"additional_data": {"payload": payload}}).to_dict()
```

### Database & logging
Tina4 DB is `Database()` from `tina4_python.database.connection` — `fetch_one`, `fetch_all`, `execute`, `commit`, with `?` placeholders (not psycopg2 `%s`). Logging is `Log` from `tina4_python.debug`.

### Queue-consumer variant
A sink/consumer service runs one daemon thread per topic; a consumer class reads a job, calls the topic's `process_*` function, sends the result over HTTP, and completes the job only on a 2xx. Keep each topic independent so one failing topic never blocks the others. The recurring machinery:

- **Supervisor with capped exponential backoff.** `start_topic_consumer` restarts the consumer loop; a **permanent** error (`ValueError` / `RuntimeError`) notifies and `return`s (kills the thread), any other `Exception` notifies (throttled) then `time.sleep(backoff)` with `backoff = min(backoff * 2, MAX)`. Backoff **resets** after a run that lasted longer than `CONSUMER_HEALTHY_RUN_SEC`.
- **At-least-once by crashing without committing the offset.** A custom `ConsumerCrash` exception (its docstring states the "never skip / requeue / dead-letter" doctrine) is raised to force redelivery; `skip_entry` is the *only* sanctioned skip. Don't ack a job you didn't fully process. (A custom exception is justified here as the last-resort case — no built-in exception expresses "crash to redeliver"; reach for an existing exception first and only define your own when none fits.)
- **A role/authz lookup failure during processing takes exactly this path — don't guess access on bad data.** Let the lookup error propagate (remove any `except → return []`): `process_*` returns `500`, the consumer crashes, the message redelivers. This is the safe middle between fail-**open** (an older sink fell back to *all* groups → granted access it shouldn't) and fail-**silent** (returning `[]` = empty allow-list = the message is skipped *and* the offset committed = a dropped update). A legitimately empty result (a source genuinely linked to nothing) stays distinct from an error. A **cache** error is the one thing you swallow — fall through to the authoritative DB (a Redis blip must force an uncached read, not a drop); empty lists are never cached, so error/empty always re-checks the DB.
- **In-request bounded retry.** Per outbound call: retry only transient failures (`429` / `5xx` / status 0), `delay = base * 2**(attempt-1)`, honour `Retry-After` (`max(delay, retry_after)` on 429), fail fast on non-transient `4xx`. A token-bucket `_rate_limit` (a `deque` of timestamps) caps throughput; outbound calls use a per-host allowlist (`allow_hosts=[urlparse(url).hostname]`).
- **Producer: raw vs envelope.** Notifications go out via a bare Kafka `Producer` (no `{payload, priority, attempts}` Tina4 Queue envelope) so an external non-Tina4 consumer reads the value directly; Tina4-internal work uses `Queue().push`. The security config builder only sets the keys that are present.

### Redaction / PII choke-point
Where a service handles sensitive payloads, **one `redaction_service` is the single place masking happens**, applied at the choke-point where the topic is known, **before anything is logged or fanned out**. It is topic-gated (only masks the sensitive topics), **copies before masking** (never mutates the caller's payload), and **fails safe** — on any redaction error for a sensitive topic it returns withheld data rather than leaking the raw values. Sensitive field names live in `SENSITIVE_*_FIELDS` constants.

### Mock-on-flag + keeping test code separate
When an integration can be switched off by an env flag, a method may fall back to an `_internal` version returning the **same response shape** from the local DB (so callers don't change). Treat this as a **last resort** — reach for it only when there's no staging/test environment to point at, not as a default. And keep test-shaped content out of the production paths: put throwaway/test routes, controllers and services in their **own clearly-separate folders**, and keep real automated tests in a real `tests/` directory.

---

## Helpers (both flavours)
Shared pure utilities (JSON-safe coercion, pagination extraction, env/arg readers, string sanitisation, snake_case conversion, PII redaction) grouped under banners. Reuse these rather than re-implementing — re-implementing one is a finding.

## A useful convention: `get_*` / `fetch_*` pairs
When a function is both exposed through a route and reused internally, split it: `get_<thing>()` returns the **envelope**, `fetch_<thing>(...)` returns the **raw value** (list/dict) and may accept an existing `conn`/`cursor` to compose inside a transaction.

```python
def get_all_role_keys() -> dict:                       # route-facing: returns the envelope
    return {"success": True, "code": 200, "msg": "Returning role keys",
            "role_keys": fetch_all_role_keys()}

def fetch_all_role_keys(cursor=None) -> list:          # internal: returns raw data, composable
    ...
```
