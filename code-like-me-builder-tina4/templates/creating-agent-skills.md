# Creating Agent Skills: A Step-by-Step Guide

A **skill** is a folder of instructions (plus optional scripts and reference files) that teaches an agent how to do one kind of task well. The agent sees a short description of every skill, and loads the full instructions only when a task matches. This keeps context small while making expertise available on demand.

---

## 0. How this repo works

Skills here move through two stages, each with its own **Skills Tracker** (the `README.md` in that folder):

- **[`development/`](development/README.md)** — one folder per skill being built (`development/<skill-name>/`). The **shippable skill is the `skill-itself/` subfolder** (`SKILL.md` + `references/`) — that is the only part that gets released. Everything beside it is **workshop** material that never ships: `SUGGESTIONS-AND-QUESTIONS.md` (open questions + decision log), `notes.md`, and `example-files/` (git-ignored — real reference code, never committed or shipped).
- **[`releases/`](releases/README.md)** — finished, versioned releases. Releases are grouped per skill: each skill has a `{skill_name}/` folder, and each release inside it is its own folder named **`{skill_name}_{version}_{date}`** (e.g. `code-like-me/code-like-me_1.1.0_2026-11-28`) containing the importable skill plus a short release-notes `README.md`.

**Promoting a skill to a release:**

1. Finish the work in `development/<skill-name>/skill-itself/`, and bump the `version:` in `SKILL.md` frontmatter (and the skill-active marker line, if it shows the version).
2. Copy that `skill-itself/` into `releases/<skill-name>/<skill-name>_<version>_<date>/<skill-name>/` — rename the inner folder to the skill name, since that is what an agent imports.
3. Write the release's `README.md` with release notes: what changed since the previous version.
4. **Build the upload zip** with `python tools/package_skill.py releases/<skill-name>/<skill-name>_<version>_<date>`. It produces a spec-correct zip with `SKILL.md` at the **root** of the archive (not nested in a folder) and verifies it reads back, and it refuses an upload-hostile description. **Never zip with PowerShell `Compress-Archive`** — it writes backslash separators an uploader can't parse. The zip is a rebuildable artifact and is git-ignored.
5. Update **both** Skills Trackers — add the release under the skill in `development/README.md`, and point the `releases/README.md` entry at the new latest release.
6. Version with **semver**: *patch* for fixes, *minor* for additive changes, *major* for breaking ones.

The rest of this guide is how you build the `skill-itself/` folder in the first place.

---

## 1. Folder and File Layout

Every skill lives in its own folder. The only required file is `SKILL.md`.

```
skills/
└── my-skill-name/
    ├── SKILL.md              # REQUIRED: metadata + instructions
    ├── scripts/              # Optional: runnable code the agent can execute
    │   ├── extract.py
    │   └── validate.sh
    ├── references/           # Optional: detailed docs loaded only when needed
    │   ├── api-guide.md
    │   └── style-rules.md
    ├── templates/            # Optional: files the agent copies and fills in
    │   └── report-template.docx
    └── assets/               # Optional: images, fonts, sample data
        └── logo.png
```

### What each part is for

| Path | Purpose | Loaded into context? |
|------|---------|----------------------|
| `SKILL.md` frontmatter (`name`, `description`) | Lets the agent decide *whether* to use the skill | Always |
| `SKILL.md` body | The core workflow and rules | When the skill triggers |
| `references/` | Deep detail on specific sub-topics | Only when the body points to it and the task needs it |
| `scripts/` | Deterministic, repeatable operations | Run, not read (output enters context) |
| `templates/`, `assets/` | Files used to build outputs | Only when used |

### Naming rules

- Folder name: lowercase, hyphen-separated (`pdf-reports`, `code-review`).
- The `name` in the frontmatter should match the folder name.
- File name must be exactly `SKILL.md` (case-sensitive).

---

## 2. Step-by-Step Process

