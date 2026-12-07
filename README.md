# claude-skills

Shared Claude Code skills for the Code Infinity team. Everyone can contribute.

## Adding a skill

Each skill lives in its own folder at the root of the repo. Give the folder a proper functional name that says what the skill is for (for example `code-like-me-builder-tina4`, not `my-skill` or `tools`), and match the `name` in its `SKILL.md`. When you add a skill, add a row for it to the ledger below crediting whoever created it.

## Layout

```
<skill-name>/
  SKILL.md        # frontmatter (name, description) + instructions
  ...             # any references, templates or scripts the skill uses
```

## Install a skill

Copy or symlink the skill folder into `~/.claude/skills/` (all projects) or `<project>/.claude/skills/` (one project).

## Contributing

- Branch, add or change one skill, open a pull request.
- Bump the skill's version in `SKILL.md` when you change it.
- Keep internal details (company URLs, tokens, client names) out of skills meant for the community; put them in a separate internal add-on skill.
- Markdown style: spaced hyphens ( - ), not em dashes.

## Ledger

| Skill | Created by | Added |
|---|---|---|
| `code-like-me-builder-tina4` | Schalk | 2026-12-07 |
