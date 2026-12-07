# Maintaining a code-like-{name} skill

The ongoing loop that keeps the skill matching how the developer actually codes. Read this in **Mode 2**. The skill is **living** - never finished.

## The loop

### 1. Observe
While working in their code with `code-like-{name}` loaded, watch for choices the skill hasn't captured: a naming habit, a layout, an error-handling idiom, a recurring shape, a convention that contradicts what's written.

### 2. Capture the evidence, dated
Save the actual snippet or file they wrote into the skill's `example-files/` as **dated reference material** - this is what you distil from and verify against later.

- **Dated batch** (a session's worth of captures): `example-files/batch_{n}_{YYYY-MM-DD}/…`, keeping the original folder/file layout so the context is clear. Number batches in order; the date is when you captured them.
- **Single snippet**: `example-files/snippets/{YYYY-MM-DD}_{short-name}.ext`.
- `example-files/` is **git-ignored and never shipped** - it may contain production code, URLs, or secrets. Only distilled, generic examples go into the skill.
- When two captures disagree, the **most recent** one (and anything the developer flags as authoritative) wins.

### 3. Verify before you encode
Confirm the convention against the captured real code (or ask) before writing it into the skill. Don't paraphrase a pattern from memory, and don't encode a one-off as a rule.

### 4. Ask, don't assume
Surface **meaningful** questions - real ambiguities, decisions only they can make, trade-offs - not things you could settle by reading the code. When a task carries **many** decisions at once, lay them out as a **fillable list** (approve / pick an option / comment per item) in a short markdown doc rather than a wall of prose or a batch of assumptions. Round-based review docs work well.

### 5. Record
Everything learned, asked, or decided goes in `SUGGESTIONS-AND-QUESTIONS.md`:
- **Resolved** items (decision + where it was captured) - keep them as the decision record.
- **Still open** questions.
- **Suggestions** worth adding later.
- Flag genuine tensions/contradictions rather than silently resolving them.

### 6. Fold in - and reconcile seeded Tina4 defaults
Put a confirmed convention where it belongs: a one-line rule → a House-style bullet in `SKILL.md`; deeper detail → the relevant `references/` file. Tag it with its degrees-of-freedom tier (🔒 / 🎚️ / 🧭). Keep `SKILL.md` the map and the references the depth (one level, no reference-to-reference chains). Re-check for contradictions with what's already there.

**Reconcile any seeded Tina4 default the new evidence touches.** When their code finally exercises a dimension that was carrying a `🎚️ Tina4 default (seeded)`: if their way **matches** the seed, promote it to a captured rule (drop the "seeded" marker); if their way **diverges**, replace the seed with theirs - theirs always wins - and record the swap in `SUGGESTIONS-AND-QUESTIONS.md`. A seeded default is scaffolding; never defend it against the person's actual code.

### 7. Don't break what works
When editing the skill (or their code), triple-check: no regression, no lost nuance, no contradiction introduced. Re-read the surrounding rules before changing one.

### 8. Session-end capture
A working session is the richest - and most **perishable** - source of style evidence: once the developer closes it or starts a new agent, that context is gone. So when a session where the agent coded in their style is **wrapping up**, prompt before it's lost:

- **Triggers** - the developer signals they're done ("that's all", "thanks, done"), says they'll start a **new agent** or a **new session**, or is clearly closing out.
- **Offer once** - e.g. *"Before you wrap up: want me to run code-like-me-builder-tina4 over this session and capture any new or changed conventions into your `code-like-{name}` skill?"* If they decline, drop it - don't nag.
- **"Analyze this session"** - review what was **built, changed, and decided** this session against the skill's dimensions (the blueprint list): new conventions the skill hasn't captured, places the code diverged, decisions worth recording. Then run the loop above - capture the evidence dated, verify, confirm via a fillable list, fold in.
- **This prompt lives in the generated `code-like-{name}` skill** (baked in via the blueprint), because that skill - not the builder - is what's loaded during their coding. The builder documents it; the produced skill performs it.

## Releasing

**Self-test first.** Before freezing a release, give the skill a representative task from the developer's domain - for a `code-like-{name}`, ask it to add an endpoint / service / route in their stack - and check the output actually matches the captured conventions (layering, return shape, naming, logging, error handling, config). Fix any gap in the skill before you promote. A skill that can't reproduce their style on a simple task isn't ready to ship.

When changes accumulate into something worth freezing, promote from `development/` to `releases/`:

1. Finish the work in `development/code-like-{name}/skill-itself/`, and **bump the version to the new number in two places that must stay identical: the `version:` in `SKILL.md` frontmatter, and the version shown in the skill-active marker line** (`<emoji> v<version>`).
2. Copy **`skill-itself/`** into `releases/code-like-{name}/code-like-{name}_{version}_{date}/code-like-{name}/` (rename the inner folder to the skill name - that is what an agent imports). Only `skill-itself/` ships - `SUGGESTIONS-AND-QUESTIONS.md` and `example-files/` are workshop material and stay behind.
3. Write the release's `README.md` with release notes: what changed since the previous version.
4. **Package the upload zip** with `python tools/package_skill.py releases/code-like-{name}/code-like-{name}_{version}_{date}` - it builds a spec-correct, forward-slash zip with **`SKILL.md` at the zip root** (no wrapping folder) and verifies it reads back with its frontmatter intact. Three things make claude.ai report "No description found" / treat the skill as broken, and the script guards against all three: (a) a nested `skill-name/SKILL.md` instead of a root `SKILL.md`; (b) PowerShell `Compress-Archive`, which on Windows PowerShell 5.1 writes backslash separators the uploader can't parse - **never use it**; and (c) a frontmatter `description` with upload-hostile characters - a `#` (YAML comment indicator) or `: ` breaks the value, so keep the description plain text (backticks are risky too; braces and em-dashes are fine). The zip is a build artifact and is **gitignored** (`/releases/**/*.zip`); rebuild it any time with the script.
5. Update **both** Skills Trackers - add the release under the skill in `development/README.md`, and point `releases/README.md` at the new latest release.
6. If the development `SUGGESTIONS-AND-QUESTIONS.md` tracked the changes as "toward vX", update it to read as released in that version before copying, so the snapshot is accurate.

**On the claude.ai skill UI:** the "v2" chip next to an uploaded skill is claude.ai's own upload counter (it increments each time you replace the skill) - it is **not** our semver and there is no frontmatter field that overrides it. Our real version lives in the release folder name, the release `README.md`, and the `version:` frontmatter (which records it in the skill and may surface in the skill's details).

**Semver:** *patch* (`x.y.Z`) for fixes/clarifications, *minor* (`x.Y.0`) for additive conventions, *major* (`X.0.0`) for a breaking change to how the skill tells the agent to write code. Keep every past release folder frozen.

> The developer controls git and releases - offer to commit or cut a release, don't do it unprompted.
