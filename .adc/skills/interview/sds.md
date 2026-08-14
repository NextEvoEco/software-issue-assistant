---
id: "interview-sds"
title: "Interview SDS Boundary"
category: "interview"
version: "1.0"
ai_role: "system-designer"
est_token_cost: 3500
depends_on:
  - ".adc/templates/workflow/interview.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/system-designer.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/srs.md"
  - "docs/specs/sds.md"
  - "docs/workflow/boundaries/srs-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/sds-b{NN}-{slug}.md"
outputs:
  - path: "docs/workflow/interviews/sds-i{NN}-{slug}.md"
    description: "SDS Boundary clarification interview record"
---

# Interview SDS Boundary

## 1. Purpose

Clarify one SDS Boundary and its design context without changing the upstream Objective or
silently expanding the SDS scope. This interview produces one durable interview record; it
does not generate or revise the SDS itself.

## 2. Inputs

```text
/adc-interview sds [--boundary <boundary-path>] [--objective <objective-path>] [--srs <srs-path>] [--file <sds-path>]
```

- Resolve exactly one SDS Boundary, Objective, SRS, and SRS Boundary.
- Read the existing SDS when present, including its declared references and current design
  Trace IDs.
- Read existing interview and impact evidence referenced by the Boundaries before asking
  questions.
- Stop on missing or ambiguous artifacts and request explicit paths.

## 3. Rules

- Ask only questions that affect SDS Purpose, Scope, Constraints, Inputs, Expected Output,
  design acceptance conditions, or traceability.
- Preserve the Objective as the upstream product and delivery boundary.
- Keep SDS decisions abstract and implementation-neutral. Do not resolve CAS, CIS, CSS, STS,
  source-code, test-code, task, or execution-boundary decisions here.
- Create or update exactly one interview record using `.adc/templates/workflow/interview.md`.
- Save the record as `docs/workflow/interviews/sds-i{NN}-{slug}.md`.
- Set `meta.target` to `boundary`, `meta.category` to `interview-sds`, and
  `meta.owner_role` to `system-designer`.
- Set `refs.target` and `refs.boundary` to the resolved SDS Boundary path.
- Preserve Objective, SRS, Boundary, impact, and source references.
- Set the interview status to `clarified` only after the user confirms the result.
- Do not create SDS, another specification, task, source, test, or evidence artifact.

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The recommendation
is guidance only and must not be treated as the user's confirmation.

## 4. Question Areas

### Design Scope

- Which SRS requirements are included in this design Boundary?
- Which components, interactions, interfaces, or operational concerns are out of scope?
- Does the design remain abstract rather than language- or file-specific?

### Upstream Requirements

- Which SRS requirements are authoritative for the design?
- Which SRS Boundary Trace IDs changed and what design items are affected?
- Are any requirements ambiguous, conflicting, or missing acceptance context?

### Design Decisions

- Which component responsibilities and interactions are confirmed?
- Which interface, error, cross-cutting, or operational decisions remain open?
- Which decisions must be deferred to CAS, CIS, CSS, or STS?

### Traceability And Acceptance

- Does each planned design item trace to an existing SRS ID?
- Which design outputs must be present for SDS generation to be complete?
- Are the Boundary's In Scope, Out of Scope, Constraints, and Expected Output testable?

## 5. Steps

1. Resolve the SDS Boundary, Objective, SRS, and SRS Boundary.
2. Read all resolved artifacts and check for an existing interview covering the same Boundary.
3. Ask concise questions for scope, design decisions, dependencies, acceptance, or
   traceability gaps.
4. Record one `sds-i{NN}-{slug}.md` using `.adc/templates/workflow/interview.md`, with
   `refs.target` and `refs.boundary` pointing to the SDS Boundary.
5. Record changed SRS Trace IDs, affected design items, confirmed facts, unknowns, and next
   action.
6. Set the outcome to `ready_for_boundary`, `ready_for_spec`, `needs_more_interview`, or
   `blocked`.

## 6. Handoff

Use the interview record to revise or confirm the SDS Boundary, then use
`.adc/skills/generate/sds.md` to generate or revise `docs/specs/sds.md`.

## 7. Output

Report the interview record path, SDS Boundary path, unresolved questions, changed SRS Trace
IDs, and whether the Boundary is ready for revision or SDS generation.
