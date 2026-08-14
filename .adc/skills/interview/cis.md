---
id: "interview-cis"
title: "Interview CIS Boundary"
category: "interview"
version: "1.0"
ai_role: "implementation-analyst"
est_token_cost: 3500
depends_on:
  - ".adc/templates/workflow/interview.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/implementation-analyst.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/sds.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/workflow/boundaries/sds-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/cis-b{NN}-{slug}.md"
outputs:
  - path: "docs/workflow/interviews/cis-i{NN}-{slug}.md"
    description: "CIS Boundary clarification interview record"
---

# Interview CIS Boundary

## 1. Purpose

Clarify one CIS Boundary and its conceptual implementation context without changing the
upstream Objective, SDS, or CAS scope. This interview produces one durable interview record;
it does not generate or revise CIS itself.

## 2. Inputs

```text
/adc-interview cis [--boundary <boundary-path>] [--objective <objective-path>] [--sds <sds-path>] [--cas <cas-path>] [--file <cis-path>]
```

- Resolve exactly one CIS Boundary, Objective, SDS, CAS, SDS Boundary, and CAS Boundary.
- Read `docs/specs/cis.md` when it exists, together with all declared references, interviews,
  and impact evidence.
- Stop on missing or ambiguous artifacts and request explicit paths.

## 3. Rules

- Ask only questions that affect CIS Purpose, Scope, Constraints, Inputs, Expected Output,
  conceptual guidance, sequencing, integration, or traceability.
- Preserve the Objective, SDS, and CAS as authoritative upstream inputs.
- Keep CIS conceptual. Do not write executable algorithms or resolve CSS, STS, source-code,
  task, or execution-boundary decisions here.
- Create or update exactly one interview record using `.adc/templates/workflow/interview.md`.
- Save the record as `docs/workflow/interviews/cis-i{NN}-{slug}.md`.
- Set `meta.target` to `boundary`, `meta.category` to `interview-cis`, and
  `meta.owner_role` to `implementation-analyst`.
- Set `refs.target` and `refs.boundary` to the resolved CIS Boundary path.
- Preserve Objective, SDS, CAS, Boundaries, impact, and source references.
- Set the interview status to `clarified` only after the user confirms the result.
- Do not create CIS, another specification, task, source, test, or evidence artifact.

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The recommendation
is guidance only and must not be treated as the user's confirmation.

## 4. Question Areas

### Conceptual Scope

- Which SDS decisions must CIS explain or map into conceptual implementation guidance?
- Which CAS constraints must shape that guidance?
- Which file-level, executable, or testing concerns are out of scope?

### Upstream Traceability

- Which SDS and CAS IDs are authoritative for CIS?
- Which changed SDS or CAS Boundary Trace IDs affect conceptual guidance?
- Are any upstream decisions conflicting, incomplete, or still open?

### Guidance And Integration

- Which mapping, sequencing, integration patterns, and technical considerations are required?
- Which decisions should remain unresolved rather than be inferred?
- What must CIS hand off to CSS without defining file-level structure?

### Boundary And Acceptance

- Are CIS In Scope, Out of Scope, Constraints, and Expected Output explicit?
- Which conditions prove the CIS Boundary is ready for generation?
- Does the proposed guidance remain conceptual and traceable?

## 5. Steps

1. Resolve the CIS Boundary, Objective, SDS, CAS, and both upstream Boundaries.
2. Read all resolved artifacts and check for an existing interview covering the same Boundary.
3. Ask concise questions for conceptual scope, upstream Trace IDs, sequencing, integration,
   constraints, or unresolved decisions.
4. Record one `cis-i{NN}-{slug}.md` with `refs.target` and `refs.boundary` pointing to the CIS
   Boundary.
5. Record changed SDS/CAS Trace IDs, affected guidance items, confirmed facts, unknowns, and
   next action.
6. Set the outcome to `ready_for_boundary`, `ready_for_spec`, `needs_more_interview`, or
   `blocked`.

## 6. Handoff

Use the interview record to revise or confirm the CIS Boundary, then use
`.adc/skills/generate/cis.md` to generate or revise `docs/specs/cis.md`.

## 7. Output

Report the interview record path, CIS Boundary path, unresolved questions, changed SDS/CAS
Trace IDs, and whether the Boundary is ready for revision or CIS generation.
