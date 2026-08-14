---
id: "interview-css"
title: "Interview CSS Boundary"
category: "interview"
version: "1.0"
ai_role: "structure-designer"
est_token_cost: 3500
depends_on:
  - ".adc/templates/workflow/interview.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/structure-designer.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/specs/css.md"
  - "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/cis-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/css-b{NN}-{slug}.md"
outputs:
  - path: "docs/workflow/interviews/css-i{NN}-{slug}.md"
    description: "CSS Boundary clarification interview record"
---

# Interview CSS Boundary

## 1. Purpose

Clarify one CSS Boundary and its concrete structure context without changing the upstream
Objective, CAS, or CIS scope. This interview produces one durable interview record; it does
not generate or revise CSS itself.

## 2. Inputs

```text
/adc-interview css [--boundary <boundary-path>] [--objective <objective-path>] [--cas <cas-path>] [--cis <cis-path>] [--file <css-path>]
```

- Resolve exactly one CSS Boundary, Objective, CAS, CIS, CAS Boundary, and CIS Boundary.
- Read `docs/specs/css.md` when it exists, together with all declared references, interviews,
  and impact evidence.
- Stop on missing or ambiguous artifacts and request explicit paths.

## 3. Rules

- Ask only questions that affect CSS Purpose, Scope, Constraints, Inputs, Expected Output,
  structural responsibilities, or traceability.
- Preserve the Objective, CAS, and CIS as authoritative upstream inputs.
- Keep CSS limited to concrete structure: packages, modules, classes, functions, signatures,
  files, and responsibilities. Do not define behavior, algorithms, STS, source-code, task, or
  execution-boundary decisions here.
- Create or update exactly one interview record using `.adc/templates/workflow/interview.md`.
- Save the record as `docs/workflow/interviews/css-i{NN}-{slug}.md`.
- Set `meta.target` to `boundary`, `meta.category` to `interview-css`, and
  `meta.owner_role` to `structure-designer`.
- Set `refs.target` and `refs.boundary` to the resolved CSS Boundary path.
- Preserve Objective, CAS, CIS, Boundaries, impact, and source references.
- Set the interview status to `clarified` only after the user confirms the result.
- Do not create CSS, another specification, task, source, test, or evidence artifact.

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The recommendation
is guidance only and must not be treated as the user's confirmation.

## 4. Question Areas

### Structural Scope

- Which packages, modules, classes, functions, signatures, and files are in scope?
- Which behavior, algorithms, runtime decisions, or testing concerns are out of scope?
- Is each structural unit tied to one clear responsibility?

### Upstream Traceability

- Which CAS and CIS IDs are authoritative for the structure?
- Which changed CAS or CIS Boundary Trace IDs affect structural items?
- Are any architecture or conceptual guidance items incomplete or conflicting?

### Structure And Handoff

- Which file and package relationships are required?
- Which signatures, dependencies, and structural responsibilities must be explicit?
- What must CSS provide to STS and implementation task splitting?

### Boundary And Acceptance

- Are CSS In Scope, Out of Scope, Constraints, and Expected Output explicit?
- Which conditions prove the CSS Boundary is ready for generation?
- Does the proposed structure avoid introducing behavior or algorithms?

## 5. Steps

1. Resolve the CSS Boundary, Objective, CAS, CIS, and both upstream Boundaries.
2. Read all resolved artifacts and check for an existing interview covering the same Boundary.
3. Ask concise questions for structural scope, upstream Trace IDs, responsibilities,
   signatures, dependencies, or unresolved decisions.
4. Record one `css-i{NN}-{slug}.md` with `refs.target` and `refs.boundary` pointing to the CSS
   Boundary.
5. Record changed CAS/CIS Trace IDs, affected structural items, confirmed facts, unknowns, and
   next action.
6. Set the outcome to `ready_for_boundary`, `ready_for_spec`, `needs_more_interview`, or
   `blocked`.

## 6. Handoff

Use the interview record to revise or confirm the CSS Boundary, then use
`.adc/skills/generate/css.md` to generate or revise `docs/specs/css.md`.

## 7. Output

Report the interview record path, CSS Boundary path, unresolved questions, changed CAS/CIS
Trace IDs, and whether the Boundary is ready for revision or CSS generation.