### Step 1: Define the job

Before writing anything, answer these questions:

1. **What task does this skill do?** One focused job beats a catch-all.
2. **What does "done" look like?** The file, answer, or action that results.
3. **When should it trigger?** List 3-5 example user requests.
4. **When should it NOT trigger?** Note neighbouring tasks that belong to other skills.
5. **What does the agent get wrong without it?** This is the knowledge the skill must supply.

> Tip: Run the task once with the agent *without* a skill. Note where it stumbles. Those gaps are your skill's content.

### Step 2: Create the folder

```bash
mkdir -p skills/my-skill-name
cd skills/my-skill-name
touch SKILL.md
```

Add subfolders only when you need them:

```bash
mkdir scripts references templates assets
```

### Step 3: Write the frontmatter

`SKILL.md` begins with YAML frontmatter between `---` lines.

```markdown
---
name: my-skill-name
version: 0.1.0
description: Use this skill when the user wants to <do X>. Triggers include <keyword 1>, <keyword 2>, and <file type>. Do NOT use for <neighbouring task>.
---
```

**The description is the most important line in the skill.** It is the only thing the agent sees when deciding whether to load it. Good descriptions:

- Start with *when to use it*, not what it is.
- Name concrete triggers: file extensions, tool names, phrases users say.
- State exclusions, so it does not fire on the wrong tasks.
- Stay under roughly 1,000 characters.
- Keep it YAML-safe plain text — no `#` (a YAML comment indicator) and no `: ` (colon-space). These break the frontmatter value, so an uploader may report "No description found". Backticks are risky too.

| Weak | Strong |
|------|--------|
| `Helps with documents.` | `Use when the user wants to create, edit, or extract content from Word (.docx) files. Do NOT use for PDFs or Google Docs.` |

### Step 4: Write the body

Structure the body so the agent can follow it top to bottom. A reliable template:

```markdown
# Skill Title

## Overview
One or two sentences on what this skill produces and the approach it takes.

## When to Use
- Bullet list of situations that fit
- Situations that do not fit, and where to go instead

## Workflow
1. **Gather inputs**: what to read or ask for first.
2. **Plan**: decisions to make before building.
3. **Build**: the concrete steps, with commands or code.
4. **Verify**: how to check the result (run a script, open the file, compare to criteria).
5. **Deliver**: where to save output and how to report back.

## Rules and Conventions
- Hard requirements ("always", "never")
- Formatting or style standards
- Reasons behind the rules, so the agent can handle edge cases

## Examples
Input -> expected output pairs, or a short worked example.

## Reference Files
- For API details, read `references/api-guide.md`
- For the output template, copy `templates/report-template.docx`

## Troubleshooting
Common failure -> cause -> fix.
```

### Step 5: Add scripts (if needed)

Use a script when a step must be **exact and repeatable** (parsing, validation, format conversion). Do not use one for steps that need judgment.

Guidelines:

- Make scripts runnable from the command line with clear arguments.
- Print useful errors; the agent reads them to self-correct.
- Document usage in `SKILL.md`:

```markdown
## Validate output
Run: `python scripts/validate.py <input-file>`
Exit code 0 means valid. Any other output lists problems to fix.
```

- Keep dependencies minimal and list them (`pip install pandas`).

### Step 6: Add reference files (if needed)

If `SKILL.md` is growing past ~300-500 lines, split detail into `references/`:

- Keep `SKILL.md` as the map; put depth in references.
- Link each reference explicitly and say *when* to read it:

```markdown
- Working with charts? Read `references/charts.md`.
- Working with tables? Read `references/tables.md`.
```

- Keep references one level deep (avoid references that point to more references).

### Step 7: Test the skill

1. **Trigger test.** Give the agent 3-5 realistic prompts. Does it load the skill? Try a few that should *not* trigger it too.
2. **Execution test.** Run a full task. Does the output match your definition of "done"?
3. **Edge cases.** Missing inputs, odd file formats, ambiguous requests.
4. **Read the transcript.** Where did the agent hesitate, guess, or ignore an instruction? That is where the skill needs work.

