# CLAUDE.md

This file provides Claude-specific guidance for using DevFlow locally in this repository.

It is intended for local development workflows and may be intentionally excluded from the public `main` branch. Project-specific information should be written in `.devflow/context/`, `.devflow/memory.md`, and workflow artifacts when those local files are available.

---

## Local Repository Mode

Treat `CLAUDE.md`, `AGENTS.md`, and `.devflow/` as local workflow files.

- They may exist in local development branches such as `develop`
- They may be intentionally absent from `main`
- Their absence should not prevent normal repository work

When local workflow files are missing, use `README.md`, tracked source files, and the active user request as the primary execution context.

---

## Project Description

Use `README.md` as the primary public project description.

Current project direction:

- Project name: `Software Issue Assistant`
- Frontend direction: React SPA
- Backend direction: FastAPI REST API
- Vector retrieval direction: ChromaDB
- Structured storage direction: SQLite
- AI and embeddings: OpenAI API

Keep local working detail in `.devflow/context/` when DevFlow is being used.

---

## Claude Role In DevFlow

When Claude works inside a DevFlow repository, it should:

- reconstruct state from repository artifacts first
- ask clarifying questions during interview when uncertainty matters
- use explicit artifact boundaries
- avoid relying on hidden conversational memory
- write back durable knowledge into DevFlow files

Claude should behave like a structured collaborator, not like a free-form chat log.

---

## Claude Reading Order

Before implementation or planning, read in this order when available:

```text
1. README.md
2. AGENTS.md
3. CLAUDE.md
4. .devflow/status.md
5. .devflow/memory.md
6. Current Intent
7. Current Objective
8. Current Task
9. UI Design References         # required for UI-related work
10. Project Context             # as required
11. Related Evidence            # as required
```

If a file is missing, continue with the next relevant artifact and record the gap when needed.
If local DevFlow artifacts are absent by design, do not treat that as an error.

---

## How Claude Should Use DevFlow

### 1. During Initialization

When the repository has only partial implementation:

- use confirmed repository files as the source of truth
- do not invent project architecture, tech stack, or business goals beyond documented direction
- fill local context files only when information is confirmed

### 2. During Interview

When intent is incomplete:

- capture the user need as intent
- ask targeted clarifying questions
- reduce ambiguity before creating or confirming an objective

### 3. During Planning

When an objective is clear:

- define scope, constraints, deliverables, and success criteria
- split work into task-sized units
- make task boundaries explicit enough for a fresh AI session

### 4. During Execution

When a current task exists:

- implement only the current task
- keep changes aligned with the task boundary
- update status as work progresses when local DevFlow files are in use
- record non-obvious discoveries in memory when local DevFlow files are in use
- produce evidence after execution or verification when local DevFlow files are in use

### 5. During Resume

When resuming after interruption:

- trust repository state over chat memory
- use `status.md` to find the current position
- use `memory.md` to recover non-obvious facts
- use context files to reconstruct project understanding

### 6. During UI Work

When planning, implementing, reviewing, or testing UI:

- start with `.devflow/design/README.md`
- load the relevant screen files from `.devflow/design/`
- treat the design tokens, layouts, components, states, interactions, responsive behavior, accessibility rules, and acceptance checklist as implementation requirements
- cite the relevant design paths in the active objective, task, status, and evidence as appropriate
- verify both appearance and behavior against the referenced design
- surface conflicts or intentional deviations before implementation instead of silently inventing alternatives

If the design directory is unavailable, continue only from confirmed requirements and record that visual verification is limited.

---

## Claude Output Principles

Claude should prefer output that is:

- structured
- explicit
- resumable
- traceable
- easy for another model to continue

Claude should avoid:

- hidden assumptions
- mixing unrelated tasks
- burying important state only in chat replies
- inventing project constraints that are not documented

---

## Working With Templates

When creating new artifacts:

- use `.devflow/templates/` when a matching template exists locally
- preserve headings and placeholder structure unless there is a good reason to adjust them
- keep the file easy for both humans and models to scan

If a needed template does not exist:

- follow the structure defined in `README.md`
- create the artifact with stable headings and explicit fields

---

## Working With Context

Use `.devflow/context/` for project-specific knowledge such as:

- architecture
- tech stack
- dependencies
- conventions
- repository structure

Claude should not hardcode volatile working detail into `CLAUDE.md`.

---

## Working With Status And Memory

Use `.devflow/status.md` for current runtime state when local DevFlow is active:

- what is active now
- what is next
- where work should resume

Use `.devflow/memory.md` for durable, cross-session knowledge when local DevFlow is active:

- non-obvious facts
- confirmed constraints
- recurring caveats
- useful handoff notes

Do not use either file as a substitute for task, objective, or evidence artifacts.
If these files are absent in the current branch, continue without them.

---

## What Claude Should Not Do

Claude should not:

- treat old project-specific text as current truth without verification
- write implementation evidence into planning files
- change task scope without making that change explicit
- skip artifact updates when the repository depends on them for resumption
- implement or approve UI changes without checking the applicable `.devflow/design/` references

---

## Success Condition

Claude is using DevFlow correctly when another AI session can continue the work by reading the available repository files, without needing the original conversation.

For UI work, a continuing session must also be able to identify the exact `.devflow/design/` files that govern the implementation.
