# Repository Structure Context

## Purpose

Use this file to explain how the repository is organized so AI can navigate it correctly.

## When To Fill

Fill this file when the repository contains meaningful code or supporting directories beyond the DevFlow starter layout.

**Maintained by:** the Architect role, through
[skill-tech-interview.md](../skills/skill-tech-interview.md). Update this file only from a
confirmed technical-track decision (`a{NN}`), and cite the source objective per entry.

## Suggested Sections

### Top-Level Directories

As of this writing, no application source code exists yet (`src/` has not been created).
Current top-level layout:

- `.devflow/` — local DevFlow workflow artifacts (goal, intent, interview, objective,
  task, evidence, context, roles, skills, templates, status, memory)
- `docs/design/` — UI design mockups (self-contained HTML)
- `docs/guide/` — public user guide (installation, configuration, deployment, usage) —
  currently a template scaffold, see `docs/guide/README.md`
- `docs/technology/` — public technical documentation (architecture, stack, API,
  contributing, testing) — currently a template scaffold, see `docs/technology/README.md`
- `AGENTS.md`, `CLAUDE.md` — local AI workflow rules
- `README.md`, `LICENSE` — public repository root

### Main Application Areas

{Not yet created. Fill in once `src/` (or equivalent) exists — e.g. backend/frontend
split, per `stack.md`.}

### Generated Or Derived Files

{None yet. Expected candidates once implemented: build output (`dist/`), local vector/
data storage (`storage/`), dependency directories (`node_modules/`, `.venv/`) — confirm
against the real `.gitignore` before relying on this list.}

### Safe Edit Areas

{Not yet applicable — no implementation exists. `docs/design/`, `docs/guide/`, and
`docs/technology/` are safe to edit today; treat `.devflow/` structural files (templates,
skills, roles) as requiring the same care as code once implementation begins.}

### Areas Requiring Extra Caution

- `.devflow/goal/g0-technical-stack.md` and `roadmap.md` — referenced by multiple other
  artifacts; changing them without updating references can orphan links
- `AGENTS.md` — the master index other DevFlow files assume is kept current
