# Making a code-like-{name} skill always-on

By default a skill is invoked only when the agent judges the task matches its description. A developer may instead want their `code-like-{name}` skill active in **every** session automatically. This is done with a Claude Code **SessionStart hook** - not with the skill's description or memory, which cannot force an invocation. A hook is executed by the harness every session, so it is the reliable mechanism.

## When to ask (first-time)
On **first-time bootstrap**, once the skill is scaffolded and registered (Mode 1), ask - once - whether they want it to run automatically:

> "Do you want `code-like-{name}` to run automatically at the start of every session, or only when the task matches it?"

- Only offer this when the skill will actually be **available to the Skill tool** - installed, synced, or imported from a release. A hook can only invoke a skill the agent can see by name. If it is still only in `development/`, set the hook up anyway but tell them it takes effect once the skill is installed.
- If they decline, leave it and move on; you can offer again later (e.g. once they cut a release and import the skill).

## Scope - ask which
- **All projects** → `~/.claude/settings.json` (user settings). Injected in every session, everywhere.
- **This project only** → `.claude/settings.json` in the repo they code in.

## Set up the hook
A `SessionStart` hook's stdout is injected into the session context at startup. **Read the target settings file first and merge** - never overwrite existing hooks or settings. If the file does not exist, create it. Add:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "echo \"Before responding to the first user request in this session, invoke the code-like-{name} skill with the Skill tool so its guidance is active for the rest of the session.\""
          }
        ]
      }
    ]
  }
}
```

- Replace `code-like-{name}` with the real skill name.
- To always-run **several** skills, name them all in the one instruction (e.g. `invoke BOTH the code-like-{name} and <other> skills`).
- You can extend the injected instruction to also carry the **session-end capture reminder** - e.g. append `…and when this session is wrapping up (the user is done, starting a new agent, or closing), offer to run code-like-me-builder-tina4 to capture any new conventions into the code-like-{name} skill.` This makes the end-of-session prompt reliable from the start of the session, before the skill's own content loads. (A `SessionEnd` hook is **not** the right tool - it runs at close, too late to offer and run the capture interactively.)
- `echo "..."` works under both the bash and PowerShell hook shells, so no `shell` field is needed.

## Validate
- Parse the settings JSON - it must stay valid. A broken settings file **silently disables every setting in it**.
- Confirm the hook command prints the instruction text.
- You cannot prove a `SessionStart` hook fires from inside the current session (it runs at startup) - so verify by structure, not by triggering it.

## Two things to tell the developer
1. **It takes effect on the next new session.** `SessionStart` fires at startup, so the session you set it up in will not pick it up - a brand-new settings file especially, since the watcher was not watching it when the session began.
2. **Reliability tradeoff.** The hook reliably *delivers the instruction* every session, but a hook runs a shell command - it cannot press the Skill tool itself, so the agent still performs the invocation. That is near-certain. If they want it **guaranteed** even without a tool call, the hook can instead `cat` the skill's `SKILL.md` straight into context (heavier per-session context, but zero reliance on the agent acting). Default to the instruction form; offer the content form only if they ask for a hard guarantee.

> This is **harness configuration, not skill content** - it never goes into the shipped `skill-itself/`. The developer controls their settings files: show the change you are making, and merge into what is there rather than replacing it.