### Step 8: Iterate

| Symptom | Likely fix |
|---------|-----------|
| Skill never triggers | Add trigger words and file types to the description |
| Skill triggers on the wrong tasks | Add exclusions to the description |
| Agent skips a step | Make it a numbered step; explain *why* it matters |
| Output inconsistent | Move the fragile step into a script or template |
| Agent re-derives the same thing each time | Put the answer in a reference file |
| Context feels bloated | Move detail from the body into `references/` |

### Step 9: Install and share

Place the skill folder where your agent platform looks for skills. Common locations:

- **Personal:** `~/.claude/skills/my-skill-name/`
- **Project (shared via git):** `<repo>/.claude/skills/my-skill-name/`
- **Uploaded through the app's skills settings** — upload a zip with `SKILL.md` at the **root** of the archive (not nested inside a folder); a nested `SKILL.md` can make the uploader report "No description found". Build it with `tools/package_skill.py`, which gets this right and verifies the result.

Check your platform's documentation for the exact path, as it can vary by product and version.

---

## 3. Minimal Working Example

**Folder:**

```
skills/
└── meeting-notes/
    ├── SKILL.md
    └── templates/
        └── notes-template.md
```

**`SKILL.md`:**

```markdown
---
name: meeting-notes
description: Use when the user pastes a meeting transcript or rough notes and wants structured minutes with decisions and action items. Do NOT use for summarising articles or emails.
---

# Meeting Notes

## Overview
Turns raw transcripts or notes into concise minutes: summary, decisions, action items.

## Workflow
1. Read the full input before writing anything.
2. Identify attendees, date, and topic. If any are missing, mark them "Not stated".
3. Copy `templates/notes-template.md` and fill each section.
4. List every action item with an owner and due date. If none was given, write "Owner: TBD".
5. Check: every decision and action item in the source appears in the output.

## Rules
- Do not invent attendees, dates, or commitments.
- Keep the summary under 5 sentences.
- Use plain language; avoid copying filler from the transcript.
```

**`templates/notes-template.md`:**

```markdown
# Meeting: <topic>
**Date:** <date>  **Attendees:** <names>

## Summary
<3-5 sentences>

## Decisions
- <decision>

## Action Items
| Owner | Task | Due |
|-------|------|-----|
|       |      |     |
```

---

## 4. Best Practices Checklist

- [ ] One skill = one focused job
- [ ] Description says *when* to use it, names triggers, and states exclusions
- [ ] `name` matches the folder name
- [ ] Body is a numbered workflow, not an essay
- [ ] Rules explain *why*, not just *what*
- [ ] Fragile or exact steps live in scripts or templates
- [ ] Long detail is split into `references/` with clear "read when..." pointers
- [ ] Includes at least one example
- [ ] Has a verification step before delivering output
- [ ] Tested with prompts that should and should not trigger it
- [ ] No secrets, API keys, or personal data inside the skill folder

---

## 5. Quick-Start Template

Copy this into a new `SKILL.md` and fill in the blanks:

```markdown
---
name: <skill-name>
description: Use this skill when <situation>. Triggers include <keywords/file types>. Do NOT use for <exclusions>.
---

# <Skill Title>

## Overview
<What this skill produces and how.>

## When to Use
- <fits>
- <does not fit -> use X instead>

## Workflow
1. **<Gather>**: <what to read or ask>
2. **<Plan>**: <decisions to make>
3. **<Build>**: <steps, commands, code>
4. **<Verify>**: <checks>
5. **<Deliver>**: <output location and report>

## Rules
- <always / never, with reasons>

## Examples
<input -> output>

## Reference Files
- <when X, read references/x.md>

## Troubleshooting
- <failure> -> <fix>
```
