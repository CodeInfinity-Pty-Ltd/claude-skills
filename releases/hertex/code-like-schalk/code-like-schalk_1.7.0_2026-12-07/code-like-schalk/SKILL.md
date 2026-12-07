---
name: code-like-schalk
version: 1.7.0
description: Use this skill whenever writing or restructuring backend code (routes, controllers/operation classes, services, API-client classes, config, SQL, auth, caching) in Schalk's layered Python style (Flask for older projects, Tina4 for new projects), or documenting a project the way he lays out his READMEs. Enforces his layering, the uniform response envelope (success, code, msg, error), the controller-as-connector rule, the two-tier section and sub-section comment banners, structured logging, the findings workflow, and the READMEs documentation layout. Triggers include "code like me", "follow my structure/layout", "add a route/endpoint/service/controller", "make a controller for this service", "document this project", "set up the READMEs", and raising findings. Do NOT use for frontend work, or for a project that already has an established, different structure the user wants kept. For Tina4-specific mechanics, pair this with the tina4 skills.
---

# Code Like Schalk

## Overview
Schalk writes backend services in a strict layered style with one constant at the centre: **every function reachable from an endpoint returns the same response envelope**, and the layer above it only ever passes that envelope (and its `code`) onward. Two framework flavours exist:

- **Flask** — the *older* projects. `flask-smorest` blueprints + `MethodView`, `routes → controllers → services → classes/helpers`, PostgreSQL via `psycopg2` (`%s` params), `db_config.create_db_connection_ro()/rw()`.
- **Tina4** — the *new* projects (most new work). Decorator routes (`@get/@post/@middleware`), routes call **operation classes** whose methods return the envelope, DB via `tina4_python`'s `Database()` (`?` params), `Log` for logging.

**This skill is the authority on how Schalk builds** — layering, the envelope, naming, structure, config, auth, the findings workflow, the READMEs. The `tina4-*` skills and CLI are reference for *how Tina4 works mechanically* (routing, the ORM, `Database`, wiring middleware), not the final word on his style; where they and these conventions differ, his conventions here win.

Decide the flavour first from the surrounding code: `flask_smorest` / `MethodView` / `src/controllers/` → Flask; `tina4_python` / `@get(...)` / `src/app/classes/*Operations.py` → Tina4. Starting fresh, default to Tina4 unless told otherwise. **The moment you determine it is Tina4, load the latest matching Tina4 skill (via the Tina4 CLI / the `tina4-*` skills) before writing any Tina4 code** — for the framework mechanics; this skill still governs the conventions layered on top.

The examples in this skill are **distilled, generic illustrations of the patterns** — learn the shape from them and apply it, don't copy them verbatim. Deeper patterns live in [`references/`](references).

> **This is a living skill.** It is meant to grow as Schalk writes more code and as you learn how he works. Every time you work in his codebases, treat it as a chance to refine this skill: notice the conventions it hasn't captured yet, confirm the ones it has, and keep it in step with how he actually codes. The skill is never "finished" — an out-of-date convention is a gap to close, not a rule to defend (see **Working process** → *Keep learning the style*).

> 🥟 **Skill-active marker.** While this skill is guiding your work, **begin every reply with the marker and the skill version — `🥟 v1.7.0`** — so it's clear Schalk's conventions are engaged and which version. Keep this version in step with the `version:` in the frontmatter (bump both together on release). Drop it once the conversation clearly leaves this style.

## When to Use
- Writing a new route, controller/operation class, service, API-client class, auth, caching, or config.
- Refactoring existing code to match his layering and envelope.
- Setting up or extending a project's `READMEs/` documentation.
- Raising something you noticed in passing (→ `.findings/`, see below).

Does NOT fit → frontend/UI work; a repo with a deliberately different structure the user wants left alone.

## Working process (before and during a task)

- **Pull first.** Before starting a new section of work — and again before committing — run `git pull` so you are working against the latest changes, not a stale tree. A hard hook also enforces `git pull` before any `git push`, but pull proactively rather than leaning on it.
- **Check for stray uncommitted code.** Before starting a new phase, check the working tree (`git status` / the diff) for unrelated uncommitted changes that could get swept into your commit. Flag them rather than bundling them in.
- **Load the Tina4 skill when relevant.** As soon as you identify the project as Tina4, load the latest matching Tina4 skill (via the Tina4 CLI / the `tina4-*` skills) before writing code.
- **Raise findings as you go** (see below) instead of silently fixing or ignoring things outside the task. Once it's raised you may **offer to fix it right away** — but don't just do it: make the fix its own step on Schalk's go-ahead, so the finding is on record and the current task stays scoped. (This is the deliberate middle ground: not silent fix-on-discovery, not raise-and-forget.)
- **Keep learning the style.** While working in Schalk's code, actively watch for style choices this skill hasn't captured yet — a naming habit, a layout, an error-handling idiom, a recurring shape. When you spot one that looks deliberate, record it in the skill's workshop (its `SUGGESTIONS-AND-QUESTIONS.md`, in the `development/` folder — not shipped), and if you're confident, fold it into the relevant part of the skill. If you're unsure whether it's intentional, flag it and ask rather than guessing.
  - **Verify before you encode.** Confirm a convention against his actual code (the repo / `example-files`) before writing it into the skill — don't paraphrase a pattern from memory.
  - **Resolve conflicts by recency + authority.** When examples or conventions disagree, go with the **most recent** code and whatever Schalk has flagged as authoritative (e.g. a newer batch over an older one).
