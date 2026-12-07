###### [<---back](../README.md)

# Code Like Me Builder — Tina4

The **meta-skill** `code-like-me-builder`, with a **Tina4 paradigm layer** baked in. It creates and maintains personal `code-like-{name}` skills exactly as the plain builder does (any domain, via dimension packs; Modes 1–4), and additionally **seeds Tina4's language-agnostic engineering paradigms as adoptable defaults wherever the developer has no demonstrated preference of their own**.

It is a **mindset / paradigm set, not a language guide** — the seeded paradigms carry no framework syntax; framework mechanics still defer to the `tina4-*` skills.

This folder is the workspace. The shippable skill is **[`skill-itself/`](skill-itself)** — rename it on release.

> **New to skills? Start with [GETTING-STARTED.md](GETTING-STARTED.md)** — a plain-language, first-run walkthrough for people who have never used a skill before.

## Layout

### [skill-itself/](skill-itself)

The actual skill — this is what ships.
- [SKILL.md](skill-itself/SKILL.md) — the map: the four modes (bootstrap / maintain / audit / merge), the Tina4 paradigm layer and its one rule (*the person's way wins; seed Tina4 only in the gaps*), capturing code as dated reference material, and the guiding principles.
- [references/](skill-itself/references):
  - [tina4-paradigms.md](skill-itself/references/tina4-paradigms.md) — **the heart of this variant**: the language-agnostic Tina4 paradigms distilled from the whole `tina4-*` family, each with a *how to seed it* note, plus the seed-where-silent rule.
  - [bootstrap.md](skill-itself/references/bootstrap.md) — project + skill scaffolding (with the seed-Tina4-for-gaps step).
  - [always-on.md](skill-itself/references/always-on.md) — the `SessionStart` hook that auto-invokes the produced skill.
  - [maintaining.md](skill-itself/references/maintaining.md) — the ongoing loop (with the reconcile-seeded-defaults step) + self-test + releasing.
  - [audit.md](skill-itself/references/audit.md) — Mode 3, auditing a repo against a skill.
  - [merge.md](skill-itself/references/merge.md) — Mode 4, merging skills into a full-stack skill.
  - [code-like-skill-blueprint.md](skill-itself/references/code-like-skill-blueprint.md) — what to capture, with a *Tina4 default if silent* note per dimension.
- [templates/](skill-itself/templates) — ready-made files the bootstrap copies to stand up a new skill-manager project (`skill-manager-README.md`, `creating-agent-skills.md`, `package_skill.py`).

### [SUGGESTIONS-AND-QUESTIONS.md](SUGGESTIONS-AND-QUESTIONS.md)

**Workshop only — not shipped.** Open questions, the decision log, and the record of which Tina4 defaults are seeded vs dismissed.

### example-files/

Dated reference material (git-ignored, not shipped). None yet — this is a self-contained process skill.

## Relationship to `code-like-me-builder`

A **superset** of the plain builder: everything it does, plus the Tina4 paradigm layer and the seed-where-silent rule. It was built by copying the builder's `skill-itself/` (v0.6.0) and weaving the Tina4 layer through `SKILL.md`, the blueprint, `bootstrap.md`, and `maintaining.md`, plus the new `tina4-paradigms.md` reference. Use the plain builder for a neutral, framework-agnostic capture; use this one when the developer wants Tina4's paradigms as their default where they have no established way.
