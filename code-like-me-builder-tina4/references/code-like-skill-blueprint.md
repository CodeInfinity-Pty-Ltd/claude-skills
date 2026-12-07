# Blueprint: what a code-like-{name} skill captures

The dimensions of a developer's **code style** worth capturing, across domains - **backend** (the richest), **frontend**, **infra/devops**, and **data**. Use this as a **checklist** when scaffolding and growing a `code-like-{name}` skill - but only fill a dimension once you've seen it in their real code. Leave the rest as open questions.

Not every project needs every dimension; capture what they actually have an opinion about.

**Tina4 default if silent.** In this builder, each dimension also carries a **Tina4 default** - what to seed when the person has *no demonstrated preference* for it. Capture **their** way whenever their code shows one (it always wins); seed the Tina4 default only in the gap, mark it `🎚️ Tina4 default (seeded - adopt or override)`, and confirm it. The paradigms behind these defaults, and the one rule that governs them, are in [`tina4-paradigms.md`](tina4-paradigms.md). The security floor is the one dimension seeded as `🔒` even in silence.

## SKILL.md shape (the map)
- **Frontmatter** - `name` = folder name; `version` (semver, kept in step with the marker line); a `description` that says *when* to use it, names triggers, and states exclusions (what it does NOT cover - e.g. other domains, other people's styles, visual/product design, non-coding work). **Keep the description YAML-safe** - no `#` (a YAML comment indicator) and no `: ` (colon-space); these break the value so claude.ai's uploader reports "No description found". Backticks are risky too, so prefer plain text. (Braces and em-dashes upload fine. The packager checks this.)
- **Overview** - their core organising idea (e.g. a layering, a uniform return shape).
- **Skill-active marker (optional)** - a short `> <emoji> **Skill-active marker.** begin every reply with the marker and the skill version - \`<emoji> v<version>\`…` callout: the emoji plus the skill's current version (kept in step with the `version:` frontmatter), so the developer sees both that the skill is active and which version is guiding the work (like Tina4's 🤖). Ask them for a preferred emoji; skip it if they have none.
- **When to use / not** - the situations it fits.
- **The layering / architecture** - how code is organised end to end, with a tiny distilled example per layer.
- **House style** - the per-file rules (below), as short bullets.
- **Workflow** - the steps for a typical task.
- Pointers to `references/` for depth.

## Dimensions to capture

Pick the **domain pack(s)** that match their stack, and always apply the **universal** dimensions. Only fill a dimension once you've seen it in their real code.

