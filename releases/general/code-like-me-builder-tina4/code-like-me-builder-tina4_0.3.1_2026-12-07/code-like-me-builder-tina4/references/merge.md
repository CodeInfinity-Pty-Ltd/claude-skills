# Mode 4: Merging code-like skills into a full-stack skill

Each person has their **own** `code-like-{name}`. When a project needs a single skill spanning several styles - several people, or several layers (a full-stack skill) - **merge** the relevant source skills into a new, separately-named skill. Read this in **Mode 4**.

## Principles
- **Build one per person first.** The default is always a personal `code-like-{name}` per developer. Merge is only for combining distinct, already-captured styles - not a substitute for capturing one person's full stack (for that, just grow their single skill).
- **Sources stay intact.** Merging never edits the source skills; it produces a **new** skill (e.g. `code-like-acme-fullstack`, or a project name) in `development/`, which is then a normal skill.
- **One owner per area.** A merged skill is strongest when each layer/area has one authoritative source - e.g. person A owns the backend conventions, person B owns the data layer. Decide ownership up front.

## Inputs
- The source skills to merge (their `skill-itself/` folders - released or in-development).
- A **name** for the merged skill and what it is *for* (which project, which layers).
- How overlaps should resolve (see below) - the developers' call, not yours.

## How
1. **Scaffold the new skill** like any other (`development/<merged-name>/skill-itself/…`) with its own frontmatter, version, skill-active marker, and `SUGGESTIONS-AND-QUESTIONS.md`.
2. **Map each source's dimensions** (blueprint list). For each dimension, note which sources have an opinion.
3. **Resolve per dimension:**
   - **No overlap** → carry that one source's convention in, attributed in the decision log.
   - **Agree** → carry the shared convention in once.
   - **Conflict** → a decision only the developers can make. Surface it as a **fillable list** (which source wins for this dimension, or a new combined rule); don't silently pick. Record the decision and its rationale.
4. **Compose, don't concatenate** - the merged `SKILL.md` is one coherent map, not two skills stapled together. Keep the house style and section structure; one set of references.
5. **Carry pairing forward** - if the sources defer to framework skills (e.g. Tina4 → the `tina4-*` skills), the merged skill keeps those deferrals.
6. **Record provenance** - in `SUGGESTIONS-AND-QUESTIONS.md`, note which source each convention came from, each source skill's **version**, and how each conflict was resolved, so the merge can be re-run when a source changes.
7. **Self-test + release** like any skill (Mode 2 release flow, the packager, semver).

## Keeping it in sync
A merged skill is a **snapshot** of its sources. When a source changes, the merge does not update itself - re-run the affected part (treat it as a Mode 2 update on the merged skill, citing the source change and bumping the recorded source versions).

## When NOT to merge
- One person across their own layers → grow their single `code-like-{name}`.
- A project that only needs one person's style → import that skill directly.
