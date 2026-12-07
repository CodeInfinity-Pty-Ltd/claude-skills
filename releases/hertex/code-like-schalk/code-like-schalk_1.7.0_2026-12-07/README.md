# code-like-schalk 1.7.0 (2026-12-07)

Schalk's personal "code like me" backend-style skill, released into this repo for the **hertex** project as `code-like-schalk`.

## Provenance

Deployed from the `skill-manager` repo's `code-like-me` skill at **version 1.7.0** (source release `code-like-me_1.7.0_2026-12-05`). Content is identical to that release; only the skill identity changed for this shared repo:

- `name` frontmatter: `code-like-me` -> `code-like-schalk`
- Title: `# Code Like Me` -> `# Code Like Schalk`

The version tracks the upstream `code-like-me` version it was cut from.

## What it is

Enforces Schalk's layered Python backend style (Flask for older projects, Tina4 for new ones): the uniform `{success, code, msg, error}` response envelope, the controller-as-connector rule, two-tier section banners, structured logging, the findings workflow, and his READMEs documentation layout. Full detail in `code-like-schalk/SKILL.md` and its `references/`.

## Install

Copy or symlink `code-like-schalk/` into `~/.claude/skills/` (all projects) or `<project>/.claude/skills/` (one project), or upload `code-like-schalk.zip` through the app's skills settings.
