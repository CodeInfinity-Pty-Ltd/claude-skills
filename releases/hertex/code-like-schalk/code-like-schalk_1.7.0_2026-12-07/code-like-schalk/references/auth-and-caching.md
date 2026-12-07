# Auth & Caching

Patterns for authentication, role-based access, and Redis caching. Read this when adding a secured endpoint, touching roles/permissions, or caching responses. The code below is distilled to show the shape. (Tina4 does auth via `@middleware(SomeAuth)` classes under `app/middleware/*Auth.py` — see the tina4 skills for the mechanics.)

## Flask authentication

A decorator guards each route; an `auth_service` validates the token (cache first, identity provider second) and populates the request-global current user.

```python
def authenticate_token(roles=None):
    def decorator(f):
        @wraps(f)
        def wrapper(self, *args, **kwargs):
            if request.method == 'OPTIONS':                      # skip preflight
                return jsonify({"success": True}), 200
            auth_header = request.headers.get('Authorization')
            if not auth_header:
                return jsonify({"success": False, "msg": "Invalid user", "code": 401}), 401
            token = auth_header.split(' ')[1]
            if not auth_service.check_token(token):
                return jsonify({"success": False, "msg": "Invalid auth token", "code": 401}), 401
            needed = roles if isinstance(roles, list) else ([roles] if roles else DEFAULT_ROLES)
            if not auth_service.check_token_for_role(token, needed):
                return jsonify({"success": False, "msg": "You do not have access", "code": 403}), 403
            g.auth_token = token
            auth_service.set_current_user(token)                 # fills g.current_user
            return f(self, *args, **kwargs)
        return wrapper
    return decorator
```

Notes:
- Failure responses are **envelope-shaped JSON** with `401`/`403`.
- A second variant (`authenticate_token_optional`) makes auth **optional** — no token means continue anonymously — for public-or-logged-in endpoints.
- `check_token` validates against a Redis cache first (key `{REALM}:jwt:{sha256(token)}`), falls back to the identity provider (Keycloak `userinfo`), then caches a valid token in Redis with TTL = the JWT's remaining lifetime. A `test` environment short-circuits to `True`.
- `set_current_user` reads the claims into `g.current_user` = `{sub, name, email, roles, attr}` (roles from `groups` or `realm_access.roles`). ⚠️ This only happens **after `check_token` has established the token is genuine**. Reading claims via an **unverified** decode (`jwt.decode(..., options={"verify_signature": False})`) trusts whatever the client sent, so it's only ever safe once the signature has already been verified separately — prefer a proper verified decode where you can, and never read roles off an unverified token that nothing has validated.
- `created_by` / `modified_by` columns are set from `g.current_user.get('email')`.

## Tina4 authentication

Tina4 guards a route with a middleware class. Schalk's convention is **one roles-parameterized `RoleAuth` instance** rather than a bare class per role-set:

```python
@middleware(RoleAuth(["superuser", "admin", "user"]))   # [] = any authenticated user
@get("/api/thing")
async def thing(request, response): ...
```

`RoleAuth.before_auth` short-circuits `OPTIONS` with a `200`, then delegates to the shared `authenticate_header(header, roles, request)`, which returns the **envelope** (built with `OperationResult`): `401` no header, `403` malformed/invalid token or missing role, `200` valid. The token path mirrors Flask: a `local` environment short-circuits to valid; otherwise check Redis first (key `{REALM}:jwt:{sha256(token)}`), fall back to Keycloak, and on success cache the token in Redis with TTL = the JWT's remaining lifetime (`exp - now`). An **empty roles list means "any authenticated user"**. In a multi-service project these helpers (`RoleAuth`, `authenticate_header`, the token-cache helpers) live in the shared utilities package and are imported, not copied.

## Role-based access (RBAC)

A service that does CRUD over access roles, third-party sources, and item-group access links, following all the service conventions:
- Every function returns the envelope; `400` on missing fields.
- **Protected keys** (`admin`, `superuser`, `trade`, `staff`) cannot be deleted → `403`.
- Mirrors DB changes into the identity provider (admin-token helper + a retrying `keycloak_request`), then **invalidates the relevant Redis caches** after each write.
- Dynamic `UPDATE` building: accumulate `clauses` + `params`, then `SET {', '.join(clauses)}`.

```python
def delete_role_by_key(role_key: str) -> dict:
    if role_key in PROTECTED_KEYS:
        return {"success": False, "code": 403, "msg": "Protected role, cannot delete",
                "error": "Protected role, cannot delete"}
    with db_config.create_db_connection_rw() as conn:
        with conn.cursor() as cur:
            try:
                cur.execute("DELETE FROM role_access.role WHERE role_key = %s;", (role_key,))
                conn.commit()
                invalidate_role_caches(role_key)
                return {"success": True, "code": 200, "msg": "Deletion successful"}
            except Exception as e:
                conn.rollback()
                logger.error({"msg": "Error deleting", "error": str(e)})
                return {"success": False, "code": 500, "msg": "Error deleting", "error": str(e)}
```

