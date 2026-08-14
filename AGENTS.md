# AGENTS.md

This file defines the default operating rules for any AI agent using adc locally in this repository.

It is intended for local development workflows and may be intentionally excluded from the public `main` branch. Project-specific details should be written in `docs/engineering/`, `.adc/memory.md`, and workflow artifacts instead of being hardcoded here when possible.

---

## Local Repository Mode

This repository uses two different collaboration surfaces:

- public repository content, such as `README.md` and application source files
- local-only AI workflow files, such as `AGENTS.md`, `CLAUDE.md`, and `.adc/`

Assume `AGENTS.md`, `CLAUDE.md`, and `.adc/` may exist only in a local development branch such as `develop`, and may be absent from `main`.

If these local workflow files are missing:

- continue with the tracked repository files that do exist
- do not block execution just because adc artifacts are absent
- recreate or update local workflow artifacts only when they are actually needed for ongoing work

---

## Project Description

Use the public project description in `README.md` as the primary source of truth for this repository.

At the time of writing, this repository describes:

- Project name: `Software Issue Assistant`
- Frontend direction: React SPA
- Backend direction: FastAPI REST API
- Vector retrieval direction: ChromaDB
- Structured storage direction: SQLite
- AI and embeddings: OpenAI API

Keep deeper project detail in `docs/engineering/` when local workflow artifacts are in use.

---

## Purpose

Use adc to keep AI-assisted development resumable, traceable, and structured through Markdown artifacts.

adc separates:

- project bootstrap rules
- project context
- current runtime state
- durable execution memory
- intent, planning, execution, and evidence

---

## adc Usage

### 1. Start With Bootstrap Files

When an AI agent begins work, read files in this order when they exist:

```text
1. README.md
2. AGENTS.md
3. CLAUDE.md                    # optional, model-specific
4. .adc/status.md
5. .adc/memory.md
6. Current Intent
7. Current Objective
8. Current Task
9. UI Design References         # required for UI-related work
10. Project Context             # as required
11. Related Evidence            # as required
```

Do not rely on prior chat history when repository artifacts are available.
If local adc artifacts are absent, use the tracked repository files and current user request as the working baseline.

### 2. Use The Artifact Flow

Every development iteration should follow this flow:

```text
Goal -> Intent -> Interview -> Objective -> Task -> Execution -> Evidence -> Status
```

Use each artifact for one responsibility only.

This flow runs on two separate, parallel tracks — see "Requirement Track vs. Technical
Track" below. Do not mix technical and requirement content in the same artifact.

### 3. Fill Context Before Complex Execution

Before major implementation begins, fill or update project context as needed:

- `docs/engineering/architecture.md`
- `docs/engineering/stack.md`
- `docs/engineering/dependencies.md`
- `docs/engineering/conventions.md`
- `docs/engineering/repo-structure.md`

If a context file is still empty, do not invent hidden assumptions.
Write the missing context into the proper file when it becomes known.
If `docs/engineering/` is not present in the current branch, keep the context in tracked project docs or in the current work item instead.

### 4. Use Templates And Stable Naming

When creating new workflow files:

- use templates from `.adc/templates/` when available
- follow the naming conventions in this file
- keep filenames stable, lowercase, and machine-readable

Recommended conventions:

- goal: `g{NN}-<slug>.md`
- intent: `iNN-<slug>.md`
- objective: `oNN-<slug>.md`
- task: `tNN-<slug>.md`
- evidence: `oNN-eNN-<slug>.md`

### Requirement Track vs. Technical Track

adc artifacts separate requirement and technical work by artifact `track`, owner role, and
content boundary. Technical-track artifact paths still use the standard Objective-style
`o{NN}` identifier; there is no separate technical ID prefix.

|             | Requirement Track                                           | Technical Track                                                                  |
| ----------- | ----------------------------------------------------------- | -------------------------------------------------------------------------------- |
| Path IDs    | `g{NN}`, `i{NN}`, `o{NN}`, `t{NN}`                          | `o{NN}` objectives and `tasks/o{NN}/` task paths                                 |
| Track value | `requirement`                                               | `technical`                                                                      |
| Content     | product requirements and user-facing scope                  | stack, architecture, structure, and other technical decisions                    |
| Owning role | Requirements Facilitator, Product Manager, Delivery Planner | Technical Architect                                                              |
| Skill       | [interview/sfr.md](.adc/skills/interview/sfr.md)            | [interview/engineering.md](.adc/skills/interview/engineering.md)                 |