- **Ask, don't assume.** Ask as many questions as it takes to be as sure as possible before and during the work — never fill a gap with a guess. Make them *meaningful* questions: surface a real ambiguity, a decision only Schalk can make, a trade-off, or missing context — not busywork or things you could settle yourself by reading the code. When in doubt about scope, intent, naming, or which pattern applies, ask. When a task carries **many** decisions at once, lay them out as a **fillable list** (approve / pick an option / comment per item) rather than a wall of prose or a batch of assumptions.
- **Always write tests.** Any logic you add or change gets test coverage — extend the project's pytest suite for the new or changed support code (`src/`, `scripts/`), and add a regression test with every bug you fix. It is good practice and keeps the suite meaningful; untested new logic is a `tests-needed` finding. (The suite covers the Python support code, not the SQL migrations themselves.) Aim for **one real test per acceptance criterion, positive and negative** — the given/when/then on the Agile Admin card is the test list; when behaviour changes, move the acceptance criterion first, then the code and its test.
- **Check PR reviews (your own open PRs).** When working on a branch that has Schalk's own open PR, don't let reviewer feedback slip. Don't wait to be asked and don't run it silently — **proactively prompt** him to run a PR-review check, and do it on his go-ahead. On yes: pull the PR's **unresolved** review comments (via the `gh` CLI; his repos are GitHub) and surface them as a checklist (`file:line` + the ask), work through them, and then **ask whether to also reply to / resolve the threads** — never auto-reply. Any review item he consciously decides not to do is a finding (see the findings workflow) — raise it or record why it was dismissed. Scope is **his own PRs only**; this is not for reviewing other people's work.
- **Track work in Agile Admin (Code Agility).** Work is tracked as cards in Agile Admin via its MCP — find or raise the card before starting, and keep it current as you go (not only at handoff). Create a card (`create_task`) under the right **open** parent (never under a closed item — use an open follow-on epic), with a spec-first `acceptance` (given/when/then + the test that proves it). As you work: record the **commit and PR** on the card (`add_task_note` / `add_task_link`) and move its status (`set_task_status` → `coding`, then `peer_review`; leave sign-off to the reviewer). Name the card's **work key** (e.g. `C8EAA-007-100-1`) in commits, PRs and handoffs. Findings map to cards (an epic, one child per finding). Guardrails: never put finance/pay data in a card or note; `bulk_*`/`delete_*` need an explicit request; production is the default. Detail: [`references/agile-admin-tracking.md`](references/agile-admin-tracking.md).
- **Schalk controls git and releases.** Don't commit, push, or cut a release unprompted — he commits himself and manages the `development/` → `releases/` promotion. Offer; let him do it (or tell you to).
- **When he does ask you to commit, keep commits scoped and separate — never bundle unrelated work.** One logical change per commit: the feature/convention work is its own commit, and **each release is its own separate commit** (don't fold a release into the work that preceded it, and don't combine two releases into one). Any **unrelated uncommitted work** already in the tree is flagged and **left out**, never swept in — the enforcement side of *check for stray uncommitted code* above. When it's entangled in a shared file (a tracker, say), commit only your change and leave theirs in place and uncommitted; never destructively discard his in-progress work to tidy the diff. (His commit-message style isn't pinned yet — follow his lead and ask if unsure, rather than assuming a format.)
- **Deployment pipeline — promote through the chain, never skip.** Code flows `branch → dev → staging → main`, one environment at a time. **NEVER** merge, push, or deploy straight to `main` or `staging` — every change starts either on a work branch or directly in `dev`, then promotes into `staging`, and only reaches `main` last. A PR or push into `main` or `staging` targets the next environment in the chain, never the work branch; if a task implies deploying or merging straight to `staging`/`main`, stop and route it through the chain instead.
- **Migrations live in their own apply-only repo, and are verified forward before merge.** Schema changes go through the dedicated migrations repo (whose only job is to apply migrations) — not mixed into a service's feature work. Before pushing a migration up, run it against a **local Postgres** instance to confirm it applies cleanly; then push to **staging** and verify it there; only then does it reach **main**. Same promote-through-the-chain discipline as code — a migration never lands straight on staging/main unverified.
- **Don't break what works.** Every new implementation must be checked against the existing code it touches or runs alongside — confirm it won't break current behaviour. When editing existing code, or slotting new code in among it, **triple-check** there's no regression, no loss of functionality, and no divergence from the original goal and function: re-read the code you're changing and everything that depends on it, keep existing call sites and contracts intact, and make sure the change still does what it was meant to do and nothing it wasn't.
- **Don't patch the framework to make your code work — work around it in your own code and report it.** When Tina4 (or any library) doesn't do what you need or looks broken, do **not** monkey-patch its internals, subclass-and-swap its guts, or edit the installed package (`.venv` / `site-packages`) — a patch hides the bug from everyone else, silently breaks on the next upgrade, and leaves the next person debugging a framework that no longer matches its docs. Keep any temporary workaround in *your* code with a comment linking the upstream issue, use a supported public API meanwhile, and report the bug so it gets fixed for real. (For Tina4 specifically, this pairs with loading the latest tina4 skill — the mechanics live there; this is the discipline.)

