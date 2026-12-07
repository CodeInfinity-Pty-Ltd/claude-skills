# Seeding work tracking - Agile Admin (Code Agility)

The concrete reference to **seed into a generated `code-like-{name}` skill** when the person
tracks their work in **Agile Admin / Code Agility** via its MCP. It has two parts a generated
skill should carry: **(1) connecting the `agile-admin` MCP** so the tools are callable, and
**(2) creating and managing cards** through those tools.

When you fold this into a generated skill, ship it as that skill's own
`references/agile-admin-tracking.md` and point to it from a **Working-process** bullet in its
`SKILL.md` (see "Seeding it" at the bottom). The **cards** half (Part 2 below) is the shape a
generated `code-like-{name}` skill carries once the person tracks their work this way.

> **Why this is concrete, not generic.** Code Agility is the company's work-tracker, so the real
> server URLs and the `aa_mcp_` token flow are part of the guidance - a generic "connect your
> tracker" would be useless. Keep it exactly this concrete for a Code-Agility team. If a team
> uses a *different* tracker, swap this whole reference for theirs; don't water this one down.

---

## Part 1 - Connecting the `agile-admin` MCP

The `agile-admin` tools (`whoami`, `list_projects`, `list_tasks`, `create_task`, …) are only
callable once the MCP server is connected. **Each person uses their own token** - never shared,
never committed.

### Which server

| Server | URL | When |
| ------ | --- | ---- |
| `agile-admin` (production) | `https://app.codeagility.co.za/api/mcp` | **Default - always use this for real work.** |
| `agile-admin-staging` | `https://app-staging.codeagility.co.za/api/mcp` | Only when explicitly asked (MCP or data testing). Never track real work here. |

Use these **direct** URLs - the old `agileadmin.co.za` hosts redirect, and MCP clients may reject
a redirect. The tools act **as the token's user**, with that user's role and tenant scope.

### Security first

- An Agile Admin MCP token starts with **`aa_mcp_`**. It is a credential.
- **Never** put a token in the repo, a command line, a commit, a chat message, or a tracked file.
  It lives only in a private token file or an environment variable.
- A **`401`** means the token is bad or revoked - rotate it on the app's **AI & MCP tokens** page.

### Get a token

Sign in to <https://app.codeagility.co.za>, open the **AI & MCP tokens** page, create a token and
copy it (starts `aa_mcp_`; shown once).

### Two ways to wire it

**A - the repo ships a helper (preferred inside a repo that provides one).** Some repos ship a
`.mcp.json` declaring both servers plus a headers helper that reads the token from a private file
or env var at connect time, so the token never enters the repo. The token lives in, in order:

| Environment | Env var | Private file (fallback, mode `600`) |
| ----------- | ------- | ----------------------------------- |
| production | `AGILE_ADMIN_MCP_TOKEN` | `~/.config/agile-admin/production.token` |
| staging | `AGILE_ADMIN_STAGING_MCP_TOKEN` | `~/.config/agile-admin/staging.token` |

Save the token to the private file via the repo's helper (it takes the token on **stdin**, so it
never hits shell history), then enable the server. An env var wins over the file.

**B - user-level, inline token (works in any project).** Add the server to the Claude Code
**user** config so the tools are available everywhere. The server accepts the token as
`Authorization: Bearer aa_mcp_<token>`, **`X-API-Key: aa_mcp_<token>`**, or the `api_key` tool arg:

```json
{
  "mcpServers": {
    "agile-admin": {
      "type": "http",
      "url": "https://app.codeagility.co.za/api/mcp",
      "headers": { "X-API-Key": "aa_mcp_YOUR_TOKEN_HERE" }
    }
  }
}
```

It goes in the top-level `mcpServers` of your user config - `C:\Users\<you>\.claude.json`
(macOS/Linux: `~/.claude.json`). Replace the placeholder with your real token.
⚠ This stores the raw token in plaintext - fine for a personal, un-synced machine, never in a
repo-tracked file. Other MCP clients (Claude Desktop, etc.) use the same URL and auth in their own
config/secret store.

### Enable, then verify

- **Gotcha - restart if the session was already open.** The connection authenticates **at connect
  time**. If the session was running before the token was saved, it already dialled the server and
  will keep failing; a reconnect only re-dials *failed* servers. **Restart the Claude session.**
- Verify by asking it to call `whoami` on `agile-admin` (returns your user, role, tenant), then
  `list_projects`.

### Troubleshooting

| Symptom | Likely cause / fix |
| ------- | ------------------ |
| Tools never appear / server shows failed | Token not saved, or session started before you saved it → save, then **restart the session**. |
| `401 Unauthorized` | Token wrong, expired or revoked → rotate on the **AI & MCP tokens** page and re-save. |
| `An Agile Admin MCP token starts with aa_mcp_…` | You saved something that isn't a valid token → copy the real one. |
| `No production MCP token` | Nothing in the env var or file → save the production token. |
| Connection refused / redirect error | Use the direct `app.codeagility.co.za` URL, not an `agileadmin.co.za` host. |

---

## Part 2 - Creating & managing cards

Drive work through the **MCP tools**, not the web UI or the database, so history and scope stay
correct. **Production is the default**; only use staging when explicitly asked, and say the
environment in your reply.

