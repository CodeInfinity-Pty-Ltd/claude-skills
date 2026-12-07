# Bootstrapping: project + initial skill

How to set up the home for a `code-like-{name}` skill and scaffold the skill itself. Read this in **Mode 1**.

## 1. Find or create the skill-manager project

Ask: *"Do you already have a skill-manager project (a repo where you keep agent skills)?"*

- **Yes** → get its path, confirm it has `development/` and `releases/`, and work there.
- **No** → offer to create one. On a yes, scaffold this layout (and `git init` it):

```
skill-manager/
├── README.md                 # from templates/skill-manager-README.md
├── creating-agent-skills.md  # from templates/creating-agent-skills.md
├── .gitignore                # ignores example-files/ and release zips
├── tools/
│   └── package_skill.py      # from templates/package_skill.py - builds + verifies upload zips
├── development/
│   └── README.md             # Skills Tracker (in-development skills)
└── releases/
    └── README.md             # Skills Tracker (released skills)
```

The root `README.md`, `creating-agent-skills.md`, and the release packager come ready-made - **copy them from this skill's own `templates/` folder**: `templates/skill-manager-README.md` → the project's `README.md`, `templates/creating-agent-skills.md` → `creating-agent-skills.md`, and `templates/package_skill.py` → `tools/package_skill.py` (the verified release packager - ships with every project so releases are reproducible and upload-safe). Write the two tracker `README.md`s and the `.gitignore` inline from the snippets below.

**`.gitignore`** must ignore reference material (so no production code ships or is committed) and the rebuildable release zips:

```
/development/*/example-files/
/releases/**/*.zip
```

**`development/README.md`** (Skills Tracker):

```markdown
# Agent Skills: Development

This folder is for all development folders for skills. Each skill folder holds the latest / in-development skill, reference material, and any other needed content.

## Skills Tracker

### [{skill_name}]({folder})

Short description.

Releases:
- [{version}]({release_folder}) or None
```

**`releases/README.md`** (Skills Tracker):

```markdown
# Agent Skills: Releases

Releases are grouped per skill: each skill has a `{skill_name}/` folder, and each release inside it lives in its own folder named `{skill_name}_{version}_{date}`, containing the skill ready to copy/import plus a short release-notes `README.md`.

## Skills Tracker

### [{skill_name}]({latest_release_folder})

- version: {version}
- release date: {date}
```

(The root `README.md` explains the repo and the `development/` → `releases/` promotion; the `templates/` copies already cover this - don't hand-write them.)

## 2. Name the skill after the developer

Ask for their name (or handle) and create **`code-like-{name}`** - e.g. `code-like-sam`, `code-like-jordan`. Never literally `code-like-me`; the frontmatter `name` must match the folder.

## 3. Scaffold the skill folder

```
development/code-like-{name}/
├── README.md                     # workspace index for this skill
├── SUGGESTIONS-AND-QUESTIONS.md  # workshop: open questions + decision log (NOT shipped)
├── skill-itself/                 # the shippable skill - only this folder is released
│   ├── SKILL.md                  # the map (frontmatter + overview + house style + pointers)
│   └── references/               # deep detail, one level only
└── example-files/                # dated reference material (git-ignored, never shipped)
```

**Keep `skill-itself/` to only what ships** (`SKILL.md` + `references/`). `SUGGESTIONS-AND-QUESTIONS.md` and `example-files/` are **workshop** material at the skill-folder level, so copying `skill-itself/` into a release naturally leaves them behind.

Fill `SKILL.md` and `references/` from the blueprint ([`code-like-skill-blueprint.md`](code-like-skill-blueprint.md)) - but only with conventions you can confirm in their real code. Start `SUGGESTIONS-AND-QUESTIONS.md` with the open questions you couldn't yet answer. **Ask the developer for a preferred skill-active emoji** and add it to the generated `SKILL.md` as a marker callout showing the emoji plus the skill version (see the blueprint).

## 4. Seed from real code

**Identify the domain(s) they work in** - backend, frontend, infra/devops, data - and apply the matching dimension **pack(s)** from the blueprint on top of the universal dimensions. Most people have one primary domain; some span several (a full-stack skill captures more than one pack).

Ask for a handful of representative files or a repo. **Capture them as dated reference material first** (`example-files/batch_1_{YYYY-MM-DD}/…`, see [`maintaining.md`](maintaining.md)), then distil the conventions into the skill. Anything you're unsure is deliberate → an open question, don't guess.

**Then seed Tina4 for the gaps.** For every dimension the person's code did **not** settle, seed the matching Tina4 paradigm as a `🎚️ Tina4 default (seeded - adopt or override)` (the security floor as `🔒`), mark it clearly as seeded, and present the seeded set as a fillable approve/pick/comment list for the developer. A seeded default is scaffolding, not a claim about how they code - it is replaced the moment their real way appears (see [`tina4-paradigms.md`](tina4-paradigms.md) and the blueprint's per-dimension *Tina4 default if silent* notes). Record every seeded and every dismissed default in `SUGGESTIONS-AND-QUESTIONS.md`.

If their stack has a framework with **dedicated skills** (e.g. Tina4 → the `tina4-*` skills), bake a **deferral** into the generated `code-like-{name}` skill - load those skills and defer framework mechanics (routing, ORM, `Database`, middleware wiring) to them, with the person's conventions governing on top, grounding against the live API/source rather than memory. See the blueprint's *Skill pairing / framework deference* dimension.

## 5. Register it

Add the skill to `development/README.md`'s Skills Tracker (description + `Releases: None` to start), and list it in the root `README.md`.

## 6. Offer to make it always-on

Ask - once, here on first-time setup - whether they want `code-like-{name}` to run automatically at the **start of every session**, or only when the task matches it. On a yes, set up a `SessionStart` hook in their settings (user-level for all projects, or project-level), merging into whatever is already there. Full detail - the ask, the scope choice, the hook JSON, validation, and the caveats (takes effect next session; the instruction-vs-content reliability tradeoff): [`always-on.md`](always-on.md).

> The developer controls git **and** their settings - scaffold the files and show the settings change, but let them commit (offer, don't auto-commit).