## The response envelope (learn this first)

Every function reachable through a route returns a dict in this shape:

```python
{
    "success": bool,       # did the operation succeed
    "code": int,           # HTTP-style code the endpoint will return
    "msg": str,            # short human message of what was done
    "error": str | None,   # populated only when code is not 2xx
    # ...any extra fields: the actual result, counts, ids, etc.
}
```

The layer above returns `(envelope, envelope["code"])` to the framework — that is *why* `code` lives inside the envelope. Status codes: success → `200` (create → `201`); validation/bad input → `400`; unauthenticated → `401`; forbidden → `403`; not found → `404`; conflict / already-processed → `409`; dependency not configured → `503`; dependency unreachable/"unknown" → `502`; caught exception → `500`. A deliberately skipped queue message returns `success:True, code:200` with `data={"skip_entry": True}`.

Two ways to build it, both valid:

- **Plain dict literal** — older Flask services and any literal-based file:
  ```python
  return {"success": True, "code": 200, "msg": "Availability retrieved", "sku": sku}
  ```
  (Client errors in the body **raise** rather than returning a `400` inline — see the validation/raise rule under House style.)
- **`OperationResult` dataclass** — the default for new / Tina4 projects (and any file already using it). It logs on construction and merges its `data` into the top level:
  ```python
  return OperationResult(success=True, code=200, msg="Font created",
                         data={"font_id": font_id}).to_dict()
  ```

Don't mix the two in one file. Full rules, the error-service contract, the `get_*`/`fetch_*` pairing, and logging: [`references/response-and-errors.md`](references/response-and-errors.md). How uncaught exceptions become the envelope and fire rate-limited notifications: [`references/errors-and-notifications.md`](references/errors-and-notifications.md).

## The layering

**Flask (older):** `route → controller → service → class/helper`. The route handles HTTP + auth + documents the shapes; the controller is a thin connector; the service holds the logic; classes wrap one external system (no DB).

```python
# route (*_routes.py): flask-smorest MethodView, auth, docstring documents request + response
@cylindo_route.route('/cylindo/products/<string:sku>/availability', methods=["GET"])
class CylindoAvailability(MethodView):
    @authenticate_token(roles=["superuser", "admin", "staff"])
    @cylindo_route.response(200)
    def get(self, sku):
        """... docstring documenting the full request + response envelope ..."""
        try:
            return cylindo_controller.request_get_availability(sku)
        except Exception as e:
            return error_service.handle_route_exception(e)

# controller (*_controller.py): thin connector — maps the service envelope to (body, status)
def request_get_availability(sku: str):
    try:
        resp = cylindo_service.get_availability(sku)
        return resp, resp["code"]
    except Exception as e:
        return error_service.handle_controller_exception(e)

# service (*_service.py): the logic; returns the envelope
def get_availability(sku: str) -> dict:
    with db_config.create_db_connection_ro() as conn:          # connection + cursor OPEN OUTSIDE the try
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            try:
                if not sku:
                    raise ValueError("No sku provided")        # client errors RAISE, caught below -> 400
                cur.execute(_SELECT_AVAILABILITY, (sku,))
                row = cur.fetchone()
                if not row:
                    return {"success": True, "code": 200, "msg": "No data for sku", "sku": sku, "available": False}
                return {"success": True, "code": 200, "msg": "Availability retrieved",
                        "sku": row["sku"], "available": bool(row["is_available"])}
            except ValueError as e:
                conn.rollback()
                return {"success": False, "code": 400, "msg": "Could not get availability", "error": str(e)}
            except Exception as e:
                conn.rollback()
                logger.error({"msg": "Could not get availability", "error": str(e)})
                return {"success": False, "code": 500, "msg": "Could not get availability", "error": "Internal Error"}
```

The controller's **only** two legitimate jobs: map the service envelope to `(body, status)`, and optionally wrap the call in a caching layer — plus the standard `try/except error_service.handle_controller_exception(e)` wrapper every controller carries. One controller function per route-reachable service function.

**Tina4 (new):** the controller collapses — routes call operation-class methods that return the envelope directly.

