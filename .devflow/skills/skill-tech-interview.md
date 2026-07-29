# Skill: Technical Interview

**Trigger:** the project's technical stack/architecture is not confirmed yet, an existing
architecture decision needs revisiting, or a requirement-track interview
([skill-interview](skill-interview.md)) surfaces a concern that is technical rather than a
product requirement
**Primary Role:** Architect

---

## Purpose

Decide technical architecture through a structured interview, kept on a separate numbered
track from product requirements, and write confirmed decisions into `.devflow/context/`.

---

## Reading Order

```text
1. README.md
2. AGENTS.md
3. CLAUDE.md                    # optional
4. .devflow/status.md
5. .devflow/memory.md
6. .devflow/goal/roadmap.md
7. Existing .devflow/goal/, intent/, interview/, objective/ files with an `a{NN}` ID
8. .devflow/context/architecture.md, stack.md, dependencies.md, conventions.md, repo-structure.md
9. The originating requirement-track artifact, if this round was spun off from one (its i{NN})
```

---

## Numbering Rules

These rules define the technical track and are the reason it exists: to keep architecture
decisions identifiable and sequenced separately from product-requirement decisions.

1. **One shared round number.** All technical-layer artifacts for one decision cycle — goal,
   intent, interview, and objective — share a single identifier `a{NN}`. Its tasks live under
   `.devflow/tasks/a{NN}/t{NN}-{slug}.md`. This mirrors how `i{NN}` is already shared between
   intent and interview on the requirement track, extended to all five artifact types.
2. **Separate from the requirement track.** `a{NN}` never reuses or overlaps `g{N}`, `i{NN}`,
   `o{N}`, or `t{NN}`. Finding the next `a{NN}` means scanning `.devflow/goal/`,
   `.devflow/intent/`, `.devflow/interview/`, and `.devflow/objective/` for the highest
   existing `a{NN}` and incrementing by one. If none exist, the round is `a01`.
3. **Established at initialization, adjustable later.** A technical round is normally created
   first, at project start, to confirm the baseline stack and architecture. It is not locked
   after that — a later round (`a02`, `a03`, ...) can revisit or change any earlier decision.
   Record the change in the new round; do not edit a past round's files to rewrite history.
4. **Branch off mid-interview when a technical concern surfaces.** If, while running a
   requirement-track interview, a concern turns out to be technical rather than a product
   requirement, do not resolve it inside that interview. Create the next `a{NN}` round
   alongside the requirement-track artifact in progress, and record a two-way cross-reference
   (see `## 6. Cross-Track Reference` in [goal-template.md](../templates/goal-template.md) and
   `## 4. Clarified Constraints` in the interview template).

   **Example:** the technical track is at `a02` and the requirement track is at `i07`
   (confirmed), about to produce `i08`. Interviewing `i08` reveals a needed technical
   adjustment. Create `a03` at the same time as `i08`, cross-referenced to it. The user can
   then choose to execute `a03` before `i08` if `i08` depends on the technical change, or
   defer `a03` and continue `i08` if it does not.
5. **Tasks are optional per round.** Only create `.devflow/tasks/a{NN}/` when the technical
   decision requires implementation work of its own, distinct from whatever requirement-track
   task triggered it.

---

## Steps

### 1. Determine The Round Number

- scan for the highest existing `a{NN}` across goal/intent/interview/objective
- the new round is that number + 1, or `a01` if none exist

### 2. Record The Branch-Off, If Any

- if this round exists because a requirement-track interview surfaced a technical concern,
  write the cross-reference into both the new `a{NN}` artifacts and the originating `i{NN}`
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

For UI-related work, include the applicable `.devflow/design/` acceptance checklist and visual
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

- Does the proposed decision conflict with confirmed content in `.devflow/context/`?
- Does it require migration, re-indexing, data conversion, API changes, or UI design changes?
- Which existing objectives or tasks depend on the decision?
- Is the decision reversible, and what is the cost of changing it later?

When a technical choice changes user-facing behavior, cross-reference the applicable
`.devflow/design/` files and record whether the design must also change.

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

Using `a{NN}` as the ID for every file in this round:

- `.devflow/goal/a{NN}-{slug}.md` — from `goal-template.md`
- `.devflow/intent/a{NN}-{slug}.md` — from `intent-template.md`
- `.devflow/interview/a{NN}-{slug}.md` — from `interview-template.md`
- `.devflow/objective/a{NN}-{slug}.md` — from `objective-template.md`, once clarification is
  sufficient

### 6. Update Context

Update only the `.devflow/context/` files actually affected by the confirmed decision:

- `architecture.md`, `stack.md`, `dependencies.md`, `conventions.md`, `repo-structure.md`

Cite the `a{NN}` objective as the source of each update.

Use this mapping:

| Interview Category | Primary Context Destination |
| ------------------ | --------------------------- |
| system shape, frontend/backend boundary, integrations, reliability | `architecture.md` |
| languages, frameworks, runtimes, database engines, tooling | `stack.md` |
| libraries, external services, versions, vendor constraints | `dependencies.md` |
| security practices, testing expectations, review and support procedures | `conventions.md` |
| repositories, application areas, deployment/config locations, generated files | `repo-structure.md` |

If a confirmed decision does not fit an existing context file, record it in the technical
objective and memory. Do not create a new context category silently.

### 7. Update Status

- reflect the technical round's state in `.devflow/status.md`
- if a requirement-track item is paused waiting on this round, make that visible

---

## Outputs

| Artifact                             | Purpose                       |
| ------------------------------------ | ----------------------------- |
| `.devflow/goal/a{NN}-{slug}.md`      | technical goal record         |
| `.devflow/intent/a{NN}-{slug}.md`    | technical intent record       |
| `.devflow/interview/a{NN}-{slug}.md` | clarified technical interview |
| `.devflow/objective/a{NN}-{slug}.md` | confirmed technical objective |
| `.devflow/context/*.md`              | updated technical baseline    |
| `.devflow/status.md`                 | current technical round state |
