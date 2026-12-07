# Suggestions & Open Questions

Workshop file for `code-like-me-builder-tina4` — not shipped. Resolved items are kept so decisions stay on record. Add to this file whenever a gap shows up in real use.

## Released in v0.3.0 — Releases grouped per skill (2026-12-06)

Same change as the plain `code-like-me-builder` (its v0.8.0): `releases/` is now grouped per skill (`releases/{skill}/{skill}_{version}_{date}/`). The builder's release instructions (`references/maintaining.md`), the bootstrap convention text (`references/bootstrap.md`), and the templates new projects inherit (`templates/creating-agent-skills.md`, `templates/skill-manager-README.md`) all teach the grouped layout; `package_skill.py` is unchanged. Shipped in `releases/code-like-me-builder-tina4/code-like-me-builder-tina4_0.3.0_2026-12-06/`.

## Released in v0.2.0 — Work tracking in generated skills (2026-12-05)

Shipped in `releases/code-like-me-builder-tina4/code-like-me-builder-tina4_0.2.0_2026-12-05/`. Same change as the plain `code-like-me-builder` (its v0.7.0), kept in parallel.

- **Blueprint now teaches generated skills to track work via an MCP work-tracker.** New Universal dimension in `references/code-like-skill-blueprint.md` + a new reference `references/agile-admin-tracking.md` (identical to the plain builder's copy) + a References pointer in `SKILL.md`. Decision (Schalk, 2026-12-05): the agile-admin material in the builders teaches **generated `code-like-{name}` skills** to track work (not the builder's own work), shipped **concrete to Code Agility** (real URLs + `aa_mcp_` token flow).
- The reference covers **Part 1 — connecting the `agile-admin` MCP** and **Part 2 — creating & managing cards**, plus a "Seeding it" section. Source captured in `example-files/2026-12-05_1_agile-admin/` (not shipped).
- **Tina4 framing:** the blueprint dimension tags this as a **company practice, not a Tina4 paradigm** — *Tina4 default if silent: none*; seed it only where the person actually uses Agile Admin, tagged `🎚️` (adopt or override). The reference file itself is identical to the plain builder's; the tier framing lives in the blueprint dimension.

## v0.1.0 — initial build (2026-12-05) — RELEASED 2026-12-05

Released to `releases/code-like-me-builder-tina4_0.1.0_2026-12-05/`. Created as a Tina4-flavoured variant of `code-like-me-builder` v0.6.0, at Schalk's request: *"exactly what the code-like-me-builder does, but bake in all the tina4 paradigms / ways of doing things / standards — a mindset/paradigm-set, NOT a language guide. It should learn how someone codes (like it does now) but suggest tina4 ways especially if the user does not show their own principles."*

**What was done:**
- Copied `code-like-me-builder/skill-itself/` (v0.6.0: Modes 1–4, dimension packs, 6 references, 3 templates) as the faithful base.
- Added **`references/tina4-paradigms.md`** — the centrepiece: 13 language-agnostic Tina4 paradigms distilled from `tina4-architect`, `tina4-maintainer`, `tina4-developer-*`, `tina4-cli`, `tina4-js` (and the delivery skills `tina4-design` / `tina4-seo` / `tina4-a11y` / `tina4-test-plan`), each with a *how to seed it* note, governed by the one rule: **the person's demonstrated way always wins; seed a Tina4 paradigm only where they are silent.**
- Wove the seed-where-silent rule and the three-tier degrees-of-freedom tagging through `SKILL.md` (overview, a dedicated "Tina4 paradigm layer — the one rule" section, Modes 1–4, Principles), the blueprint (a *Tina4 default if silent* note per dimension), `bootstrap.md` (seed-Tina4-for-gaps step), and `maintaining.md` (reconcile-seeded-defaults step).
- Marker: `✍️🤖 v0.1.0` (builder's ✍️ + Tina4's 🤖).
- `templates/`, `audit.md`, `merge.md`, `always-on.md` carried over unchanged (generic to the produced skill; Mode 3/4 behaviour extended inside `SKILL.md`).

**Design decisions taken (stated to Schalk, open to redirect):**
- **Based on the dev builder v0.6.0, not the installed/released version** — recency + authority; the dev version is the current authoritative builder (dimension packs, audit, merge).
- **It is a variant/superset, kept as its own skill** rather than a flag on the builder — matches the request for a separately-named skill and keeps the plain builder neutral.
- **The security floor is the one tier seeded as `🔒` even in silence**; everything else seeds as `🎚️` and yields to the person's real code.
- **Started at v0.1.0, development only** — not released, not committed (Schalk controls git and releases).

## Self-test (2026-12-05) — v0.1.0

Ran the skill through an isolated agent given only `SKILL.md` + `tina4-paradigms.md` + the blueprint, on a scenario (developer with two demonstrated conventions, silent on the rest). **Result: PASS** — the agent reproduced the intended behaviour exactly (captured demonstrated conventions as the person's, tiered; seeded Tina4 defaults for silent dimensions marked `🎚️`; flagged the security floor as the one `🔒` exception; handled a frameworkless stack; refused to put framework code in the skill; routed provenance to this file). Mechanical checks also pass: the repo packager builds a valid upload-safe zip, the YAML frontmatter parses, and all authored internal links resolve.

The self-test surfaced 5 ambiguities; **4 fixed in v0.1.0**:
- **Tiering a captured rule / a floor item the person already does** → added guidance to `tina4-paradigms.md` (ask the person / read from their code; a floor item they already practise is captured-and-satisfies-the-floor, not seeded).
- **"Dismissed option" framing too loose** → scoped the one-rule to paradigms *this layer carries*; framework mechanics (ORM vs raw SQL, template engine) are not seeded defaults, so there's nothing to dismiss.
- **No-framework deference unstated** → added the "no framework with its own skill → dormant, generalised note" case to `tina4-paradigms.md` #13 and the blueprint's deference dimension.
- **(Recorded, not changed)** The fourth was folded into the first (floor-item double-status).
- **Still open (gap 5):** a dimension *partly implied* by a captured one (e.g. a `{ok,data,error}` envelope implies errors are returned, not raised, but the raise/return policy itself is unstated). The existing "unsure → ask" rule handles it (open a question, don't assume), so no change made — but the skill could add an explicit note on handling implied-but-unstated dimensions. Low priority.

## Open questions

- **Delivery-skill paradigms (design / SEO / a11y / test-plan).** Right now these are folded into `tina4-paradigms.md` only lightly (completeness-net's mobile-first line, the "verify/real-tests" discipline). Should the skill seed a stronger "accessibility + SEO + a QA test plan are part of done" default for frontend/full-stack people, or is that out of scope for a *code*-style skill? — ask Schalk.
- **How prescriptive should seeded journeys/flows be?** The architect's journeys→flows→completeness-net discipline is heavy for a solo CRUD app. The skill currently seeds the completeness net strongly and journeys/flows only for "complex builds". Confirm that threshold is right.
- **Should `code-like-me` (Schalk's own) adopt the earned-win 💥 marker** now that this builder seeds it as a default? It currently has only the 🥟 skill-active marker. — a fold-in question for `code-like-me`, not this skill.
- **Self-test coverage.** Not yet self-tested per `maintaining.md`'s pre-release gate — before any release, run it on a representative "set up a code-like-{name} for a greenfield coder with no stated conventions" task and confirm it seeds sensibly.