```python
# route (routes/*.py): decorator stack, async (request, response), returns response.json(resp, code)
@noauth()
@middleware(GiftCardManagerAuth)
@get("/api/v1/gift-cards/{gift_card_number}/balance")
async def gift_card_balance(gift_card_number: str, request, response):
    """... docstring documenting the response envelope ..."""
    Log.debug("Route has been hit: .../balance")
    resp = GiftCardOperations().get_gift_card_balance(gift_card_number)
    return response.json(resp, resp["code"])

# operation class (app/classes/*Operations.py): method returns the envelope
class GiftCardOperations:
    def get_gift_card_balance(self, gift_card_number: str) -> dict:
        row = Database().fetch_one(
            "SELECT balance FROM gift_card WHERE number = ?", [gift_card_number])
        if not row:
            return OperationResult(success=False, code=404, msg="Gift card not found",
                                   error="Unknown gift card number").to_dict()
        return OperationResult(success=True, code=200, msg="Balance retrieved",
                               data={"balance": float(row["balance"])}).to_dict()
```

The full layering for both flavours, with the file-by-file structure and the queue-consumer variant, is in [`references/layered-architecture.md`](references/layered-architecture.md).

## House style (apply to every file)

- **Prefer existing, standard, established solutions over custom ones.** Reach for a built-in exception, a standard HTTP code, a shared helper, an established library or pattern before inventing your own. Custom is a **last resort** — taken only once you've checked and nothing existing fits. When you do take a fallback, state the principled default and mark the fallback explicitly as last-resort with the condition that triggers it (as with mock-on-flag, a custom exception, or manual compensation). The exception and status-code rules below are specific instances of this. Make it a reflex *before* you type — climb this ladder and stop at the first rung that holds:
  1. **Does it need to exist at all?** Trace the real code path first — the best change is often none.
  2. **Is it already a built-in / standard?** A built-in exception, a standard HTTP code, the framework's own facility (Flask/Tina4), the central `cast_*`/value helpers — use it before writing one.
  3. **Does the stdlib do it?** (`datetime`, `json`, `hashlib`, `uuid`, …) Reach for it before anything heavier.
  4. **Is it already in this app, or the shared-utilities package?** Reuse the existing service/helper/`OperationResult`/`BaseEnvConfig` — a piece re-implemented instead of imported is a `duplication` finding.
  5. **Can it be the smallest declarative form?** One extractor, one dispatch-dict entry, one guarded config attribute.
  6. **Only now,** write the minimum that works — no speculative options or wrappers.

  **Adding a dependency? Stop.** Every dependency is a liability you carry forever (install weight, version churn, supply-chain surface, one more thing to audit); a small function you own usually beats it. The exception is genuine, risky complexity you must *never* hand-roll — crypto, a wire protocol, a real database driver — where a vetted library *is* the lean choice. (Lazy means less code, never a flimsier algorithm: two options the same size → take the one that's correct on the edge cases.)
- **Section banners (two tiers):** `# ===== MAJOR SECTION =====` for a file's top-level sections, `# ----- Sub-section -----` for groupings within a major section.
- **Service-file layout** (top to bottom):
  1. imports
  2. `# ===== GLOBAL VARIABLES =====` — module-level **hard-coded** things only (env is imported from `env_config`, never re-read here). Put hard-coded constants, SQL constants, and reused clients here, under `# ----- SQL -----` / `# ----- CLIENT -----` sub-sections as needed. Don't *create* a logger here: Flask **imports** the shared logger from the logging-config module, Tina4 uses `Log`.
  3. `# ===== FUNCTIONALITY =====` — the public functions; sub-sections as needed.
  4. `# ===== UTILITY =====` — private helpers; sub-sections as needed.
- **Private helpers** are prefixed `_` (`def _xxx(...)`) and live under `# ===== UTILITY =====` at the bottom. When that section grows too big, extract it to a sibling helpers file named after the folder the service lives in — e.g. a service in `printing/` → `printing_helpers.py`. For a large domain feature this becomes a small cluster in its own folder: a `<domain>_core_service.py` plus sibling `<domain>_helpers.py`, `<domain>_sql_helpers.py` (extracted SQL), and `<domain>_values.py` (constants) — as the multi-filter feature is split.
- **SQL:** either module-level `_UPPER_SNAKE` string constants (preferred for reused/bulk queries) **or** inline triple-quoted in the function — both appear; keep a file internally consistent.
- **DB access:** Flask — `with db_config.create_db_connection_ro()/rw()`, `%s` params, `commit` on success / `rollback` in the `except`. Tina4 — `Database()` with `fetch_one/fetch_all/execute/commit` and `?` params. **Fetch explicitly** — `fetch_one` / `fetch_all` (Tina4) or `cur.fetchone()` / `cur.fetchall()` (Flask), never a vague general `fetch`; the call says up front whether you expect one row or many. And when exactly one row is wanted, say so **in the query** with `LIMIT 1` paired with `fetch_one`/`fetchone` — don't pull a set and take `[0]`.
- **Keep a multi-step write in one transaction** where you can — straight SQL lets you commit once at the end and `rollback` everything on failure. Only when that isn't possible (ORM calls that each commit on their own) do you fall back to **manual compensation**: if a later step fails after an earlier one already wrote, explicitly undo the earlier write (e.g. delete the row you created) and return the failure.
- **Open connections/cursors *outside* the `try`.** The `with ...create_db_connection...()` and the `with conn.cursor(...)` go above the function's `try`, so the `except` can `conn.rollback()` cleanly and a connection failure surfaces at the controller level (which always alerts) rather than being swallowed as a `500` inside the function. The cursor may sit inside the `try` when that genuinely reads better — situational awareness, not a hard rule.
- **Logging:** Flask — **import** the shared logger (`from config.logging_config import logger`); do not create a per-file logger. Tina4 — use `Log` from `tina4_python.debug`; nothing to create or import beyond `Log`. A log call is **either a one-liner** (`logger.error("Could not reach X")`) **or structured** when it carries data — Flask passes a **dict** `{"msg": ..., "error": str(e)}`, Tina4 passes a **message + kwargs** `Log.error("msg", error=str(e))` (`Log` takes no dict). **Don't add a `location` key** — the shared logger already stamps the call site (the function name) onto every line, so hand-setting `location` only duplicates it. Never hand-build a `"msg: …, error: …"` string. Keep the log `msg` aligned with the envelope `msg`.
- **Don't comment code — make it read without comments.** Write code that *flows*: good names, small functions, clear structure, so it's understood on its own with no narration. The **only** reason to add a comment is when a section's *reasoning* is needed for the code to make sense — the *why* the code itself can't carry: a deliberate divergence from the obvious approach, a deliberate simplification (name its ceiling and the upgrade path — `# returns the first match only; add pagination when this list can exceed one page`), a business rule that isn't visible in the logic, a safety guard ("do NOT downgrade data on an unknown/unreachable result"), or a decision that came from a real incident. Never narrate *what* the code does — if a comment is restating the code, delete it and let the code speak. (Section banners and a constant's schema comment are structure/documentation, not narration — those stay.)
- **Docstrings always, and at least 3 lines**, in **reST `:param:` / `:return:`** style (both flavours). Every function gets one, even if it only states what it does — never a bare one-liner; go longer when a longer explanation genuinely helps.
  ```python
  def get_availability(sku: str) -> dict:
      """
      Returns stored availability for a sku.
      :param sku: the product sku to look up.
      :return: the response envelope {success, code, msg, error, available}.
      """
  ```
  **Endpoint docstrings are the deliberate exception — make them exhaustive:** still `:param:`/`:return:`, but spell out the accepted request fields (list + nested shape) and the full response shape (the `{code, data: {envelope}}` wrapper), since the route docstring *is* the API documentation.
