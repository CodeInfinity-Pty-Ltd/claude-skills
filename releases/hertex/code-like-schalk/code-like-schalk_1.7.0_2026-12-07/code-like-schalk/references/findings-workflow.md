# Findings Workflow

While working on any task, you will notice things that are outside the immediate request — a bug, duplicated logic, something that could be unified, a slow query, a style divergence. **Do not silently fix them (that scope-creeps the task) and do not silently ignore them (they get lost).** Raise them as findings.

**Raise first, then you may offer to fix — never just fix it.** The discipline is a deliberate middle ground: not "fix on discovery" (silently fixing a bug you hit mid-task is exactly the scope-creep this avoids), and not raise-and-forget. Once the finding is on record you can *offer* to fix it right away; on Schalk's go-ahead the fix becomes its own step (its own change, commit/card as warranted). The finding stays recorded whether or not it's fixed now, and the task you were on stays scoped.

## Where findings live

```
.findings/
├── raised/      # open findings, one markdown file each
└── resolved/    # findings that have been dealt with
```

If `.findings/` does not exist in the project yet, create it. **`.findings/` is committed to the repo** — raised and resolved findings are shared so every developer can see them. Do not git-ignore it.

## Filename convention

> Always check against old findings before opening a new one

```
{date}_{time}_finding_descriptive-name.md
```

- `date`: `YYYY-MM-DD`
- `time`: `HHMM` (24-hour)
- descriptive name: kebab-case, starts with `find-`

Example: `2026-11-11_0945_finding_duplicate-env-parsers.md`

## What to raise as a finding

These are the standard types, **not a closed list** — when something real doesn't fit, raise it under the closest type (or a new one) and note the mismatch rather than forcing it into the wrong box or dropping it. The list is meant to grow.

- **bug** — anything wrong now or likely to break (a definite defect, or a latent one waiting on the right input/state). A recurring latent one: a function **moved between modules** that left its imports or helpers behind — it compiles and imports cleanly but `NameError`s at runtime (e.g. a relocated `cache_dashboard_response` using `env_config`/`json`/`datetime`, none of which the new module imports). Triple-check a move carries everything it uses.
- **duplication** — code snippets, functions, or whole pieces of functionality duplicated or doing the same thing in two places, that should be extracted into one reusable piece. Not every duplication must merge, though: when two near-duplicates have genuinely **non-composable contracts** (e.g. a page-based + raising pagination extractor vs an explicit-offset + silently-capping one), the valid resolution is **"two deliberate instances, accepted"** — move the finding to `resolved/` noting it was accepted as-is, not merged. Merge only if you first teach the shared helper both modes.
- **simplification** — places where code could be unified into a single, simpler version. When one finding relates to another (e.g. three duplicates that should become one helper), cross-link them.
- **efficiency** — performance costs: N+1 queries, unbounded `SELECT`s, per-row round-trips where a batch would do, redundant work, write amplification (every row rewritten when few changed).
- **convention-drift** — code that breaks the house style this skill defines: a controller holding logic, a function not returning the response envelope, an inline `400` instead of a `raise`, a hand-built log string, re-reading env instead of the config module, a missing/under-length docstring.
- **security** — injection (interpolating input into SQL instead of parameterising), a missing auth decorator on a route, a leaked/unmasked 500, secrets in a log line or response.
- **data-integrity** — schema and consistency risks: a new table with no primary key (staging's logical-replication publication needs one on every table), a must-not-repeat operation with no idempotency / `ON CONFLICT` guard, wrong nullability, a migration that can drop or orphan data.
- **tests-needed** — a code path, branch, or support function with no coverage — especially the support code in `src/` and `scripts/` the pytest suite is meant to cover — or a bug fix that landed without a regression test.

**Reviewing a change?** When you go over a review — a PR review, a batch of comments, a list of requested fixes — and apply some but not all of it, **every item you consciously decide *not* to do is a potential finding.** Raise it (or record why it was dismissed) instead of letting it vanish. The same goes for anything you notice while reviewing but leave untouched. **Never bundle a repo-wide cleanup into a feature or review task:** scope the fix to the code you're actually changing and raise a *separate* finding for the broader sweep, spelling out a safe discriminator for it (e.g. "only strip a `"location"` key immediately followed by `"msg"`"). A mechanical change across hundreds of files riding along with a feature is how regressions slip in.

**Review on the merits — don't rubber-stamp.** Whether it's a PR, a prior step, or your own work, call out anything that lacks logic or common sense, with the sensible alternative: a symptom-not-cause fix, a test that asserts nothing real, a workaround where the real fix is cheaper, a change that contradicts a decision already made. Treat "it's broken / can't run / blocked" as a **claim** until you've reproduced it — read the actual error first. And **qualify every claim to exactly what you verified** ("passes on the Postgres path; not run against SQLite"), rather than presenting a guess as fact. Never sign off on a green you didn't reason about.

Two homes, by purpose: **`.findings/` is for general findings** raised while working or reviewing — real, but not necessarily to fix right away. **Reviewing someone else's PR** is different work, and its write-up belongs in a `.reviews/` artifact for that PR, not in `.findings/`.

## Finding file template

```markdown
# Finding: <short title>

- **Raised:** 2026-11-11 09:45
- **Type:** bug | duplication | simplification | efficiency | convention-drift | security | data-integrity | tests-needed  <!-- closest fit; the list is open -->
- **Location:** path/to/file.py:123 (and any related locations)
- **Related:** [[2026-11-11_0950_find-other-thing.md]]  <!-- optional cross-links -->

## What
<What you noticed, concretely.>

## Why it matters
<The impact: the bug's failure mode, the cost of the duplication, etc.>

## Suggested fix
<How you'd address it, if known. Point to the single reusable piece the duplicates should collapse into.>
```

## Resolving a finding

When a finding is dealt with:
1. Add a resolved line at the **top** of the file:
   ```markdown
   > **Resolved:** 2026-11-12 14:20 — extracted into `helpers/value_helpers_service.py::get_bool_env`.
   ```
2. Move the file from `.findings/raised/` to `.findings/resolved/`.

Keep the raised folder a true list of open items.