## Redis caching

Role-scoped, env-gated, guarded caching:

```python
r = redis_config.r               # may be None

def cache_response(redis_key: str, response: dict, ttl_env: str = "CMS_TTL_SEC"):
    if not r:                                            # always guard for Redis being absent
        logger.warning("Redis not configured, skipping cache")
        return
    if not response.get("success"):                      # only cache successful responses
        return
    ttl = int(os.getenv(ttl_env, 60))
    r.setex(redis_key, ttl, json.dumps(response,
            default=lambda o: o.isoformat() if isinstance(o, datetime) else str(o)))
```

- **Keys are namespaced** `{REALM}:{type}:{id}` and **role-scoped** on top (`:default` / `:consumer` / `:homeware` / `:<role>`) so different audiences get different cached payloads.
- **Caching is env-gated** (`CMS_CACHE_ENABLED`, `ROLE_BASED_SETTINGS_CACHE_ENABLED`, ...); only `success` responses are stored.
- **TTLs** come from env (or the JWT `exp` for tokens), applied via `setex`.
- **Invalidation** is explicit and cascading: a single key, **all role variants of a key** (loop every role bucket + `default`, since the value is stored per bucket), pattern scans (`scan_iter`) for bulk wipes, and chains that follow data relationships. A real invalidation walks the whole graph — the item itself, its category tree, its parents, featured parents, new-arrival parents, and the main new-arrival page — invalidating each (and its trees) across every role bucket.
- Cache reads/writes and invalidation can be **fired on a separate thread** (`redis_start_cache_process` / `redis_start_invalidate_process`), so caching never blocks the response.
- When a controller wraps a service in caching (its second allowed job), this is the layer it uses — see the three-try shape below.

## What to cache, how to key it, how to invalidate

- **Key by what the data actually varies on — don't reach for a role bucket reflexively.** Role-/referer-invariant static data (spec sheets, enrichment, symbols/standards) gets a flat shared key `{realm}:<thing>:{id}` (e.g. `{realm}:product_enrichment_material:{sku}`) — one entry per business id. Role-bucket **only** data whose payload genuinely differs by role; a shared SKU key beats a role-scoped one when the value is the same for everyone.
- **Cache only what's staleness-safe.** Cache static metadata (spec sheets, assembly/cleaning instructions, symbols, sizing). Keep anything time-sensitive — **pricing, stock/availability, and any signed or expiring media URL** — out of every cache entry and recompute it per request. (Plain static `/media/...` URLs are safe to cache; a signed/expiring URL is not — caching it serves a dead link later.)
- **One dedicated TTL env var per cache,** even when the value matches an existing cache's TTL (`PRODUCT_ENRICHMENT_CACHE_TTL_SEC` alongside `MULTI_FILTER_CACHE_TTL_SEC`), so each cache's staleness tunes on its own knob with zero coupling.
- **Match the invalidation strategy to the data's volatility.** Immutable-ish static data can rely on a short TTL alone — no cascade wired. Mutable data uses the cascading invalidation above, but **scoped to the affected key families** (CMS / category-tree / promo), never a blanket `invalidate_all` that also wipes unrelated caches (e.g. analytics dashboards). The cascade follows the real dependency graph, it doesn't nuke everything.

## Controller caching shape (the three-try pattern)

When a controller caches, it wraps the work in **three separate try/except blocks** so a cache problem can never break the request: a cache **read** (failure → log only, treat as a miss), the **service call** (real failures → `handle_controller_exception`), and a cache **write** (failure → log only). Only "safe" responses are cached — e.g. gated on public / non-admin / published settings — with realm-prefixed, role-scoped keys.

```python
def request_category_tree(category_id, max_depth, include_collections):
    key = _tree_key(category_id, max_depth)
    try:                                              # 1. READ — harmless on failure
        cached = redis_service.redis_get_category_tree(category_id, max_depth)
        if cached:
            return cached, 200
    except Exception as e:
        logger.error({"msg": "cache read failed", "error": str(e)})

    try:                                              # 2. WORK — real errors via the error service
        resp = category_service.get_category_tree(category_id, max_depth)
    except Exception as e:
        return error_service.handle_controller_exception(e)

    try:                                              # 3. WRITE — harmless on failure, only cacheable responses
        if resp["success"] and not include_collections and max_depth < 6:
            redis_service.redis_cache_category_tree(category_id, max_depth, resp)
    except Exception as e:
        logger.error({"msg": "cache write failed", "error": str(e)})
    return resp, resp["code"]
```

After a mutation, invalidate **both ends** of the relationship (e.g. a new parent↔child link invalidates the parent's trees *and* the child's).

## Rule of thumb
Cache is an optimisation, never a source of truth: always guard for Redis being absent, always fall back to the DB/source, and always invalidate on write. Never let a cache miss or Redis error turn into a failed response — log it and continue to the source.
