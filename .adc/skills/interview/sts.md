---
id: "interview-sts"
title: "Interview STS Boundary"
category: "interview"
version: "1.0"
ai_role: "test-analyst"
est_token_cost: 4000
depends_on:
  - ".adc/templates/workflow/interview.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/test-analyst.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/srs.md OR docs/specs/sfr.md + docs/specs/snfr.md + docs/specs/sba.md"
  - "docs/specs/sds.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/specs/css.md"
  - "docs/specs/sts.md"
  - "docs/workflow/boundaries/srs-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/sds-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/cis-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/css-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/sts-b{NN}-{slug}.md"
outputs:
  - path: "docs/workflow/interviews/sts-i{NN}-{slug}.md"
    description: "STS Boundary clarification interview record"
---

# Interview STS Boundary

## 1. Purpose

Clarify one STS Boundary and its complete test-planning context without changing the upstream
Objective or silently expanding the STS scope. This interview produces one durable interview
record; it does not generate or revise STS or test code.

## 2. Inputs

```text
/adc-interview sts [--boundary <boundary-path>] [--objective <objective-path>] [--srs <srs-path>] [--sds <sds-path>] [--cas <cas-path>] [--cis <cis-path>] [--css <css-path>] [--file <sts-path>]
```

- Resolve exactly one STS Boundary, Objective, one complete requirements baseline (SRS or
  SFR + SNFR + SBA), SDS, CAS, CIS, CSS, and all applicable upstream Boundaries.
- Read existing STS when present, including its declared references and test Trace IDs.
- Read existing interviews and impact evidence referenced by the Boundaries before asking
  questions.
- Stop on missing or ambiguous artifacts and request explicit paths.

## 3. Rules

- Ask only questions that affect STS Purpose, Scope, Constraints, Inputs, Expected Output,
  observable test conditions, or traceability.
- Preserve the Objective, selected requirements baseline, and all downstream specifications as
  authoritative inputs.
- Keep STS implementation-agnostic. Do not write test code or resolve source-code, task, or
  execution-boundary decisions here.
- Create or update exactly one interview record using `.adc/templates/workflow/interview.md`.
- Save the record as `docs/workflow/interviews/sts-i{NN}-{slug}.md`.
- Set `meta.target` to `boundary`, `meta.category` to `interview-sts`, and
  `meta.owner_role` to `test-analyst`.
- Set `refs.target` and `refs.boundary` to the resolved STS Boundary path.
- Preserve Objective, all upstream specifications, Boundaries, impact, and source references.
- Set the interview status to `clarified` only after the user confirms the result.
- Do not create STS, test code, another specification, task, source, or evidence artifact.

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The recommendation
is guidance only and must not be treated as the user's confirmation.

## 4. Question Areas

### Test Scope

- Which user outcomes, requirements, designs, architecture constraints, integrations, and
  structural units must be covered?
- Which test layers or scenarios are explicitly out of scope?
- Are the expected results observable without prescribing a test framework?

### Upstream Traceability

- Which selected-baseline, SDS, CAS, CIS, and CSS Trace IDs are authoritative?
- Which changed upstream Boundary Trace IDs affect test strategy or test cases?
- Does each changed upstream item have the required test coverage?

### Test Conditions

- Which preconditions, actions, expected results, test data, environments, and failure paths
  are required?
- Which unit, integration, and end-to-end scenarios are mandatory?
- Which acceptance criteria remain open or need confirmation?

### Specification Boundary

- Does the STS Boundary stay within the Objective and all upstream specifications?
- Which implementation details must remain outside STS?
- Is the Boundary complete enough for test-code planning after STS confirmation?

## 5. Steps

1. Resolve the STS Boundary, Objective, five upstream specifications, and five upstream
   Boundaries.
2. Read all resolved artifacts and check for an existing interview covering the same Boundary.
3. Ask concise questions for test scope, observable conditions, upstream Trace IDs, acceptance,
   or unresolved dependencies.
4. Record one `sts-i{NN}-{slug}.md` with `refs.target` and `refs.boundary` pointing to the STS
   Boundary.
5. Record changed upstream Trace IDs, affected test items, confirmed facts, unknowns, and next
   action.
6. Set the outcome to `ready_for_boundary`, `ready_for_spec`, `needs_more_interview`, or
   `blocked`.

## 6. Handoff

Use the interview record to revise or confirm the STS Boundary, then use
`.adc/skills/generate/sts.md` to generate or revise `docs/specs/sts.md`.

## 7. Output

Report the interview record path, STS Boundary path, unresolved questions, changed upstream
Trace IDs, and whether the Boundary is ready for revision or STS generation.
