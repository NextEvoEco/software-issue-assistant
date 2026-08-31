---
id: "interview-engineering"
title: "Engineering Baseline Interview"
category: "interview"
version: "1.0"
ai_role: "technical-architect"
est_token_cost: 3000
depends_on:
  - ".adc/templates/formulation/goal.md"
  - ".adc/templates/formulation/intent.md"
  - ".adc/templates/workflow/interview.md"
  - ".adc/templates/formulation/objective.md"
  - "docs/engineering/"
outputs:
  - path: "docs/formulation/goals/o{NN}-{slug}.md"
    description: "Engineering baseline goal record"
  - path: "docs/formulation/intents/o{NN}-{slug}.md"
    description: "Engineering baseline intent record"
  - path: "docs/workflow/interviews/o{NN}-{slug}.md"
    description: "Engineering baseline interview record"
  - path: "docs/formulation/objectives/o{NN}-{slug}.md"
    description: "Engineering baseline objective record"
  - path: "docs/engineering/*.md"
    description: "Updated technical baseline"
  - path: ".adc/status.md"
    description: "Technical round state"
---

# Skill: Engineering Baseline Interview

## Purpose

Establish the initial engineering baseline through a structured interview and write confirmed
architecture, stack, dependency, convention, and repository decisions into `docs/engineering/`.
This is the technical-track initialization flow. It does not produce the role-split `snfr`
artifact; product-level non-functional requirements use [snfr.md](snfr.md).

---

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The recommendation
is guidance only and must not be treated as the user's confirmation.

## Reading Order

```text
1. README.md
2. AGENTS.md
3. CLAUDE.md                    # optional
4. .adc/status.md
5. .adc/memory.md
6. docs/formulation/goals/roadmap.md
7. Existing docs/workflow/interviews/ and docs/formulation/objectives/ files with a technical `o{NN}` ID
8. docs/engineering/architecture.md, stack.md, dependencies.md, conventions.md, repo-structure.md
9. The originating requirement-track artifact, if this round was spun off from one (its i{NN})
```

---

## Numbering Rules

These rules define the technical track and are the reason it exists: to keep architecture
decisions identifiable without introducing a separate artifact path prefix.

1. **Use Objective-style paths.** Technical-track artifacts use `o{NN}` objective identifiers
   and `docs/workflow/tasks/o{NN}/` task paths. The track is identified by metadata
   (`track: technical`), owner role, references, and content boundary, not by a separate ID
   prefix.
2. **Create the next technical Objective.** Find the next `o{NN}` by scanning existing
   technical goal, intent, interview, and objective artifacts that use `o{NN}`. Do not reuse
   an existing Objective ID.
   If the confirmed technical objective later requires implementation work, Phase 3 task
   planning writes its task plan to `docs/workflow/tasks/o{NN}/plan.md` and task files to
   `docs/workflow/tasks/o{NN}/t{NN}-{slug}.md`.
3. **Established at initialization, adjustable later.** A technical Objective is normally
   created first at project start to confirm the baseline stack and architecture. It is not
   locked after that — a later technical Objective can revisit or change any earlier decision.
   Record the change in the new Objective; do not edit a past Objective's files to rewrite
   history.
4. **Branch off mid-interview when a technical concern surfaces.** If, while running a
   requirement-track interview, a concern turns out to be technical rather than a product
   requirement, do not resolve it inside that interview. Create the next technical `o{NN}` Objective
   alongside the requirement-track artifact in progress, and record a two-way cross-reference
   (see `## 6. Notes` in [goal.md](../../templates/formulation/goal.md) and
   `## 4. Clarified Constraints` in the interview template).

   **Example:** the latest technical Objective is `o02` and the requirement track is at `i07`
   (confirmed), about to produce `i08`. Interviewing `i08` reveals a needed technical
   adjustment. Create `o03` at the same time as `i08`, cross-referenced to it. The user can
   then choose to execute `o03` before `i08` if `i08` depends on the technical change, or
   defer `o03` and continue `i08` if it does not.
5. **Tasks are optional per Objective.** Only create `docs/workflow/tasks/o{NN}/plan.md` and
   `docs/workflow/tasks/o{NN}/t{NN}-{slug}.md` files through Phase 3 task planning when the
   technical decision requires implementation work of its own, distinct from whatever
   requirement-track task triggered it.