- **Section banners are not rigid for helper files.** The four-part `imports → GLOBAL VARIABLES → FUNCTIONALITY → UTILITY` layout is for service files. A helper file that collects many unrelated helpers is grouped however reads best — the only firm rule is that major sections get `# ===== = =====` banners and sub-sections get `# ----- - -----`.
- **Config — class vs module depends on whether anything inherits it.** Use the class only when there's a shared base to inherit from; otherwise a module is simpler (a module is already a namespace, so a class of only class-attributes earns nothing when nothing subclasses it).
  - **Single-service repo** (most Flask / Hertex work) → a module-level `config/*.py` (`env_config`), variables grouped under banners.
  - **Multi-service project with a shared utilities package** → a `BaseEnvConfig` **class** in the shared package, subclassed per service as `class EnvConfig(BaseEnvConfig)` adding its own settings. Group attributes under `# ----- SECTION -----` banners; compose derived URLs as guarded class attributes (`X_URL = f"{BASE}/..." if BASE else None`).

  Either way the typed readers are the **shared, public** `get_env_str/bool/int/float` family, each just fetching the raw env string and handing it to the one central casting module (see the value-helpers bullet) — coercion lives in exactly one place. Normalise URL envs with `.rstrip("/")` so a trailing slash doesn't matter.
  ```python
  # shared env_helpers — public, delegate to the central cast module (single source of truth)
  def get_env_int(name: str, default: int | None = None) -> int:
      return cast_to_int(os.getenv(name), default)   # default=None + unset -> raises
  ```