### Universal (any domain)
- **Stack & flavours** - language, framework(s), and whether older vs newer projects differ (two "flavours" is common); which is the default for new work. *Tina4 default if silent:* decisions-before-code - name and record the stack choices in a short root decision doc + an ADR per significant one before scaffolding.
- **Architecture / organisation** - how code is organised end to end, the layers/boundaries, and the one rule that ties them (who may do or return what). The domain-specific shape lives in the pack below. *Tina4 default if silent:* convention over configuration (location is config), thin entry points over a service layer, the smallest declarative form.
- **Error handling** - how expected vs unexpected errors are signalled (raise vs return), the catch structure, status/result conventions, whether and where errors are masked. *Tina4 default if silent:* a safe production error - full detail to the log, never leaked to the response (`🔒`, part of the security floor).
- **Logging** - which logger, how it's obtained, structured vs one-line, what fields. *Tina4 default if silent:* structured logs, never secrets/PII/tokens in a log.
- **Naming** - file suffixes, function/class/component naming patterns, private markers, constants. *Tina4 default if silent:* verbose, fully-spelled-out descriptive names; lean logic, full names.
- **File & section layout** - section banners / comment conventions, the order of sections in a file, when to split into helper files.
- **Validation** - where and how input is validated (inline vs extractors/schemas), what it raises or returns. *Tina4 default if silent:* validate at the boundary.
- **Config** - env / settings handling, typed helpers, grouping. *Tina4 default if silent:* secrets in env, never in code, logs, or URLs (`🔒`).
- **Testing / fixtures / mocks** - where test code lives, how fixtures/mocks are built, any feature-flag fallbacks. *Tina4 default if silent:* tests first, real dependencies, positive AND negative, proven by mutation, a regression test per bug, zero skips - never seed mock-heavy testing.
- **Comments & docstrings** - when a comment is warranted, docstring / JSDoc style and minimum.
- **Documentation** - how they lay out project docs/READMEs. *Tina4 default if silent:* a plan-driven layout - a master plan over one plan per unit of work (Scope / Spec / Tests / Bugs / Commits / Status).
- **Findings / review workflow** - how things noticed-in-passing are recorded (e.g. a committed `.findings/` folder). *Tina4 default if silent:* fix-on-discovery for cheap safe fixes; the completeness net as the per-feature review gate.
- **Working process** - git habits, how much to ask vs proceed, "don't break existing", how they want to collaborate. *Tina4 default if silent:* infer the outcome, state it, proceed (ask first only when a wrong guess is expensive/irreversible); the reuse ladder; promote through environments, never skip; honest, terse, tradeoff-naming voice; the working reflexes.
- **Work tracking (via an MCP work-tracker)** - whether the person tracks work in a tool with an MCP (cards/tickets) and their habits around it: find-or-raise the item before starting, keep it current as you go, name a work key in commits/PRs/handoffs, how findings map to cards. Concrete default - a **Code Agility** team tracks work as cards in **Agile Admin** via the `agile-admin` MCP; seed the generated skill with [`agile-admin-tracking.md`](agile-admin-tracking.md), which covers both **connecting the MCP** and **creating/managing cards**. *Tina4 default if silent:* **none** - this is a **company practice, not a Tina4 paradigm**; seed it only where the person actually uses Agile Admin, tag it `🎚️` (adopt or override), and capture their own tracking habits where they differ.
- **Degrees of freedom** - whether the person tiers their rules by how inviolable each is. *Tina4 default (seed this almost always):* the three tiers - 🔒 non-negotiable / 🎚️ default-with-reason / 🧭 judgement - tagging every convention in the produced skill.
- **Skill pairing / framework deference** - which other skills this one pairs with and defers to. When the stack has a framework with its own skills, bake in: load the latest of those skills and defer framework mechanics to them, with the person's conventions governing on top. Concrete default - a **Tina4** stack defers routing, the ORM, `Database`, and middleware wiring to the `tina4-*` skills, and grounds against the live API/source rather than memory. Generalise to any framework that ships its own skill. *If the stack has **no** framework with its own skill* (plain Python, a bare script), this dimension is inapplicable - don't seed a deferral; keep it as a dormant note (adopt-and-defer if a framework is added later), and say plainly that the framework-specific Tina4 layer doesn't engage here.

### Backend pack (the richest - Flask, Tina4, Django, Rails, Node APIs, …)
- **Return / response conventions** - the shape functions return (a uniform envelope? a dataclass? plain values?), and when a function returns a rich result vs a bare `bool` vs raises. *Tina4 default if silent:* no strong Tina4 opinion here beyond "one consistent shape across the app" - this is usually the person's most distinctive captured convention, so lean hard on theirs.
- **SQL / DB** - query style (constants vs inline), connection/cursor/transaction handling, params, ORM vs raw SQL preference. *Tina4 default if silent:* parameterised queries only (`🔒`); a schema change goes through a migration with a rollback; idempotent writes (no double-charge on a retry).
- **Auth / access / caching** - auth mechanism, role handling, caching keys/TTL/invalidation. *Tina4 default if silent:* auth on every write path, secure by default - never bypass the guard to silence an error (`🔒`); cache only where a hit is measured, a queue only with a consumer.
- **Queues / integrations** - producer/consumer patterns, retries/backoff, idempotency, redaction/PII. *Tina4 default if silent:* idempotent consumers, a dead-letter for jobs, no secrets/PII in logs, outbound calls through one consistent client with timeouts.

