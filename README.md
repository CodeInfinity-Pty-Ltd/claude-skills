# claude-skills

Shared Claude Code skills for the Code Infinity team. Everyone can contribute.

This repo is where all skill work now lives - building, versioning, and releasing **agent skills**: the instruction folders that teach an AI agent how to do one kind of task well. (It replaces the old `agent-skills` area in reference-storage, and the earlier flat folder-per-skill layout.)

## How it works

A skill is **built** in `development/`, then **promoted** to a versioned, importable **release** in `releases/`. Each stage keeps a *Skills Tracker* (its own `README.md`) so you can see what exists at a glance.

- **[development/](development/README.md)** - skills being built, grouped by type: `development/general/<skill-name>/` for general skills, `development/<project-name>/<skill-name>/` for project-specific ones. Each skill's shippable part is its `skill-itself/` subfolder (`SKILL.md` + `references/`, etc.); everything beside it is **workshop** material that never ships - `SUGGESTIONS-AND-QUESTIONS.md` (open questions + decision log), notes, and `reference-material/` (git-ignored real source code, kept locally, never committed or shipped). The latest / in-progress version of every skill lives here.
- **[releases/](releases/README.md)** - finished, versioned releases, grouped by type then per skill: `releases/general/{skill_name}/` or `releases/{project_name}/{skill_name}/`. Each release inside a skill's folder is its own folder named `{skill_name}_{version}_{date}`, containing the importable skill plus a short release-notes `README.md`.
- **[tools/package_skill.py](tools/package_skill.py)** - builds and verifies the upload zip for a release (`SKILL.md` at the zip root; never use PowerShell `Compress-Archive`).
- **creating-agent-skills.md** - the step-by-step guide to creating a skill, including how it moves from development to a release in this repo.

### Layout

```
development/
  general/                      # general skills (usable in any project)
    <skill-name>/               # one folder per skill being built
      skill-itself/             # the shippable skill - THIS is what releases
        SKILL.md                # frontmatter (name, description, version) + instructions
        references/             # detail loaded only when needed
        templates/ scripts/ ... # optional, as the skill needs
      SUGGESTIONS-AND-QUESTIONS.md # workshop only, never ships
      reference-material/       # git-ignored real source code, never ships
  <project-name>/               # project-specific skills (e.g. qfinder/)
    <skill-name>/               # same inner layout as above
releases/
  general/                      # mirrors development/, grouped by type
    <skill-name>/               # one folder per skill
      <skill-name>_<version>_<date>/
        <skill-name>/           # the importable skill (inner folder = skill name)
        README.md               # release notes: what changed
  <project-name>/               # project-specific releases
    <skill-name>/ ...
tools/
  package_skill.py              # builds + verifies the upload zip
```

## Workflow in short

1. Build the skill under `development/<type>/<skill-name>/skill-itself/`, where `<type>` is `general` or the project name (see the guide). Bump the `version:` in `SKILL.md` frontmatter when you change it.
2. When it's ready, copy that `skill-itself/` into `releases/<type>/<skill-name>/<skill-name>_<version>_<date>/<skill-name>/` (rename the inner folder to the skill name, since that is what an agent imports) and write its release-notes `README.md`.
3. Build the upload zip with `python tools/package_skill.py releases/<type>/<skill-name>/<skill-name>_<version>_<date>` (`SKILL.md` at the zip root, verified; never use PowerShell `Compress-Archive`).
4. Update both Skills Trackers (`development/README.md` and `releases/README.md`).
5. Add or update the skill's row in the [Ledger](#ledger) below.
6. Version with semver - patch for fixes, minor for additive changes, major for breaking ones.

## Adding a skill

- **Name it functionally.** Give every skill folder a proper name that says what the skill does (for example `code-like-me-builder-tina4`, not `my-skill` or `tools`), lowercase and hyphen-separated, and match the `name` in its `SKILL.md`.
- **General vs project-specific.** A skill is either **general** (useful in any project) or **project-specific** (only makes sense in one project, for example `qfinder`). This decides where it lives: general skills go under `general/`, project-specific ones under a folder named after the project (`qfinder/`, not `client-a/`) - in both `development/` and `releases/`. Also record it in the Ledger's **Type** column (`General`, or `Project specific (<project>)`) so the ledger stays a one-glance index.

## Install a skill

Copy or symlink the released skill folder into:

- `~/.claude/skills/` - for all your projects, or
- `<project>/.claude/skills/` - for one project.

Or upload the release zip (built by `tools/package_skill.py`) through the app's skills settings.

## Contributing

- Branch, add or change one skill, open a pull request.
- Bump the skill's `version:` in `SKILL.md` when you change it, and add a release under `releases/` with notes.
- Keep internal details (company URLs, tokens, client names) out of skills meant for the community; put them in a separate internal add-on skill.
- No secrets, API keys, or personal data inside a skill folder.
- Markdown style: spaced hyphens ( - ), not em dashes.

## Ledger

Credit whoever created each skill. Add a row when you add a skill.

| Skill | Type | Created by | Added |
|---|---|---|---|
| `code-like-me-builder-tina4` | General | Schalk | 2026-12-07 |
| `code-like-schalk` | Project specific (hertex) | Schalk | 2026-12-07 |

## Notes

- `development/**/reference-material/` is git-ignored - real source code kept locally as reference material, never committed or shipped with a skill.
- Release zips (`releases/**/*.zip`) are git-ignored - rebuild them any time with `tools/package_skill.py`.