- **No work at import time; no secret-shaped defaults.** Open DB / cache / S3 / HTTP clients **lazily** (on first use or an explicit `connect()`), never at module import — an import-time connection fails silently without creds and couples importing the module to the environment being up. And never give a credential env a real-looking default (`DB_PWD = "pass"`): default a secret to empty/`None` and let it fail loudly if unset.
- **Validate input up front, in dedicated extractors.** Parse the request through an `extract_<slice>_from_data(data)` family — each pulls one slice, applies defaults / allowed-values / admin gates — orchestrated by a single `validate_and_extract_*` gate that returns the parsed bundle before any work runs. Authz-bearing filters (e.g. `item_group`) are **force-defaulted** so a client can't override them.
- **Filtered / list / search reads are `POST` with a JSON body — not `GET` with query params.** A single-item fetch (`/preview`, `/{id}`) stays `GET`; anything that lists, filters, searches, or paginates is a `POST` whose JSON body carries the filters plus `page`/`limit` as real ints (no query-string casting). Tolerate an empty body so a bare `POST` returns the defaults: `data = request.get_json(silent=True) or {}`. (Matches the existing `used-files` / `file_usage` convention.)
- **Look up a single row on its business/natural id, not a surrogate row id,** when a DB unique invariant guarantees exactly one match. Prefer `WHERE category_id = %s::uuid AND override_category_id IS NULL` (backed by a unique index) over threading a surrogate `archive_id` through the layers — change it consistently route→controller→service.
- **Client errors *raise*, they never return a `400` inline.** Validation — and the `extract_*_from_data` helpers — `raise` for bad input, and the function body ends with **one ordered catch ladder** that maps the exception to a code, so each function has a single place where errors become the envelope:
  ```python
  try:
      settings = validate_and_extract_search_data(data)   # helpers raise ValueError / PermissionError
      ... # the work
      return {"success": True, "code": 200, "msg": "...", ...}
  except PermissionError as e:
      return {"success": False, "code": 403, "msg": "...", "error": str(e)}
  except ValueError as e:
      return {"success": False, "code": 400, "msg": "...", "error": str(e)}
  except Exception as e:
      logger.error({"msg": "...", "error": str(e)})
      return {"success": False, "code": 500, "msg": "...", "error": "Internal Error"}
  ```
  Specific exceptions come **before** the catch-all `Exception`; only the `500` branch logs and masks (the `400`/`403` carry the real `str(e)` — it's the client's own bad input). This is the one way, in every file.
