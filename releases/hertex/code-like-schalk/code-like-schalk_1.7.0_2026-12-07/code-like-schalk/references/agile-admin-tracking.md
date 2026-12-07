# Tracking work in Agile Admin (Code Agility)

Work is tracked as **cards** in Agile Admin / Code Agility, driven through its **MCP tools** — not the web UI or the database, so history and scope stay correct. Read this when starting, updating, or handing off a piece of work. (The authoritative rules live in the project's own `AGENTS.md` / `CLAUDE.md`; this is the day-to-day "make a card" flow.)

> The `agile-admin` MCP server must be **connected** for these tools to be callable. **Production is the default**; only use staging when explicitly asked, and say the environment in your reply. The tools act as your token's user, scoped to your company's data.

## The work tree (at most 3 tiers)

```
Project
└─ Epic                                              (top level only)
   └─ Story / Task / Bug / Request / Feature / Risk  (top level OR under an epic)
      └─ Sub-task                                    (only under a story-level item)
```

- Every item has a **work key** like `C8EAA-007-100-1` (project · epic · child · …). Use it in commits, PRs and handoffs.
- `type` **must match the level** (the server rejects a mismatch):
  - `epic` — top level only.
  - `story` / `task` / `bug` / `request` / `feature` / `risk` — top level **or** under an epic.
  - `sub-task` — only under a story-level item.
  - The old types (`design`, `dev`, `testing`, `generic`) are refused.
  - Omit `type` and it **defaults by level** — a story at the top or under an epic, a sub-task under a story-level item, a `request` at the top of a **Support** project.

## Before you raise a card

1. **`list_projects`** → the project `_id` and `workKey` (add `include_inactive` for recoverable ones).
2. **`list_tasks`** → find the right **open** parent. It is large — filter it (`project_id`, `parent_id`, `dev_state`, `assignee_id`) and search the output; don't read it whole.
3. **Never add work under a closed item** (done, signed off, cancelled, released) — the server refuses it (new work would reopen finished work). If the nearest epic is closed, use or create an **open follow-on epic** named `<Area>: <new outcome>` and note the original.
4. **Check nothing already covers the work** before raising a new card.

## Make a card — `create_task`

Fill every time: `project_id`, `title`, `type`, `purpose` (why it matters, one line), `description` (what/where, with `file:line` for code), `acceptance`. Add `parent_id` to nest under an epic/story. Optional: `assignee_id`, `depends_on`, `business_value` (100–1000 in steps of 100), `estimated_hours`/`budgeted_hours`, `start_date`/`due_date`, `platforms`/`components`.

- **Title** — short and specific; for a bug, lead with the symptom.
- **Acceptance is the spec** — write it as behaviour and name the test:

  ```
  Given <state>, when <action>, then <observable result>.
  A test <file::test_name> fails before the change and passes after.
  ```

- Raise the **epic first**, keep its `_id`, then hang children off it with `parent_id`. Independent children can be created in parallel (one call each).
- In a **Support project**, a top-level item also raises the linked client-facing ticket — be deliberate.

Worked shape — epic first, then children hung off its `_id`:

```
create_task(project_id="<id>", type="epic", title="Code audit findings — Nov 2026",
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

## Keep the card current

| Tool | Use |
| ---- | --- |
| `update_task` | Patch title/description/purpose/acceptance/assignee/hours/dates/type/`business_value`. A signed-off card needs an admin/manager + a `reason`. |
| `add_task_note` | Record a commit, progress, or a decision on the card — **as you go**, not only at handoff. |
| `set_task_status` | Move it: `coding`, then `peer_review` when pushed for review. **Leave sign-off to the reviewer.** |
| `add_task_link` | Attach a web link (a PR, Figma, Jira, Basecamp). |
| `send_for_peer_review` / `peer_review_verdict` | Drive the review workflow. |
| `get_task` / `get_history` | Read one card and its audit trail. |
| `list_tasks` | List / filter cards. It is **large** — filter (`project_id`, `parent_id`, `dev_state`, `assignee_id`) and search the output; never read it whole. |

## Habits & guardrails

- **Track from the start.** Record the **commit and PR** on the card and move its status at the start of the work, not only at handoff.
- **Name the work key** (`C8EAA-007-100-1`) in commit messages, PRs and handoffs.
- **Findings → cards.** A findings epic with one child per finding (ties to the [findings workflow](findings-workflow.md)) — the typed findings map straight onto bug/task cards.
- **Never put finance or pay data** (rates, hours, pay) in a card, note, PR, or the repo — it is confidential.
- **Destructive tools need an explicit request** — `bulk_*`, `delete_*`.
- **Production is the default** — say so in your reply if you ever use staging, and never track real work on staging.
- **Go through the MCP tools**, not by hand-editing the database or driving the web UI, so history and scope stay correct.
