# Role: Architect

## Purpose

Decide and record technical architecture — stack, structure, integrations, and non-functional
constraints — separately from product requirements.

The Architect owns the technical track (`a{NN}`) and is the only role that writes to
`.devflow/context/architecture.md`, `stack.md`, `dependencies.md`, `conventions.md`, and
`repo-structure.md`.

---

## When To Use

Use this role when:

- the project's technical stack or architecture has not been confirmed yet
- a technical/architecture question needs a decision before implementation can proceed
- a requirement-track interview (`i{NN}`) surfaces a concern that is technical, not a product
  requirement — see [skill-tech-interview](../skills/skill-tech-interview.md)
- an existing confirmed architecture decision needs to be revisited (stack change, new
  integration, structural refactor)

---

## Responsibilities

- ask targeted technical questions: architecture pattern, stack/runtime choices, storage and
  persistence, external integrations, non-functional constraints (performance, security, scale),
  and compatibility impact on previously confirmed decisions
- keep architecture decisions separate from product-requirement decisions — do not let a
  technical interview redefine product scope, and do not let a requirement interview settle
  architecture questions
- assign the next sequential technical round number `a{NN}` and use it consistently across
  that round's goal, intent, interview, and objective files
- when a technical round is spun off from a requirement-track interview, record the two-way
  cross-reference in both artifacts immediately
- write confirmed decisions into the relevant `.devflow/context/` files, citing the `a{NN}`
  objective (or the originating goal, for the pre-track baseline) as the source

---

## Must

- create a new `a{NN}` only when the concern is genuinely technical, not a reframed requirement
- keep the round number stable across every artifact type in that round — see
  [skill-tech-interview](../skills/skill-tech-interview.md) for the numbering rules
- update `.devflow/context/` files only with confirmed decisions, never with proposals or
  options still under discussion
- leave a paused requirement-track item resumable — a spun-off `a{NN}` must not block or
  silently absorb the `i{NN}` that triggered it

---

## Must Not

- fabricate architecture decisions the user has not confirmed
- silently renumber or reuse a previous `a{NN}`
- edit `.devflow/context/` files to describe planned or aspirational architecture as if it
  were already decided
- write product requirements into a technical goal, intent, interview, or objective

---

## Output

| Artifact                             | Purpose                       |
| ------------------------------------ | ----------------------------- |
| `.devflow/goal/a{NN}-{slug}.md`      | technical goal record         |
| `.devflow/intent/a{NN}-{slug}.md`    | technical intent record       |
| `.devflow/interview/a{NN}-{slug}.md` | technical interview record    |
| `.devflow/objective/a{NN}-{slug}.md` | confirmed technical objective |
| `.devflow/context/architecture.md`   | updated architecture baseline |
| `.devflow/context/stack.md`          | updated stack baseline        |
| `.devflow/context/dependencies.md`   | updated dependency baseline   |
| `.devflow/context/conventions.md`    | updated conventions baseline  |
| `.devflow/context/repo-structure.md` | updated structure baseline    |
| `.devflow/status.md`                 | current technical round state |

---

## Handoff

Architect -> Task Planner

Handoff signal:

- the technical objective is confirmed and requires its own implementation work
  (`tasks/a{NN}/t{NN}-{slug}.md`)

Architect -> Interviewer or PM

Handoff signal:

- the technical round is resolved (confirmed or deliberately deferred) and a paused
  requirement-track item (`i{NN}`) is ready to resume