- **Mask a 500's real error on the way out — never leak it from an endpoint.** The real `str(e)` always goes to the log (and notification); only the outgoing `error` is masked to `"Internal Error"`. **Plain-dict / Flask code masks inline** (the `except Exception` returns `"Internal Error"`, and `error_service` does too); **`OperationResult` code** relies on `to_dict(mask_internal_error=...)`, whose **default is derived from `ENVIRONMENT`** — it masks in production and keeps the real error in `dev`/`staging` — so you rarely pass it. Pass `mask_internal_error=True`/`False` explicitly only to override the environment default (e.g. an internal caller that needs the real error regardless). `400`/`403` are never masked.
- **Reach for an existing exception before defining your own.** Use a built-in exception type wherever one fits (`ValueError` for bad input, `PermissionError` for forbidden, `KeyError`, `TypeError`, …). Only after you've genuinely checked and no existing exception expresses what you need do you write your own (`class MyError(Exception)`) — a last resort, not the default. (E.g. the queue consumer's `ConsumerCrash`, raised to force message redelivery, is justified only because no built-in says "crash to redeliver".)
- **Use the standard HTTP status codes — never invent one.** The envelope `code` is always one of the known set (`200`/`201`, `400`, `401`, `403`, `404`, `409`, `500`, `502`, `503`); pick the closest existing code, never a made-up number.
- **Prefer a dispatch dict over a long if/elif** when selecting a builder/handler by key (e.g. `{(True, True): _promo_published_from, ...}`, `TOPIC_DATA = {topic: {...}}`) — but only where it genuinely reads better; a plain `if/else` is fine when it's clearer.
- **Classes follow the same house style** when one is used (operation classes, API-client classes): top-level `# ===== OBJECT FIELDS =====` declaring typed attributes, `# ===== CORE =====` holding `__init__`, then `# ----- sub -----` banners grouping the methods (`# ----- PUBLIC FUNCTIONS -----` / `# ----- PRIVATE FUNCTIONS -----` / `# ----- INTERNAL OPERATIONS -----`), with `_`-prefixed private methods. For Tina4 operation classes specifically: **config and required-field lists are `UPPER_SNAKE` class constants** (`ENDPOINTS`, `REQUIRED_FIELDS_*`); **`__init__` grabs `self.db = Database()`** and composes sibling Operations; the **route instantiates the class fresh per request**; **variant flows subclass + `super()`** (`ShopifyGiftCardOperations(GiftCardOperations)`); and a private **`_error_result()`** rolls back and returns the failure envelope (`OperationResult(..., levels_back=1)` so the log still names the real caller). Note the preference, though: for domain logic Schalk generally lands on **module-level functions over a class** (the multi-filter feature was deliberately moved from a class to a service module) — reach for a class only where it genuinely fits (wrapping one external system, an operation-class entry point).
- **Prefer straight SQL over ORMs.** Hand-written SQL is the default for data access; ORM models are used only where they already exist or the framework pushes you to them. When an ORM model *is* used, the shape is `table_name = "schema.table"`, callable `default=lambda: …` for computed defaults, and a hand-written `to_dict(include=None, case="snake")` that enriches with related/computed data. (Straight SQL also lets you keep a multi-step write in one real transaction — see the DB note above.)
- **Import ordering:** stdlib → third-party → framework (`tina4_python.*` / `flask`) → local (`src.*` / `config.*`), with a blank line between groups.
- **Shared value helpers, not re-implementations — one central casting module.** Common coercions live in a single casting module and are the one source of truth: `cast_to_bool(value, default=False, raise_invalid=False)` (TRUE `{"true","t","1","yes","y","on"}`, FALSE `{"false","f","0","no","n","off"}`, case-insensitive/trimmed; unknown tokens return `default`, or raise `ValueError` when `raise_invalid=True`) and its int/float siblings, plus JSON-safe coercion, snake_case key conversion, and bounded pagination extraction. **Everything that reads a typed value routes through here** (DRY): the env readers (`get_env_bool`/`get_env_int`/…) and the request-param readers (`get_param_bool`/`get_param_int`/… off `request.params`, URL-decoding + stripping) both just fetch the raw string and hand it to the central cast, so if you have a `get_env_bool` *and* a `get_param_bool` they share one `cast_to_bool`. **Re-implementing one of these is a finding** (duplication → extract to the shared helper).
- **Don't "fix" these deliberate habits:** handler/class/function names reused across a file (registration is decorator-driven, so it's harmless); `verify=False` + long `timeout=(10,300)` on **internal-only** integration calls; `SAST = ZoneInfo("Africa/Johannesburg")` baked in as a module-level default timezone; a live `os.getenv` kept on purpose as a **runtime feature toggle** (read live inside the function so `monkeypatch.setenv` tests can flip it — e.g. a cache-enabled flag). Ordinary settings still come from `env_config` (a cloned env read in a service file is convention-drift to remove), but an intentional live toggle isn't drift.
- **Naming:** Flask files `*_routes.py` / `*_controller.py` / `*_service.py`; controller fns `request_<verb>_<noun>`. Operation classes `*Operations`, auth middleware `*Auth`. Group by domain in subfolders. **Spell names out in full, descriptive words — never cryptic abbreviations.** `calculate_outstanding_balance()` / `get_item_groups_for_source_from_cache()`, never `calc_bal` / `get_igs`. The "less code wins" discipline above is about *lines of code*, not names: a name reads as exactly what it holds or does, however long that makes it.
- **Dev-meta lives in dot-prefixed folders.** Anything the running program doesn't need — findings, plans, reviews, docs, design/proposal material — goes in a hidden `.`-prefixed folder (`.findings/`, `.plan/`, `.plans/`, `.reviews/`, `.docs/`, `.DEVELOPMENT/`). The app runs without them, they can be excluded from deployed images, and the leading dot sorts them to the top of the file index where they're easy to track. (`.findings/` is the one that's committed and shared — see its workflow.)
- **Safety first on destructive ops:** guard mass updates/deletes (refuse to deactivate everything when an upstream returned nothing; protect reserved keys before delete).
- **On an authz / role-lookup failure, don't guess access — raise and let the queue redeliver.** When a role or item-group lookup hits a genuine error (DB/connection), neither fail **open** (return all groups / grant access) nor fail **silent** (return `[]`, which skips the message *and* commits the Kafka offset → a dropped update): let the error propagate so `process_*` → `500` → the consumer's `ConsumerCrash` forces redelivery (offset uncommitted). Keep a *legitimate* empty result (a source genuinely linked to nothing) distinct from an error. A **cache** error is the exception — swallow it and fall through to the authoritative DB (a Redis blip must force an uncached read, not a drop); never cache an empty list.
- **Idempotency on must-not-repeat operations:** for work that must not run twice for the same input (processing a payment, applying a transaction with a client reference, creating a record with a unique business key), check first whether a record with that reference/key already exists and return `409 "already processed"` instead of redoing it — protects against double-clicks, client retries, and redelivered queue messages.
- **Every service exposes a lightweight health-check endpoint.** A cheap, unauthenticated route the platform/load-balancer can poll for liveness/readiness — it returns fast and touches only what's needed to prove the service (and its critical dependencies) are up, in the usual envelope shape. (Confirm the exact route + shape against the service's own existing health route; the framework mechanics for it live in the tina4 skills.)
- **Multi-service projects: one shared utilities package.** When a project is several services (not a single repo), the cross-cutting pieces live in one installable package (e.g. `healio_utilities`) that every service imports (`from healio_utilities...`): `OperationResult`, the `BaseEnvConfig` base, the env/param/cast helpers, cache + auth helpers, the queue producer/consumer base, shared middleware, and ORM base entries. A piece **copied into** a single service instead of imported from the shared package is a finding (duplication). Single-service projects don't need this — keep the pieces local.
- **Tina4 auth middleware: one roles-parameterized `RoleAuth`.** Prefer a single `RoleAuth` middleware instantiated with the roles a route accepts — `@middleware(RoleAuth(["superuser", "admin", "user"]))` — over a separate bare `*Auth` class per role-set. `before_auth` short-circuits `OPTIONS` with a `200`, delegates to the shared `authenticate_header(header, roles, request)` (which returns the envelope), and an **empty roles list means "any authenticated user"**. (Per-purpose `*Auth` classes like `GiftCardManagerAuth` are the older shape; `RoleAuth([...])` is the current one.)
- **Gate by who it's for: roles for a group, ownership for an individual.** Two tiers of access control, used together. When something should only be touched by a *kind* of person, role-gate it (`RoleAuth([...])` / `@authenticate_token(roles=[...])`). When it's tied to a *specific* person, add an **ownership check at the route level** on top of the role gate — confirm the authenticated user actually owns the record before acting, returning `403`/`404` when they don't (e.g. the Hertex shopping-cart service's cart-managing routes do a "do you own this cart?" check). The role gate is coarse; the ownership check is the per-record authz the role can't express. Object-level authz is **not optional** just because the route already passed a role gate.

