# The Tina4 paradigm layer

This is what makes `code-like-me-builder-tina4` different from the plain builder. It is **not** a guide to coding in any one language - it carries no `@get` decorators, no `Database()` calls, no framework syntax. It is the **language-agnostic engineering mindset** distilled from the whole Tina4 skill family (`tina4-architect`, `tina4-maintainer`, `tina4-developer-*`, `tina4-cli`, `tina4-js`, `tina4-design`, `tina4-seo`, `tina4-a11y`, `tina4-test-plan`), turned into a **default paradigm set** you seed into a `code-like-{name}` skill.

## The one rule that governs the whole layer

> **The person's own demonstrated way always wins. Seed a Tina4 paradigm only where they are silent.**

For every dimension in the [blueprint](code-like-skill-blueprint.md):

1. **They have a demonstrated principle** (you can see it in their real code, or they state it) → capture **theirs**, verbatim to their style. Tina4 does not override it. If their way *contradicts* a Tina4 **paradigm this layer actually carries** (one of the named paradigms below), record **their** way as the rule and note the Tina4 alternative only as a dismissed option in `SUGGESTIONS-AND-QUESTIONS.md`. A choice that is a **framework mechanic**, not a paradigm - ORM vs raw SQL, which template engine, a specific decorator - is **not** something this layer has an opinion on (those belong to the framework's own skills), so there is no seeded default to "dismiss"; just capture their way and move on.
2. **They are silent** - greenfield with no established pattern, no opinion yet, or a dimension their code hasn't exercised → **seed the Tina4 paradigm** as the default, and **mark it as a seeded default, not a captured rule** (see tiering below). Confirm seeded defaults with them - a fillable approve/pick/comment list - rather than silently baking them in.
3. **Unsure whether they have a principle** → ask; don't assume silence, and don't assume the Tina4 default. An open question in `SUGGESTIONS-AND-QUESTIONS.md` beats a guess in either direction.

Mark every seeded paradigm in the generated `SKILL.md` so its origin is honest - e.g. `🎚️ Tina4 default (seeded - no demonstrated preference yet; adopt or override)`. A seeded default is a starting point the person can overwrite the moment their code shows a different way; it is never presented as "how you code".

## The meta-paradigm: three-tier degrees of freedom

The single most portable Tina4 habit, and the backbone of this layer. **Every rule carries a weight.** Structure a `code-like-{name}` skill's conventions in three tiers, and tag each one:

- 🔒 **Non-negotiable** - never skipped, however small the task. (A captured rule the person treats as inviolable; or a Tina4 safety floor like parameterised queries and auth on writes.)
- 🎚️ **Default with a reason** - followed unless this case genuinely differs; depart deliberately and say why, never by drift. (Most seeded Tina4 paradigms live here.)
- 🧭 **Judgement** - read the task and choose; the rule gives the heuristic, the coder reads the situation.

Seeding this tiering costs nothing and makes every other convention legible: the agent knows what it may bend and what it may not.

**Tiering captured rules (not just seeded defaults).** Seeded Tina4 defaults are 🎚️ (the security floor 🔒). A rule **captured from the person** does not get a tier by guesswork: **ask them which tier it sits at**, or read it from how they treat it in their code - a signature convention they never break is their own 🔒, a strong-but-flexible habit is 🎚️, a situational choice is 🧭. When a security-floor item (parameterised queries, auth on writes, a safe production error, secrets in env) is one the person **already practises**, record it as a **captured rule that satisfies the floor** - not as a seeded default; the floor is met by their own way, so there is nothing to seed or confirm there.

## The paradigms (seed these where the person is silent)

Each is stated as a portable paradigm, then **how to seed it**. None names a language feature.

### 1. Simple. Fast. Human.
The overarching philosophy: code should be intuitive, require the minimum, and just work. Less code wins - but names stay **verbose and descriptive** (`calculate_outstanding_balance`, never `calc_bal`). Lean logic, spelled-out names.
*Seed:* make "fewest lines, fullest names" the default house-style note, and "the simplest thing that works" the default bias.

### 2. Decisions before code
The choices a project rests on - stack, storage, auth, sessions, cache, queue, realtime, deployment - get **named, recorded, and pinned** before scaffolding. Choices made in-flight drift; choices written down up front stay. Record them in a decision file at the project root, with an ADR for each significant one (supersede explicitly, never edit history).
*Seed:* if the person has no decision record, default the generated skill to "name the stack decisions in a short root decision doc + ADRs before building", as a 🎚️ default.

### 3. Features come from journeys, not imagination
Map the **user goals** (results, not features), then one **journey** per goal (numbered steps, entry → done, with every exit named), then the **system flow** (how a request travels, every boundary crossing marked). Two-way traceability: every journey step maps to a feature, every feature maps to a journey step. An orphan on either side is a planning bug.
*Seed:* default a "trace every unit of work back to a user goal" working-process rule; offer the journeys/flows discipline for complex builds.

### 4. The completeness net - nothing un-addressed by silence
The happy path is the easy 20%. For every feature, answer (don't skip): every screen/result **state** (empty, loading, error, partial, permission-denied), every **edge** (abandon, refresh, double-submit, expiry, two actors at once), **authorization on every entry point** (not just login), **data lifecycle** (validate at the boundary, a migration per schema change + rollback, soft vs hard delete), **failure & resilience** (what the user sees when a dependency is down, timeouts, idempotent writes, dead-letter), **concurrency** (the race that duplicates or double-spends), **observability** (structured logs, a health check, a safe production error that never leaks internals), **security**, **scale** (never an unbounded list; paginate; kill N+1), **the exit** (graceful shutdown, migrations on deploy, a backup). Each answered becomes work, an ADR, or an explicit "N/A because …".
*Seed:* bake the net in as a **default review/acceptance checklist** the produced skill walks before calling a feature done. This is often the highest-value thing to seed.

### 5. Plan-driven workflow
No work happens off-plan. One plan per unit of work, in one shape: **Scope / Spec (acceptance criteria) / Tests / Bugs / Commits / Status**. Spec-first: write numbered `AC-N` given/when/then criteria **before** code - the acceptance criteria *are* the test list. A master plan indexes the work plans; nest when a feature is large. Tick an item only when verified; log the commit in the same turn.
*Seed:* default this plan shape when the person has no planning convention of their own.

### 6. The reuse ladder + zero-dependency bias
Climb in order before writing new code: **does it need to exist? → does the framework/platform already do it? → can the scaffolder generate it? → does the stdlib do it? → is it already in this codebase? → the smallest declarative form → only now, the minimum that works.** Every dependency is a liability carried forever (supply-chain, version churn, audit surface) - **question every import** and prefer a small function you own, except for genuine risky complexity (crypto, wire protocols, real DB drivers) where a vetted library *is* the lean choice.
*Seed:* generalise the builder's existing "prefer existing/standard over custom" into this full ladder as the default.

### 7. Scaffold, never hand-roll; convention over configuration
Use the framework's generator/CLI for boilerplate; hand-rolled files in the wrong shape silently do nothing. File **location is configuration** - a file in the right folder is auto-discovered. Keep the stochastic model out of the boilerplate path: generate the ~80%, write only the custom ~20%.
*Seed:* default "reach for the scaffolder first" and "follow the convention-over-config layout" where the stack supports it.

### 8. Tests first, real, no mocks
Write tests **before** the code, in the target runtime; they hit the **real** dependency (a real DB file, a real request, a real temp dir), assert real behaviour, and **fail before the code exists**. Positive **and** negative cases. Prove a new test by **mutation** (break what it guards, watch it go red, restore). Every bug becomes a permanent regression test, red before the fix. Verify the suite **yourself at the exact HEAD you ship** - an earlier green is a claim, not evidence. **Zero failures and zero skips.**
*Seed:* default this as the testing discipline unless the person demonstrates a different (but still real) approach. Never seed mock-heavy testing - it is the anti-pattern this paradigm exists to prevent.

### 9. Security by default
Parameterised queries only; auto-escaped output; **auth on every write path** (don't bypass the guard to silence an error - send the token); secrets in env, never in code, logs, or URLs; a **safe production error** (detail in the log, never in the response); CSRF on state changes; validate at the boundary; rate-limit public writes. A security flaw found in passing is fixed now, with a regression test.
*Seed:* seed the safety floor as 🔒 non-negotiable in the produced skill, even when the person is silent - these are the one tier where the Tina4 default is strong by default.

### 10. Don't break what works; promote, never skip
Every change is checked against the code it touches - no regression, no lost functionality, no divergence from the goal; re-read what you change and everything that depends on it. Code promotes through environments **one at a time** (work branch → dev → staging → main); never push or deploy straight to the top.
*Seed:* this already overlaps the builder's "don't break what works"; extend it with the promote-through-the-chain default where the person has environments.

### 11. Honest, terse voice - and the working reflexes
No cheerleading. Every recommendation **names the tradeoff** ("never *just use X* without saying what X costs"). Claim only what you verified, scoped to where you verified it ("holds on SQLite; untested on Firebird"). The reflexes that ride along: **value check** (does this earn its lines, or is it motion?), **focus check** (still on the objective, or yak-shaving?), **call out what doesn't make sense** (never rubber-stamp a green you didn't reason about), **refuse the dumb or dangerous** (a reasoned refusal beats a compliant mistake), **fix on discovery** (a bug you hit *is* the work, not a ticket), **question the import**.
*Seed:* default the honest-tradeoff voice and the reflexes as working-process notes.

### 12. The markers - add the earned-win marker
Tina4 uses visible markers: a **skill-active** marker (the person's own emoji, which the builder already captures), and - the one worth seeding - 💥 **Bazinga!** on an **earned** win: a suite goes green on a real dependency, a feature is verified end to end, a clean deploy lands. On its own line, a short line that fits. **Never faked** (no verified win, no marker) and **never on a trivial step**. (Others in the family: 🗺️ when mapping a journey/flow, 💩 when the skill itself is stale.)
*Seed:* alongside the person's skill-active marker, seed the earned-win marker as a default - it reinforces the verify-before-claim discipline.

### 13. Pair with the framework's own skills; the live code is the authority
A `code-like-{name}` skill governs **the person's conventions**; it defers framework **mechanics** to that framework's own skills. For a Tina4 stack: load the latest `tina4-*` skills and defer routing, the ORM, data access, middleware wiring, CLI usage and deployment to them, with the person's conventions governing on top. Never claim a framework symbol from memory - **ground against the live API / source**, which never drifts the way memory does. If the framework is genuinely broken, **report it; never patch the framework** to make your code work.
*Seed:* this is the builder's existing deference principle, made central. Always seed the tina4-skill deferral when the stack is Tina4; generalise to any framework that ships its own skill. **When the stack has no framework with its own skill** (plain Python, a bare Node script, raw SQL and nothing else), this paradigm is inapplicable - do **not** seed a tina4-skill deferral; instead keep it as a dormant, generalised note ("if a framework with its own skill is adopted later, load it and defer its mechanics"). The language-agnostic paradigms above (completeness net, tests-first, reuse ladder, security floor, degrees-of-freedom tiering) still seed normally - a frameworkless stack is still a legitimate use of this builder, it just engages fewer of the framework-specific defaults, and you should say so plainly.

## What this layer is NOT

- **Not a language tutorial.** It never tells the agent how to write a route, a model, or a query. Those mechanics belong to the `tina4-developer-*` / `tina4-js` skills, which the produced skill defers to.
- **Not an override of the person.** Every paragraph above yields to a demonstrated preference. The layer fills *gaps*, it does not reshape a style that already exists.
- **Not all-or-nothing.** Seed the paradigms that fit the person's domain and silence; leave the rest as offered options in `SUGGESTIONS-AND-QUESTIONS.md`. A data-pipeline coder needs the completeness net and tests-first far more than the journeys-and-flows mapping.