---

## Steps

### 1. Determine The Objective Number

- scan for the highest existing technical `o{NN}` across goal/intent/interview/objective
- the new technical Objective is that number + 1, or `o01` if none exist

### 2. Record The Branch-Off, If Any

- if this technical Objective exists because a requirement-track interview surfaced a technical concern,
  write the cross-reference into both the new technical `o{NN}` artifacts and the originating `i{NN}`
  artifact before continuing

### 3. Ask Clarifying Technical Questions

Cover only categories that can materially affect the current decision. Do not force every
question into every round. For each category, record its state as `confirmed`, `open`,
`deferred`, or `not_applicable`.

#### A. System Shape And Frontend/Backend Boundary

- Is the product frontend-only, backend-only, or full stack?
- Are frontend and backend kept in one repository or separate repositories?
- Are they built and deployed together or as independent applications?
- Does the frontend call a REST API, GraphQL API, server actions, or another boundary?
- Is server-side rendering, a backend-for-frontend, background worker, or scheduled job needed?
- Which components must run locally, and which may depend on hosted services?

#### B. Technology Stack And Toolchain

- Which languages, frameworks, runtimes, and supported versions are required?
- Which package managers, build tools, linters, formatters, and type checkers are required?
- Are there existing organization standards or dependencies that must be reused?
- Which stack choices are fixed, preferred, replaceable, or still undecided?
- What browser, operating-system, device, or runtime compatibility must be supported?

#### C. Data, Storage, And Database

- What data is stored, who owns it, and what is the expected volume and growth?
- Is structured, document, object, cache, search, vector, or time-series storage needed?
- Which database or storage engine is required, and why?
- What schema, migration, transaction, consistency, indexing, and retention needs exist?
- Are backup, restore, archival, deletion, import/export, or data residency required?
- How are local development data, test data, and production data separated?

#### D. APIs And External Integrations

- Which internal APIs, third-party services, identity providers, queues, or webhooks are needed?
- What authentication, rate limits, timeouts, retries, idempotency, and fallback behavior apply?
- What happens when an integration is unavailable, slow, duplicated, or returns partial data?
- Are API versioning, compatibility, sandbox environments, or vendor exit plans needed?

#### E. Security, Privacy, And Compliance

- What authentication and authorization model is required?
- What roles, permissions, tenant boundaries, or administrative actions exist?
- What sensitive, personal, confidential, or regulated data is handled?
- What encryption, secret management, audit logging, retention, deletion, or masking is required?
- What input validation, upload restrictions, dependency scanning, abuse prevention, and rate
  limiting are required?
- Are there legal, contractual, privacy, or security standards that must be met?
- Which security risks require threat modeling or human security review?

#### F. Testing And Quality

- Which unit, integration, contract, end-to-end, visual, accessibility, performance, and security
  tests are needed?
- Which behaviors are critical enough to block a release when tests fail?
- What coverage expectations, test environments, fixtures, mocks, or test-data rules apply?
- Which checks must run locally, in CI, before merge, or after deployment?
- What manual verification remains necessary, and who accepts the result?

For UI-related work, include the applicable `docs/design/` acceptance checklist and visual
states in the test strategy.

#### G. Non-Functional Requirements

- What response-time, throughput, concurrency, startup-time, or resource limits apply?
- What scale is expected now, and what growth should be planned for?
- What availability, reliability, fault-tolerance, recovery-time, and recovery-point targets apply?
- What observability is required: logs, metrics, traces, alerts, health checks, or audit events?
- What accessibility, localization, usability, portability, or offline requirements exist?
- What cost, hosting, licensing, energy, or operational constraints must be respected?

Use measurable targets where they matter. Mark aspirational goals separately from release
requirements.

Keep this category focused on technical feasibility, mechanisms, tradeoffs, and engineering
constraints. Product-level NFR acceptance targets belong in [snfr.md](snfr.md) and should be
cross-referenced rather than redefined here.

#### H. Deployment, Operations, And Technical Support