Auth (JWT/Keycloak + Redis token cache, both flavours) and role-scoped Redis caching patterns: [`references/auth-and-caching.md`](references/auth-and-caching.md). Four caching rules to keep straight: **key by what the data actually varies on** (role-bucket only genuinely role-varying data; role-invariant static data gets a flat `{realm}:<thing>:{id}` key); **cache only staleness-safe data** (never pricing, stock, or signed/expiring URLs — recompute those per request); **give each cache its own TTL env var**, even when the value matches another's; and **scope invalidation to the affected key families**, never a blanket `invalidate_all`. Detail in the reference.

## Findings workflow (raise things you notice)

While doing any task, if you spot something outside the immediate request, raise it instead of silently fixing or ignoring it. See [`references/findings-workflow.md`](references/findings-workflow.md). In short:

- Each finding is its own markdown file in `.findings/raised/`, named `{date}_{time}_find-descriptive-name.md`.
- When resolved, move it to `.findings/resolved/` and note the fix date/time at the top.
- `.findings/` **is committed** so every developer can see raised and resolved findings.
- Types (an **open** list — raise under the closest fit, or a new type, rather than forcing or dropping it): **bug**, **duplication**, **simplification**, **efficiency**, **convention-drift** (breaks the house style — no envelope, logic in a controller, inline `400`, hand-built log string), **security**, **data-integrity** (e.g. a new table with no primary key), **tests-needed**. Cross-link related findings.
- **Reviewing a change:** anything in the review you deliberately **don't** do is a potential finding — raise it (or record why you dismissed it), don't let it vanish. And **never bundle a repo-wide cleanup into a feature or review task** — scope the fix to the code you're changing and raise a *separate* finding for the sweep, spelling out a safe discriminator (e.g. only strip a `"location"` key immediately followed by `"msg"`).
- **Don't rubber-stamp — review on the merits.** Reviewing anyone's change (a PR, a prior step, your own work), call out anything that lacks logic or common sense, with the sensible alternative — a symptom-not-cause fix, a test that asserts nothing real, a workaround where the real fix is cheaper. Treat "it's broken / can't run / blocked" as a **claim** until you've reproduced it, and **qualify every claim to exactly what you checked** ("passes on the Postgres path; not run against SQLite"). Never report a green you didn't reason about.

## Documenting a project (`.READMEs`)

Two levels, both using index files, `###### [<---back](../README.md)` back-links, and tables:
- **A central docs repo** — a top `README.md` index → a `READMEs/` tree, each topic folder with its own `README.md` index, each service folder carrying `README.md` + `functionality.md` + `kafka.md` + `env.md`.
- **A per-service `READMEs/`** inside a service repo (`architecture.md`, `configuration.md`, `development.md`, `kafka-topics.md`, ...).

Details and templates: [`references/readmes-structure.md`](references/readmes-structure.md).

## Workflow for a typical "add an endpoint" request
1. **Set up** — `git pull`, check for stray uncommitted changes, identify the flavour (Flask vs Tina4), and load the Tina4 skill if it is Tina4 (see Working process).
2. **Logic** — write the service/operation-class method; return the envelope; guard destructive paths.
3. **Flask only — controller** — add the `request_<action>` connector returning `(resp, resp["code"])`.
4. **Route** — add the handler with auth, a docstring documenting request + response, returning via the framework's response. A list/filter/search endpoint is `POST` with a JSON body (`request.get_json(silent=True) or {}`); a single-item fetch is `GET`.
5. **Tests** — add or extend the pytest suite for the new service/operation logic (and a regression test for any bug fixed along the way). Always write tests.
6. **Verify** — layering intact, envelope returned everywhere, banners/naming/logging/params consistent with the rest of the file. Triple-check anything you edited or slotted into: no regression, no lost functionality, no divergence from the goal — existing call sites and contracts still hold.
7. **Findings** — raise anything noticed in passing into `.findings/raised/`.

## Suggestions & open questions
Tracked in `SUGGESTIONS-AND-QUESTIONS.md` in this skill's **workshop** (its `development/` folder in the skill-manager project), not shipped with the skill. Add to it whenever you notice a gap while maintaining the skill.