### Frontend pack (React, Vue, Svelte, tina4-js, …)
- **Component structure & boundaries** - how components are split (container vs presentational), file co-location.
- **State management** - local vs shared state, the store/signals approach, where side effects live.
- **Data fetching / API client** - how the UI talks to the backend (client wrappers, caching, loading/error states).
- **Styling** - the approach (CSS modules, utility classes, design tokens), theming, conventions.
- **Routing & structure** - route layout, lazy-loading, page vs component organisation.
- **Build / bundling** - the toolchain and conventions around it.

### Infra / DevOps pack (Terraform, Helm, Kubernetes, CI pipelines, …)
- **IaC structure** - modules / stacks / charts layout, what's parameterised, reuse boundaries.
- **Environment & secret handling** - per-env config, where secrets live and how they're injected.
- **Pipeline / CI conventions** - stage layout, what gates what, job naming.
- **Resource naming & tagging** - naming schemes, labels/tags, ownership metadata.
- **State & rollout** - remote state management, deploy/rollout patterns, promotion between environments.

### Data pack (dbt, Airflow, Spark, ETL/ELT, …)
- **Pipeline / DAG structure** - how jobs/models are organised and depend on each other.
- **Transformation / SQL style** - model/query conventions, naming, CTE vs subquery, layering (staging / marts).
- **Schema & model conventions** - table/column naming, typing, tests on models.
- **Orchestration** - scheduling, retries, idempotency of jobs.
- **Data testing / quality** - where data tests / quality checks live and how they're expressed.

These packs are starting checklists, not limits - add a dimension the moment their code shows one a pack missed, and capture only what they actually have an opinion about. The **frontend / infra / data** packs share the same seeding rule: where the person is silent, seed the cross-cutting Tina4 paradigms that apply to any domain - the completeness net (every state, edge, failure, concurrency), tests-first with real dependencies, the reuse ladder, security by default, and the degrees-of-freedom tiering. Their full statements are in [`tina4-paradigms.md`](tina4-paradigms.md). Frontend-specific Tina4 leanings worth seeding when silent: one owner per piece of DOM and state, server-rendered pages by default with reactive islands only where a page needs them.

## House-style and working principles to carry in
Every code-like-{name} skill should bake in the same meta-principles (adapt the specifics to the person):
- **The person's way wins; seed Tina4 only in the gaps** - the governing rule of this builder. A captured rule always outranks a seeded Tina4 default; a seeded default is marked as seeded and is replaced the moment their code shows a real way ([`tina4-paradigms.md`](tina4-paradigms.md)).
- **Tag every convention with a degrees-of-freedom tier** - 🔒 / 🎚️ / 🧭 (seeded defaults are 🎚️; the security floor is 🔒).
- **Prefer existing / standard over custom** - the Tina4 reuse ladder is the full form (framework built-in → scaffolder → stdlib → already here → smallest declarative form → only now, minimal code; question every import).
- **Ask, don't assume**; many decisions → a fillable list.
- **Living skill** - keep learning their style; verify against real code before encoding; resolve conflicts by recency + authority.
- **Pair with framework skills; don't duplicate them** - defer framework mechanics to that framework's own skills (Tina4 → the `tina4-*` skills), with the person's conventions governing on top.
- **Session-end capture prompt** - the generated skill should, when a working session is **wrapping up** (the developer signals they're done, or will start a new agent / close the session), **offer once** to run `code-like-me-builder-tina4` to analyze the session and fold any new conventions into itself, so learnings aren't lost when the context closes. (Add this as a Working-process bullet in the generated `SKILL.md`.)
- **Don't break what works** - triple-check edits.
- **They control git and releases.**

## Examples model
Teach through **distilled, generic examples** written into `SKILL.md`/`references/`. Keep their real code out of the skill - it lives in `example-files/` as dated reference material (see [`maintaining.md`](maintaining.md)). This keeps production code, URLs, and secrets out of anything shippable.
