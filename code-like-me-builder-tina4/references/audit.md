# Mode 3: Auditing a repo against a code-like-{name} skill

Run an existing `code-like-{name}` skill against real code to see how well the code matches it — and how well the skill matches the code. Read this in **Mode 3**. The audit **reports**; it does not silently rewrite code or the skill.

## When
- The developer asks to "audit this repo against my code-like skill", check for drift, or review how closely some code follows their style.
- After a stretch of work (theirs or others'), to find where the code and the skill have diverged.
- Periodically, to keep a `code-like-{name}` skill honest — it is a living skill.

## What to look for — three buckets, kept separate
1. **Violations** — code that breaks a rule the skill states (e.g. a route calling a service directly, a missing response envelope, a hand-built log string). Candidates for the person's findings workflow (a committed `.findings/`), or a fix if they ask.
2. **Drift / new conventions** — recurring patterns in the code that the skill hasn't captured, or that contradict it. Each is a candidate to **fold into** the skill (via the Mode 2 loop: capture → verify → confirm → fold in) or to flag as a conflict.
3. **Stale rules** — rules in the skill the current code no longer follows anywhere (the code moved on). Candidates to update or retire — resolve by recency + authority.

## How
1. **Scope it** — a repo, a folder, a diff/PR, or specific files. Load the skill first so its rules are in context.
2. **Read the code against each dimension** (the blueprint's dimension list) — layering, return shape, error handling, logging, naming, SQL, config, and so on.
3. **Classify each finding** into one of the three buckets, cite `file:line`, and state the suggested action. Don't fix inline unless asked.
4. **Report** — a short structured list, most-important first, each with: what, where, which bucket, suggested action (raise a finding / fold into the skill / update a stale rule / leave).
5. **Act only on confirmation** — raising findings, folding conventions into the skill, and editing code are separate, confirmed steps. Capture any real code you'll fold in as dated `example-files/` evidence first (Mode 2 rules still apply).

## Don'ts
- Don't silently edit code or the skill during an audit — surface, then let the developer choose.
- Don't treat a one-off as drift — a convention needs repetition (or their confirmation) before it becomes a rule.
- Don't skip the evidence capture when you do fold something in.
