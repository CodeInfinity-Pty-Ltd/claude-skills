# Skill Manager

A home for building, versioning, and releasing **agent skills** - the instruction folders that teach an AI agent how to do one kind of task well.

## How it works

A skill is built in `development/`, then promoted to a versioned, importable **release** in `releases/`. Each stage keeps a *Skills Tracker* (its `README.md`).

- **[development/](development/README.md)** - one folder per skill being built. The shippable skill is its `skill-itself/` subfolder (`SKILL.md` + `references/`); the `SUGGESTIONS-AND-QUESTIONS.md` and `example-files/` beside it are workshop-only and never ship.
- **[releases/](releases/README.md)** - finished, versioned releases, grouped per skill (`{skill_name}/`), each release named `{skill_name}_{version}_{date}`, containing the importable skill plus a short release-notes `README.md`.
- **[creating-agent-skills.md](creating-agent-skills.md)** - the step-by-step guide to creating a skill, including this repo's development → release workflow.
- **`tools/package_skill.py`** - builds and verifies the upload zip for a release (`SKILL.md` at the zip root; never `Compress-Archive`).

## Workflow in short

1. Build the skill under `development/<skill-name>/` (see the guide).
2. When it's ready, copy its `skill-itself/` into `releases/<skill-name>/<skill-name>_<version>_<date>/<skill-name>/` and write its release-notes `README.md`.
3. Build the upload zip with `python tools/package_skill.py releases/<skill-name>/<skill-name>_<version>_<date>` (`SKILL.md` at the zip root, verified; never use PowerShell `Compress-Archive`).
4. Update both Skills Trackers (`development/README.md` and `releases/README.md`).
5. Version with semver - patch for fixes, minor for additive changes, major for breaking ones.

## Skills

_None yet - add skills here as they are built._

## Notes

- `development/*/example-files/` is git-ignored - real source code kept locally as reference material, never committed or shipped with a skill.
- Release zips (`/releases/**/*.zip`) are git-ignored - rebuild them any time with `tools/package_skill.py`.