### The work tree (at most 3 tiers)

```
Project
└─ Epic                                              (top level only)
   └─ Story / Task / Bug / Request / Feature / Risk  (top level OR under an epic)
      └─ Sub-task                                    (only under a story-level item)
```

- Every item has a **work key** like `C8EAA-007-100-1` (project · epic · child · …). Use it in
  commits, PRs and handoffs.
- `type` **must match the level** (the server rejects a mismatch):
  - `epic` - top level only.
  - `story` / `task` / `bug` / `request` / `feature` / `risk` - top level **or** under an epic.
  - `sub-task` - only under a story-level item.
  - The old types (`design`, `dev`, `testing`, `generic`) are refused.
  - Omit `type` and it **defaults by level** - a story at the top or under an epic, a sub-task
    under a story-level item, a `request` at the top of a **Support** project.

### Before you raise a card

1. **`list_projects`** → the project `_id` and `workKey` (add `include_inactive` for recoverable ones).
2. **`list_tasks`** → find the right **open** parent. It is large - filter it (`project_id`,
   `parent_id`, `dev_state`, `assignee_id`) and search the output; don't read it whole.
3. **Never add work under a closed item** (done, signed off, cancelled, released) - the server
   refuses it (new work would reopen finished work). If the nearest epic is closed, use or create
   an **open follow-on epic** named `<Area>: <new outcome>` and note the original.
4. **Check nothing already covers the work** before raising a new card.

### Make a card - `create_task`

Fill every time: `project_id`, `title`, `type`, `purpose` (why it matters, one line),
`description` (what/where, with `file:line` for code), `acceptance`. Add `parent_id` to nest.
Optional: `assignee_id`, `depends_on`, `business_value` (100–1000 in steps of 100),
`estimated_hours`/`budgeted_hours`, `start_date`/`due_date`, `platforms`/`components`.

- **Title** - short and specific; for a bug, lead with the symptom.
- **Acceptance is the spec** - write it as behaviour and name the test:

  ```
  Given <state>, when <action>, then <observable result>.
  A test <file::test_name> fails before the change and passes after.
  ```

- Raise the **epic first**, keep its `_id`, then hang children off it with `parent_id`.
  Independent children can be created in parallel (one call each).
- In a **Support project**, a top-level item also raises the linked client-facing ticket - be deliberate.

Worked shape:

```
create_task(project_id="<id>", type="epic", title="Code audit findings - Nov 2026",
            purpose="Track and remediate the audit defects.",
            description="One child per finding.",
            acceptance="Every finding has a child; each links its entry.")
# → workKey C8EAA-007-100, _id 6b0c1f92…

create_task(project_id="<id>", parent_id="6b0c1f92…", type="bug",
            title="Close-cycle double-pays on retry (no replay guard)",
            purpose="Stop a retried close from paying twice.",
            description="close_cycle (close_route.py:24-37) has no already-closed guard.",
            acceptance="Given a month already closed, when close-cycle reruns, then no new "
                       "payout rows. Test closes the same month twice → one payout set.")
# → C8EAA-007-100-1
```

### Keep the card current

| Tool | Use |
| ---- | --- |
| `update_task` | Patch title/description/purpose/acceptance/assignee/hours/dates/type/`business_value`. A signed-off card needs an admin/manager + a `reason`. |
| `add_task_note` | Record a commit, progress, or a decision on the card - **as you go**, not only at handoff. |
| `set_task_status` | Move it: `coding`, then `peer_review` when pushed for review. **Leave sign-off to the reviewer.** |
| `add_task_link` | Attach a web link (a PR, Figma, Jira, Basecamp). |
| `send_for_peer_review` / `peer_review_verdict` | Drive the review workflow. |
| `get_task` / `get_history` | Read one card and its audit trail. |
| `list_tasks` | List / filter cards. It is **large** - filter and search the output; never read it whole. |

### Habits & guardrails

- **Track from the start.** Record the **commit and PR** on the card and move its status at the
  start of the work, not only at handoff.
- **Name the work key** (`C8EAA-007-100-1`) in commit messages, PRs and handoffs.
- **Findings → cards.** A findings epic with one child per finding - the typed findings map
  straight onto bug/task cards.
- **Never put finance or pay data** (rates, hours, pay) in a card, note, PR, or the repo.
- **Destructive tools need an explicit request** - `bulk_*`, `delete_*`.
- **Production is the default** - say so in your reply if you ever use staging, and never track
  real work on staging.
- **Go through the MCP tools**, not by hand-editing the database or driving the web UI.

---

## Seeding it

When the person tracks work in Agile Admin, the generated `code-like-{name}` skill should carry:

1. **This reference**, as its own `references/agile-admin-tracking.md` (adjust only project-specific
   bits like the work-key prefix).
2. A **Working-process bullet** in the generated `SKILL.md` - "Track work in Agile Admin
   (Code Agility)": find or raise the card before starting, keep it current as you go (commit + PR
   on the card, move status), name the work key in commits/PRs/handoffs, findings map to cards, and
   the guardrails - pointing to the reference for detail.

Capture the person's **own** tracking habits where they differ (how granular their cards are, their
status flow, what they put in a note) and let those win over this default shape.
