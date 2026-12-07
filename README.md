# claude-skills

Shared Claude Code skills for the Code Infinity team. Anyone can contribute - see Contributing below.

## Adding a skill

Where a skill goes depends on who can use it:

- **General skills** (useful in any project) go in their own folder at the root of the repo.
- **Project-specific skills** (only make sense in one project) go in a folder named after the project, for example `qfinder/`, with one sub-folder per skill inside it.

Give every skill folder a proper functional name that says what the skill does (for example `code-like-me-builder-tina4`, not `my-skill` or `tools`), and match the `name` in its `SKILL.md`. Project folders use the project's name as the team knows it (`qfinder`, not `client-a`).

When you add a skill, add a row for it to the ledger below crediting whoever created it. Type is `General` or `Project specific (<project>)`, e.g. `Project specific (qfinder)`.

## Layout

```
<general-skill>/              # general skill, at the root
  SKILL.md                    # frontmatter (name, description) + instructions
  ...                         # references, templates or scripts the skill uses
<project>/                    # one folder per project, e.g. qfinder/
  <project-skill>/            # skill that only applies to that project
    SKILL.md
    ...
```

## Install a skill

Copy or symlink the skill folder into `~/.claude/skills/` (all projects) or `<project>/.claude/skills/` (one project).

## Contributing

- Anyone can contribute, no org membership needed: fork the repo, add or change one skill on a branch in your fork, and open a pull request here. Code Infinity team members can branch in this repo directly.
- Bump the skill's version in `SKILL.md` when you change it.
- Keep internal details (company URLs, tokens, client names) out of skills meant for the community; put them in a separate internal add-on skill.
- Markdown style: spaced hyphens ( - ), not em dashes.

## Ledger

| Skill | Type | Created by | Added |
|---|---|---|---|
| `code-like-me-builder-tina4` | General | Schalk | 2026-12-07 |
