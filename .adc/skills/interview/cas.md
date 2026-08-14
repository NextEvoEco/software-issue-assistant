---
id: "interview-cas"
title: "Interview CAS Boundary"
category: "interview"
version: "1.0"
ai_role: "coding-architect"
est_token_cost: 3500
depends_on:
  - ".adc/templates/workflow/interview.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/coding-architect.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/cas.md"
  - "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
outputs:
  - path: "docs/workflow/interviews/cas-i{NN}-{slug}.md"
    description: "CAS Boundary clarification interview record"
---

# Interview CAS Boundary

## 1. Purpose

Clarify one CAS Boundary and its architecture context without changing the upstream Objective
or silently expanding the CAS scope. This interview produces one durable interview record; it
does not generate or revise CAS itself.

## 2. Inputs

```text
/adc-interview cas [--boundary <boundary-path>] [--objective <objective-path>] [--file <cas-path>]
```

- Resolve exactly one CAS Boundary and Objective.
- Read `docs/specs/cas.md` when it exists, together with referenced engineering context,
  interviews, and impact evidence.
- Stop on missing or ambiguous artifacts and request explicit paths.

## 3. Rules

- Ask only questions that affect CAS Purpose, Scope, Constraints, Inputs, Expected Output,
  architecture decisions, or traceability.
- Preserve the Objective as the upstream product and delivery boundary.
- Keep CAS focused on programming architecture, technology constraints, module boundaries,
  interfaces, and assurance criteria. Do not resolve SDS, CIS, CSS, STS, source-code, task, or
  execution-boundary decisions here.
- Create or update exactly one interview record using `.adc/templates/workflow/interview.md`.
- Save the record as `docs/workflow/interviews/cas-i{NN}-{slug}.md`.
- Set `meta.target` to `boundary`, `meta.category` to `interview-cas`, and
  `meta.owner_role` to `coding-architect`.
- Set `refs.target` and `refs.boundary` to the resolved CAS Boundary path.
- Preserve Objective, CAS, engineering, impact, and source references.
- Set the interview status to `clarified` only after the user confirms the result.
- Do not create CAS, another specification, task, source, test, or evidence artifact.

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The recommendation
is guidance only and must not be treated as the user's confirmation.

## 4. Question Areas

### Architecture Scope

- Which architecture layers, modules, interfaces, and technology constraints are in scope?
- Which implementation, design, structure, or testing concerns are out of scope?
- Does the Boundary describe one coherent architecture responsibility?

### Objective Traceability

- Which Objective outcomes and constraints must CAS support?
- Which Objective Trace IDs changed and what architecture items are affected?
- Are any architecture constraints assumptions rather than confirmed decisions?

### Architecture Decisions

- Which layers, module boundaries, interface contracts, and technologies are confirmed?
- Which options, tradeoffs, compatibility, security, or operational concerns remain open?
- Which decisions belong to SDS, CIS, CSS, or STS instead?

### Assurance And Handoff

- Which architecture rules must be enforceable or verifiable?
- What must CAS provide to SDS/CIS/CSS without defining their outputs?
- Is the Boundary ready for CAS generation?

## 5. Steps

1. Resolve the CAS Boundary and Objective.
2. Read the Boundary, Objective, existing CAS, and all declared references.
3. Ask concise questions for architecture scope, decisions, constraints, assurance, or
   traceability gaps.
4. Record one `cas-i{NN}-{slug}.md` with `refs.target` and `refs.boundary` pointing to the CAS
   Boundary.
5. Record changed Objective Trace IDs, affected architecture items, confirmed facts, unknowns,
   and next action.
6. Set the outcome to `ready_for_boundary`, `ready_for_spec`, `needs_more_interview`, or
   `blocked`.

## 6. Handoff

Use the interview record to revise or confirm the CAS Boundary, then use
`.adc/skills/generate/cas.md` to generate or revise `docs/specs/cas.md`.

## 7. Output

Report the interview record path, CAS Boundary path, unresolved questions, changed Objective
Trace IDs, and whether the Boundary is ready for revision or CAS generation.