- Which environments are needed: local, development, test, staging, production?
- Where and how will the system be hosted, configured, released, rolled back, and upgraded?
- Is CI/CD, infrastructure as code, containerization, or environment provisioning required?
- Who operates the system and who provides technical support after release?
- What support hours, service level, escalation path, ownership, and response expectations apply?
- What diagnostics must support staff have: logs, health status, correlation IDs, audit trails,
  admin tools, or safe data export?
- Are runbooks, troubleshooting guides, architecture diagrams, API documentation, user support
  documentation, or training required?
- How are incidents, security reports, dependency updates, compatibility issues, and end-of-life
  decisions handled?

#### I. Compatibility And Decision Impact

- Does the proposed decision conflict with confirmed content in `docs/engineering/`?
- Does it require migration, re-indexing, data conversion, API changes, or UI design changes?
- Which existing objectives or tasks depend on the decision?
- Is the decision reversible, and what is the cost of changing it later?

When a technical choice changes user-facing behavior, cross-reference the applicable
`docs/design/` files and record whether the design must also change.

### 4. Summarize And Confirm

- separate confirmed decisions from options still open
- summarize each relevant category as `confirmed`, `open`, `deferred`, or `not_applicable`
- distinguish hard requirements from preferences and recommended defaults
- record decision rationale, tradeoffs, owner, and revisit trigger for consequential choices
- identify decisions that require a specialist or human review, such as security, legal,
  infrastructure, database migration, or production operations
- ask the user to confirm before writing artifacts

Do not treat silence as confirmation. If the user does not know an answer, propose a conservative
default with its tradeoff and leave it `open` or `deferred` until explicitly accepted.

### 5. Write Artifacts

Using `o{NN}` as the ID for this technical Objective:

- `docs/formulation/goals/o{NN}-{slug}.md` — from `.adc/templates/formulation/goal.md`
- `docs/formulation/intents/o{NN}-{slug}.md` — from `.adc/templates/formulation/intent.md`
- `docs/workflow/interviews/o{NN}-{slug}.md` — from `.adc/templates/workflow/interview.md`
- `docs/formulation/objectives/o{NN}-{slug}.md` — from `.adc/templates/formulation/objective.md`, once clarification is
  sufficient

Use `.adc/templates/workflow/interview.md` for the interview record and set
`meta.category: interview-engineering`, `meta.target: engineering`,
`meta.track: technical`, and `meta.owner_role: technical-architect`.

### 6. Update Context

Update only the `docs/engineering/` files actually affected by the confirmed decision:

- `architecture.md`, `stack.md`, `dependencies.md`, `conventions.md`, `repo-structure.md`

Cite the technical `o{NN}` Objective as the source of each update.

Use this mapping:

| Interview Category                                                            | Primary Context Destination |
| ----------------------------------------------------------------------------- | --------------------------- |
| system shape, frontend/backend boundary, integrations, reliability            | `architecture.md`           |
| languages, frameworks, runtimes, database engines, tooling                    | `stack.md`                  |
| libraries, external services, versions, vendor constraints                    | `dependencies.md`           |
| security practices, testing expectations, review and support procedures       | `conventions.md`            |
| repositories, application areas, deployment/config locations, generated files | `repo-structure.md`         |

If a confirmed decision does not fit an existing context file, record it in the technical
objective and memory. Do not create a new context category silently.

### 7. Update Status

- reflect the technical Objective state in `.adc/status.md`
- if a requirement-track item is paused waiting on this technical Objective, make that visible

When the interview identifies a product-level quality attribute, hand it off to
`/adc-interview snfr` and preserve the cross-reference. Do not convert unresolved architecture
decisions into requirements, and do not create `docs/specs/snfr.md` from this interview.

---

## Outputs

| Artifact                                      | Purpose                                  |
| --------------------------------------------- | ---------------------------------------- |
| `docs/formulation/goals/o{NN}-{slug}.md`      | technical goal record                    |
| `docs/formulation/intents/o{NN}-{slug}.md`       | technical intent record                  |
| `docs/workflow/interviews/o{NN}-{slug}.md`    | clarified engineering baseline interview |
| `docs/formulation/objectives/o{NN}-{slug}.md` | confirmed technical objective            |
| `docs/engineering/*.md`                       | updated technical baseline               |
| `.adc/status.md`                              | current technical Objective state        |
