# Code Like Me Builder — Tina4 — v0.3.1

- **Skill:** Code Like Me Builder — Tina4
- **Version:** 0.3.1
- **Release date:** 2026-12-07
- **Previous:** 0.3.0

## What it is

The meta-skill that captures how a developer codes — the same job as `code-like-me-builder` — **plus a Tina4 paradigm layer** that seeds Tina4's language-agnostic engineering paradigms as adoptable defaults wherever the developer has no demonstrated way of their own. A mindset/paradigm set, not a language guide.

## How to use

Copy the [`code-like-me-builder-tina4/`](code-like-me-builder-tina4) folder into your agent's skills directory. `SKILL.md` is the entry point, with deeper detail in `references/`. [`GETTING-STARTED.md`](GETTING-STARTED.md) is a plain-language companion for a first-time developer.

## Changes since 0.3.0

A patch release — fixes and tidy-ups from an external review of v0.3.0. No change to the modes or the Tina4 paradigm layer.

### Packager fixes (`templates/package_skill.py`) — unblock a release on Windows

- **CRLF line endings no longer break frontmatter detection.** SKILL.md is normalised (`\r\n`/`\r` to `\n`) before the `^---` frontmatter match, so a Windows checkout with `autocrlf` no longer fails with "SKILL.md has no YAML frontmatter".
- **Quoted descriptions are no longer rejected.** The `: ` and `#` upload-hostile-character check now runs only when the description value is unquoted; inside matching quotes YAML reads them literally, so a description like `"prose for readers: content, copy"` packages fine, while an unquoted `: ` is still caught.
- The 1024-character description length guard is now carried in the shipped `templates/package_skill.py` too, matching the skill-manager's own `tools/package_skill.py`.

### Content fixes

- **Session-end capture prompt now names this edition.** `references/always-on.md`, `references/code-like-skill-blueprint.md`, and `references/maintaining.md` tell a generated skill to offer `code-like-me-builder-tina4` (not the plain `code-like-me-builder`), so a user who only has the Tina4 edition is pointed at a skill they actually have.
- **GETTING-STARTED no longer shows a version that goes stale.** The marker example now reads `✍️🤖 v<version>` instead of a hard-coded number.
- **No more promise of a worked example that isn't shipped.** The `code-like-me` "in this repo" pointers in `SKILL.md` and `references/agile-admin-tracking.md` are reworded so they don't reference a skill that isn't in the package.
- **Description trimmed** to under claude.ai's 1024-character cap (1123 to 1011), keeping every trigger phrase and the `Do NOT` exclusions.

### House style

- All 335 em dashes across the shipped Markdown swapped to spaced hyphens.

Changed files: `SKILL.md`, `references/always-on.md`, `references/code-like-skill-blueprint.md`, `references/maintaining.md`, `references/agile-admin-tracking.md`, `references/audit.md`, `references/bootstrap.md`, `references/merge.md`, `references/tina4-paradigms.md`, `templates/package_skill.py`, `templates/creating-agent-skills.md`, `templates/skill-manager-README.md`, and `GETTING-STARTED.md`.

## Notes

- Patch release — fixes and clarifications only; the builder modes and the Tina4 paradigm layer are unchanged.
- The two packager bugs were the blocking items (a release on Windows would fail on either); the rest is tidy-up.
- The Agile Admin reference (`references/agile-admin-tracking.md`) is deliberately kept inside the shipped skill as internal-only material.
- The same packager fixes were applied to `tools/package_skill.py` and `code-like-me-builder`'s `templates/package_skill.py`, so all three copies stay identical.
