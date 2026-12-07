# claude-skills

Shared Claude Code skills for the Code Infinity team. Everyone can contribute.

## Layout

One folder per skill, named after the skill:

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