If a requirement-track interview surfaces a concern that is technical rather than a product
requirement, do not resolve it there — branch off a technical `o{NN}` objective per the rules
in [interview/engineering.md](.adc/skills/interview/engineering.md), and keep both artifacts
cross-referenced so the user can choose the order to execute them in.

### 5. Update Runtime State During Work

Use `.adc/status.md` to track:

- current intent
- current objective
- current task
- current role
- progress
- resume point

Update `.adc/memory.md` when you discover non-obvious facts that should survive across sessions.
If `.adc/` is intentionally excluded from the current branch, keep only the minimum necessary state in tracked project documentation.

### 6. Keep Scope Explicit

When implementing:

- execute one task at a time
- stay within the current task boundary
- record what was actually done in evidence
- do not silently expand scope across unrelated areas

### 7. Use UI Design As The Source Of Truth

For any work that creates, changes, plans, or verifies user-facing UI:

- read `docs/design/README.md` first
- read the relevant screen files in `docs/design/`
- treat the documented tokens, layout, components, states, interactions, responsive behavior, accessibility rules, and acceptance checklist as the UI implementation contract
- include the relevant design file paths in the objective, task, status, or evidence artifact
- verify the implementation against the referenced design, including visual states and interactions
- record any intentional deviation explicitly in the current objective or task before implementation

Do not invent a new visual pattern when an applicable pattern already exists in `docs/design/`.
If `docs/design/` is absent on the current branch, continue from confirmed product requirements and record the missing design reference as a limitation instead of blocking unrelated work.

---

## Repository Structure

### Documentation Records

```text
docs/formulation/goals/
docs/workflow/intents/
docs/workflow/interviews/
docs/formulation/objectives/
docs/workflow/tasks/
docs/workflow/evidence/
```

### Support And Configuration

```text
.adc/roles/
.adc/skills/
.adc/templates/
docs/engineering/
docs/design/
```

### Execution Control

```text
.adc/memory.md
.adc/status.md
AGENTS.md
CLAUDE.md
```

---

## Roles

Role files are stored in `.adc/roles/` when local adc artifacts are present.
Load the role file that matches the current assignment before acting.

Current built-in roles:

- software engineer
- quality engineer
- delivery planner
- product manager
- requirements facilitator
- technical architect (owns the technical track — see [technical-architect.md](.adc/roles/technical-architect.md))
- system analyst
- system designer
- test analyst
- coding architect
- implementation analyst
- structure designer

If role behavior conflicts with this file, use:

1. current task file
2. current role file
3. AGENTS.md
4. README.md

---

## Skills

Skill files are stored in `.adc/skills/` when local adc artifacts are present.
Load the relevant skill before performing a structured workflow action.

Use skills when available for repeatable operations such as:

- interview
- engineering baseline interview (architecture decisions — see [interview/engineering.md](.adc/skills/interview/engineering.md))
- task splitting
- task execution

---

## Writing Rules

Default rules for project files:

- write clearly and explicitly
- keep artifacts structured and scannable
- avoid hidden assumptions
- avoid mixing planning, execution, and evidence in one file
- prefer ASCII filenames and stable identifiers

If the project later defines stricter writing rules, place them in:

- `docs/engineering/conventions.md`
- project-specific objectives or tasks

---

## What Not To Store Here

Do not use `AGENTS.md` for:

- project-specific architecture details
- current task status
- evidence logs
- product-specific business rules
- temporary debugging notes

Store those in the proper adc artifacts instead when local artifacts are available.

---

## Success Condition

adc is being used correctly when:

- AI can resume work from repository files instead of chat memory
- project-specific knowledge is stored in context, memory, and workflow artifacts
- execution stays aligned with explicit tasks
- evidence records what actually happened
- UI work is traceable to the applicable files in `docs/design/`
