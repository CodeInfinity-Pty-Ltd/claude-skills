---
name: code-like-me-builder-tina4
version: 0.3.0
description: Use when someone wants to create, set up, maintain, audit, or merge a personal "code-like-{name}" skill AND have it default to Tina4 engineering paradigms where the person has no demonstrated preference of their own. Same meta-skill as code-like-me-builder (it captures how a specific developer codes, in any domain, via dimension packs) but it carries a language-agnostic Tina4 paradigm layer (degrees-of-freedom tiering, decisions-before-code, journeys and the completeness net, plan-driven workflow, the reuse ladder, tests-first with no mocks, security by default, the earned-win marker, honest tradeoff-naming voice) and seeds those as adoptable defaults only where the person is silent. Triggers include "make a skill that codes like me the Tina4 way", "capture how I code and default to Tina4", "set up my coding-style skill with Tina4 paradigms", plus the normal builder triggers when the person's stack or preference leans Tina4. It is a mindset and paradigm set, NOT a language guide — framework mechanics still defer to the tina4 skills. Do NOT use it to write the person's actual code, or for non-coding skills.
---

# Code Like Me Builder — Tina4

## Overview
This is the **meta-skill** for capturing how a specific developer codes — the same job as `code-like-me-builder` — **plus a Tina4 paradigm layer baked in**. It builds and maintains a **`code-like-{name}`** skill that teaches an agent to write that developer's code (and documentation) the way *they* do, across any coding domain (backend — the richest — frontend, infra/devops, data). What it adds: wherever the developer has **no demonstrated principle of their own**, it **seeds Tina4's engineering paradigms as adoptable defaults**, so the produced skill is never a blank page on the dimensions the person hasn't yet formed an opinion about.

It is a **mindset / paradigm set, not a language guide.** The Tina4 layer carries no framework syntax — no routes, models, or queries. It carries the language-agnostic *way of working*: decisions before code, features from journeys, the completeness net, a plan-driven workflow, the reuse ladder, tests-first with real dependencies, security by default, three-tier degrees of freedom, an honest tradeoff-naming voice. Framework **mechanics** always defer to the dedicated `tina4-*` skills.

Everything it produces lives in a **skill-manager** project — the repo that holds skills in `development/` and their versioned `releases/`. A skill-manager can be **shared across a team or company**: each person builds their own `code-like-{name}`, and Mode 4 merges several into a project-specific full-stack skill where one is needed.

> ✍️🤖 **Skill-active marker.** While you are building or maintaining a `code-like-{name}` skill under this skill, **begin every reply with the marker and the skill version — `✍️🤖 v0.3.0`** — so the developer can see it's engaged (and that the Tina4 paradigm layer is in play) and which version. Keep this version in step with the `version:` in the frontmatter (bump both together on release). Drop it once the conversation clearly leaves skill-building.

## When to Use
- Someone wants to create / capture / mirror their coding style as a reusable skill, **and** wants Tina4's paradigms as the default where they have no established way.
- Their stack is (or is heading toward) Tina4, or they want their skill to pair cleanly with the `tina4-*` skills.
- Setting up a skill-manager project for the first time with the Tina4 paradigm layer as the house default.
- Maintaining / auditing / merging an existing `code-like-{name}` skill (Modes 2–4) while keeping the seed-where-silent discipline.
- A working session is **wrapping up** and the agent coded in their style — offer to capture the session's learnings before the context is lost.

Choose the **plain `code-like-me-builder`** instead when the person wants a neutral capture with no framework-flavoured defaults, or their stack has nothing to do with Tina4 and they have no interest in its paradigms. Everything here is a superset of that skill — the only addition is the Tina4 paradigm layer and the seed-where-silent rule.

Does NOT fit → actually writing the person's code (use their `code-like-{name}` skill); non-coding skills; a guide to Tina4 *mechanics* (that is the `tina4-*` skills' job).

## The Tina4 paradigm layer — the one rule
This is what separates this builder from the plain one. Full detail, the named paradigms, and the per-paradigm seeding notes: [`references/tina4-paradigms.md`](references/tina4-paradigms.md).

> **The person's own demonstrated way always wins. Seed a Tina4 paradigm only where they are silent.**

