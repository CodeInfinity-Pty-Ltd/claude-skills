# `.READMEs` Documentation Structure

How Schalk lays out project documentation. The reference implementation is the **Hertex Project Documentation** repo (`hertex-project-documentation`). Mirror its structure when documenting a project.

Documentation lives at two levels, and both use the same conventions (index files, back-links, tables):
1. **A central docs repo** — documents a whole system/infrastructure across many services (the Hertex layout below).
2. **A per-service `READMEs/`** — lives inside a single service repo and documents just that service. Typical pages: `architecture.md`, `configuration.md`, `development.md`, `kafka-topics.md`, `notifications.md`, `processing.md`, and topic sub-folders (e.g. `export-objects/`) with their own `README.md`. A good `architecture.md` opens with a prose overview, an ASCII data-flow diagram, a components table (path → responsibility), and a reliability section — a solid template for a service's own docs.

## Top-level layout

```
<project-docs>/
├── README.md                 # the master index (links + one-line descriptions)
├── READMEs/                  # all documentation lives under here
│   ├── <topic>/
│   │   ├── README.md         # that topic's own index
│   │   └── <page>.md
│   ├── services/
│   │   ├── README.md         # index of all services
│   │   ├── service-connections.md
│   │   └── <service-name>/
│   │       ├── README.md     # service overview
│   │       ├── functionality.md
│   │       ├── kafka.md
│   │       └── env.md
│   └── ...
├── diagrams/                 # architecture images
└── docs/                     # PDFs, briefings, external docs
```

## The master `README.md`

A pure index. Each entry is a `###` heading that links to a topic's `README.md`, followed by a one-line description. Example (Hertex):

```markdown
# Hertex Project Documentation

This repository contains different markdown files explaining certain aspects of ...

## Index

### [Services](READMEs/services/README.md)

Contains content laying out the different services.

### [Kafka](READMEs/kafka/README.md)

Contains data about the different kafka topics and how to adjust offsets for consumers.
```

## Topic index `README.md`

Each topic folder opens with a back-link, a title, a short intro, and an `## Index` of links to its pages/sub-folders with one-line descriptions. See `READMEs/services/README.md`.

## Back-link header (every non-root page)

Every page below the master README opens with a tiny back-link to its parent index:

```markdown
###### [<---back](../README.md)
```

(`../README.md`, `../../README.md`, or `README.md` depending on depth — point at the parent index.)

## Per-service documentation set

Each service folder carries four files:

- **`README.md`** — overview: repository URL, a paragraph on what it does, then `## Documentation` (links to the three files below), `## Tech Stack`, and `## Additional Notes` (cron jobs, external integrations, notable deps, caveats). See `READMEs/services/product-service/README.md`.
- **`functionality.md`** — the main functions/endpoints, with method + path + a one-line purpose, and the supporting classes/middleware. See `gift-card-service/functionality.md`.
- **`kafka.md`** — the Kafka topics the service produces and consumes.
- **`env.md`** — the environment variables **as a table**: `| Variable | Description | Default / Notes |`. Note in-code vs `.env-example` divergences, and mark secrets. See `gift-card-service/env.md`.

## Writing style

- Keep index descriptions to one line.
- Be concrete and honest in notes — call out caveats and divergences (e.g. "`requirements.txt` is UTF-16 encoded and diverges from `pyproject.toml`").
- Link related pages rather than duplicating content.

## Planning & dev-meta folders (dot-prefixed)

Anything the running program doesn't need lives in a hidden `.`-prefixed folder, kept out of deployed images and sorted to the top of the file index (see the house-style rule). Alongside `.findings/`:

- **`.plan/<feature>/`** — planning docs for one feature: a `README.md` (overview + a Done / To-do checklist) plus a detailed plan file. "Planning only, no code" — written before the work starts.
- **`.plans/`** — several self-contained plans, one numbered folder each (`01…`), each with its own `README.md` (module contracts, the house-style constraints it must meet, the test bar, a "done when" checklist, links back into the source docs) plus whatever ad-hoc `*.md` the plan needs (`reconciliation.md`, `pilot-checklist.md`, …). The top-level `.plans/README.md` is the index, with a **dependency-graph table** of which plans can run in parallel vs last.
- **`.DEVELOPMENT/suggestions/<topic>/`** — a proposal / design-doc set: numbered markdown `00`–`09` + a `README.md` index + a `reference/` subfolder for raw inputs, compiled to one PDF (pandoc + xelatex; author "Schalk", "Drafted with Claude Code"). A final "design-and-build brief" **references** the earlier docs rather than repeating them, written to hand to a downstream build session; analysis of a reference implementation is captured as an **adopt / adapt / avoid** table.