For every blueprint dimension:
- **They have a demonstrated principle** (visible in their real code, or they state it) → capture **theirs**. Tina4 does not override it; if theirs contradicts a Tina4 paradigm, theirs is the rule and the Tina4 alternative is recorded only as a dismissed option in `SUGGESTIONS-AND-QUESTIONS.md`.
- **They are silent** (greenfield, no opinion yet, a dimension their code hasn't exercised) → **seed the Tina4 paradigm** as a default, and **mark it as seeded, not captured** — `🎚️ Tina4 default (seeded — adopt or override)` — then confirm it with them via a fillable list rather than baking it in silently.
- **Unsure** → ask; don't assume silence, and don't assume the default. An open question beats a guess either way.

The one exception where the Tina4 default is strong even in silence: the **security floor** (parameterised queries, auth on writes, a safe production error, secrets in env) — seed those as 🔒 non-negotiable.

The Tina4 **meta-paradigm — three-tier degrees of freedom** (🔒 non-negotiable / 🎚️ default-with-reason / 🧭 judgement) — is always worth seeding: tag every convention in the produced skill with its tier so the agent knows what it may bend and what it may not.

## Mode 1 — Bootstrap (first time)
1. **Find or create the skill-manager project.** Ask whether they already have a skill-manager repo. If not, **offer to create one** and scaffold it — root `README.md` and the `creating-agent-skills.md` guide (both copied ready-made from this skill's [`templates/`](templates)), `development/` + `releases/` each with a Skills-Tracker `README.md`, a `tools/package_skill.py` (the verified release packager, copied from `templates/`), and a `.gitignore` that ignores `example-files/` and release zips. Full steps: [`references/bootstrap.md`](references/bootstrap.md).
2. **Name it after them.** Ask the developer's name and create the skill as **`code-like-{name}`** (e.g. `code-like-sam`) — never literally `code-like-me`.
3. **Scaffold the skill.** Create `development/code-like-{name}/` with a **shippable `skill-itself/`** (only `SKILL.md` + `references/` — this is what gets released) and the **workshop files that never ship** alongside it: `SUGGESTIONS-AND-QUESTIONS.md` (open questions + decision log, which also records every **dismissed Tina4 default** and **seeded default** so the provenance is on record) and an `example-files/` folder for dated reference material. What to capture: [`references/code-like-skill-blueprint.md`](references/code-like-skill-blueprint.md).
   - **Ask for their skill-active marker.** Ask the developer whether they have a **preferred emoji** to show their skill is active. Add it to the generated `SKILL.md` as a skill-active marker showing **the emoji followed by the skill version**: `> <emoji> **Skill-active marker.** begin every reply with the marker and the skill version — \`<emoji> v<version>\`…`. No preference → suggest one or leave it out. Alongside it, **seed the earned-win marker** (💥 on a verified win) as a Tina4 default unless they decline (see the paradigms reference).
4. **Seed from real code — then seed Tina4 for the gaps.** Ask for a few representative files/repos. **Capture them as dated reference material** (see the capture rule below), distil conventions from them — don't invent — and record open questions. Then, for every dimension their code **did not settle**, **seed the matching Tina4 paradigm** as a `🎚️` default (security floor as `🔒`), mark it seeded, and list the seeded defaults in a fillable confirm list for the developer. Decisions-before-code: [`references/tina4-paradigms.md`](references/tina4-paradigms.md).
5. **Register it** in the development Skills Tracker.
6. **Offer to make it always-on.** Ask — once, on first-time setup — whether they want `code-like-{name}` invoked automatically at the **start of every session**. On a yes, set up a Claude Code `SessionStart` hook. The ask, the scope choice, the hook, and the caveats: [`references/always-on.md`](references/always-on.md).

## Mode 2 — Maintain (ongoing)
Whenever the `code-like-{name}` skill is loaded and you are working in their code, keep it current. The loop (detail: [`references/maintaining.md`](references/maintaining.md)):

- **Observe** style choices the skill hasn't captured yet.
- **Capture the evidence, dated** into `example-files/` — the source of truth you distil from and verify against.
- **Verify** a convention against their real code before encoding anything.
- **Promote seeded defaults as the real way emerges.** When their code finally exercises a dimension that was carrying a seeded Tina4 default, **check the two against each other**: if their code matches the seeded default, promote it from `🎚️ Tina4 default (seeded)` to a captured rule; if their code diverges, **replace** the seed with their actual way (theirs wins) and record the swap. A seeded default is scaffolding, not a commitment.
- **Ask, don't assume** — surface meaningful questions; for a batch of decisions, use a fillable approve / pick / comment list.
- **Record** findings, suggestions, open questions, and every dismissed-or-seeded Tina4 default in `SUGGESTIONS-AND-QUESTIONS.md`.
- **Fold in** confirmed decisions where they belong (house-style bullet vs a specific reference), tagged with their degrees-of-freedom tier.
- **Self-test before releasing** — give the skill a representative task from the developer's domain and check the output matches the captured conventions (and that seeded defaults read as defaults, not as claims about how they code).
- **Release** via the skill-manager `development/` → `releases/` flow (semver) once changes accumulate.

**Session-end capture (prompt before the context is lost).** When a session where the agent coded in the developer's style is **wrapping up** — they signal they're done, say "that's all", or mention starting a new agent / closing — **proactively offer, once**, to analyze the session and fold any new or changed conventions (and promote or replace any seeded defaults the session exercised) into their `code-like-{name}` skill. If they decline, let it go. **This behavior is baked into the skills the builder generates** (see the blueprint). Detail: [`references/maintaining.md`](references/maintaining.md).

## Mode 3 — Audit (on demand)
Point an existing `code-like-{name}` skill at a repo (or a diff) and audit the code against it. Surface three buckets: **violations** (code that breaks a stated rule), **drift / new conventions** (recurring patterns to fold in), and **stale rules** (rules the code no longer follows). In this Tina4-flavoured builder, add a fourth lens: **seeded-default status** — for each dimension still carrying a `🎚️ Tina4 default (seeded)`, report whether the audited code now has a real pattern that should promote or replace it. The audit produces a **report** and proposed findings / fold-ins — not silent edits. Full method: [`references/audit.md`](references/audit.md).

## Mode 4 — Merge (combine skills into a full-stack skill)
When a project needs one skill spanning several people's styles or several layers, **merge** the relevant `code-like-{…}` skills into a new, separately-named skill — resolving overlaps and conflicts explicitly (the developers' call, surfaced as a fillable list), keeping each source skill intact and recording provenance + source versions. When merging, a **captured rule from any source always outranks a seeded Tina4 default** from another; where every source only ever carried a seeded default for a dimension, keep the seeded default and mark it as such. Full method: [`references/merge.md`](references/merge.md).

## Capturing code as dated reference material
Real code the developer wrote is kept as **reference material, not shipped** — it stays in the skill's `example-files/` (git-ignored), so no production code, URLs, or secrets ride along in the skill.

- Group captures into **dated batches**: `example-files/batch_{n}_{YYYY-MM-DD}/` (the date it was captured), each holding the snippets/files from that session, in their original layout.
- A single notable snippet can be a dated file: `example-files/snippets/{YYYY-MM-DD}_{short-name}.ext`.
- The skill itself teaches through **distilled, generic examples** — never drop-in copies of the captured code.
- When conventions conflict, the **most recent** capture (and whatever the developer flags as authoritative) wins.

## Principles (carry these into every code-like-{name} skill)
- **The person's way wins; seed Tina4 only in the gaps** — the governing rule of this builder (above, and [`references/tina4-paradigms.md`](references/tina4-paradigms.md)). Captured rules always outrank seeded defaults.
- **Tag every convention with a degrees-of-freedom tier** — 🔒 / 🎚️ / 🧭. Seeded defaults are 🎚️ (the security floor is 🔒).
- **Ask, don't assume** — confirm rather than guess; many decisions → a fillable list.
- **Verify before you encode** — a convention goes in only once you've seen it in their real code; a *seeded* default goes in marked as seeded, never as captured.
- **Prefer existing / standard over custom** — the reuse ladder is the Tina4 form of this; teach their reach-for-the-standard defaults, custom as a last resort.
- **Living skill** — never "finished"; an out-of-date convention (or a seeded default the code has outgrown) is a gap to close, not a rule to defend. Resolve conflicts by recency + authority.
- **Pair with framework skills; don't duplicate them** — the produced skill defers framework mechanics to that framework's own skills (Tina4 → the `tina4-*` skills), with the person's conventions governing on top. The live code / API is the authority over memory; never patch the framework to make code work — report it.
- **Don't break what works** — triple-check edits for regressions.
- **They control git and releases** — offer; don't auto-commit or cut releases.

## References
- **The Tina4 paradigm layer (the heart of this variant):** [`references/tina4-paradigms.md`](references/tina4-paradigms.md)
- Bootstrapping a project + scaffolding the skill: [`references/bootstrap.md`](references/bootstrap.md)
- Making a skill always-on (the `SessionStart` hook): [`references/always-on.md`](references/always-on.md)
- The ongoing maintenance loop + self-test + releasing: [`references/maintaining.md`](references/maintaining.md)
- Auditing a repo against a skill (Mode 3): [`references/audit.md`](references/audit.md)
- Merging skills into a full-stack skill (Mode 4): [`references/merge.md`](references/merge.md)
- What a code-like-{name} skill should capture (the blueprint, with per-dimension Tina4 defaults): [`references/code-like-skill-blueprint.md`](references/code-like-skill-blueprint.md)
- Seeding work tracking into a generated skill — connect the Agile Admin MCP + create/manage cards: [`references/agile-admin-tracking.md`](references/agile-admin-tracking.md)
- Ready-made files to stamp out a new skill-manager project: [`templates/`](templates)

For a complete worked example of a `code-like-{name}` skill, look at `code-like-me` elsewhere in this skill-manager project (if present). For the Tina4 paradigms in their full, mechanics-bearing form, the `tina4-architect`, `tina4-maintainer`, `tina4-developer-*`, `tina4-cli`, and `tina4-js` skills are the source this layer distils.
