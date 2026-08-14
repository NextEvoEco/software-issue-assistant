---
id: "interview-srs"
title: "Interview SRS Boundary"
category: "interview"
version: "1.0"
ai_role: "system-analyst"
est_token_cost: 3000
depends_on:
  - ".adc/templates/workflow/interview.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/roles/system-analyst.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/srs.md"
  - "docs/workflow/boundaries/srs-b{NN}-{slug}.md"
outputs:
  - path: "docs/workflow/interviews/srs-i{NN}-{slug}.md"
    description: "SRS Boundary clarification interview record"
---

# Interview SRS Boundary

## 1. Purpose

Clarify one SRS Boundary and its requirements context without changing the upstream
Objective or silently expanding the SRS scope. This interview produces one durable interview
record; it does not generate or revise the SRS itself.

## 2. Inputs

### 2.1 Syntax

```text
/adc-interview srs [--boundary <boundary-path>] [--objective <objective-path>] [--file <srs-path>]
```

### 2.2 Resolution

- Resolve exactly one SRS Boundary under
  `docs/workflow/boundaries/srs-b{NN}-{slug}.md`.
- Resolve exactly one upstream Objective and read `docs/specs/srs.md` when it exists.
- If the Boundary, Objective, or SRS candidate is missing or ambiguous, stop and request an
  explicit path or the missing artifact.
- Read existing interview and impact evidence referenced by the Boundary before asking
  questions.

## 3. Rules

- Ask only questions that affect SRS Purpose, Scope, Constraints, Inputs, Expected Output,
  acceptance conditions, or traceability.
- Preserve the Objective as the upstream product and delivery boundary; do not rewrite or
  broaden it during the interview.
- Keep the SRS solution-neutral. Do not resolve SDS, CAS, CIS, CSS, STS, source-code, test-code,
  task, or implementation decisions inside this interview.
- Create or update exactly one interview record using `.adc/templates/workflow/interview.md`.
- Save the record as `docs/workflow/interviews/srs-i{NN}-{slug}.md`.
- Set `meta.target` to `boundary`, `meta.category` to `interview-srs`, and
  `meta.owner_role` to `system-analyst`.
- Set `refs.target` and `refs.boundary` to the resolved SRS Boundary path.
- Preserve `refs.primary` and related Objective, SRS, impact, and source references.
- Set the interview status to `clarified` only after the user confirms the interview result.
- Do not create a separate interview-result artifact, SRS, SDS, CAS, CIS, CSS, STS, task,
  source, test, or evidence artifact.

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The recommendation
is guidance only and must not be treated as the user's confirmation.

## 4. Question Areas

Use only the areas that matter for the resolved SRS Boundary.

### Purpose And Outcome

- What user or system outcome must the SRS define?
- Why is this outcome within the current Objective?
- What would count as a complete SRS result?

### Scope

- Which functional capabilities are In Scope?
- Which capabilities, integrations, users, or lifecycle states are explicitly Out of Scope?
- Does the Boundary cover one coherent requirement set without design or implementation work?

### Requirements And Constraints

- Which functional requirements, non-functional requirements, and constraints are confirmed?
- Which performance, security, compatibility, accessibility, data, or operational constraints
  are mandatory?
- Which items are assumptions or open questions rather than requirements?

### Traceability

- Which Objective success criteria must be represented by SRS requirements?
- Which changed Boundary Trace IDs require clarification or requirement updates?
- Are any existing `FR-*`, `NFR-*`, or `CON-*` identifiers affected?

### Neutrality And Acceptance

- Are the expected behaviors observable and testable without prescribing implementation?
- Which acceptance conditions must remain explicit in the SRS Boundary?
- Which decisions belong to SDS, CAS, CIS, CSS, or STS instead of SRS?

## 5. Steps

### Step 1: Resolve Context

1. Resolve the SRS Boundary and Objective.
2. Read the Boundary, Objective, existing SRS, and all declared references.
3. Check `docs/workflow/interviews/` for an existing SRS interview covering the same Boundary
   to avoid duplicate records.

### Step 2: Ask Clarifying Questions

Ask concise questions only for uncertainty that affects SRS scope, requirements, constraints,
acceptance, or traceability. Separate confirmed facts from assumptions and remaining unknowns.

### Step 3: Record Interview

1. Create or update one `srs-i{NN}-{slug}.md` under `docs/workflow/interviews/`.
2. Use `.adc/templates/workflow/interview.md` as the only interview artifact template.
3. Set `refs.target` and `refs.boundary` to
   `docs/workflow/boundaries/srs-b{NN}-{slug}.md`.
4. Record the Objective, Boundary, SRS context, questions and answers, confirmed facts,
   remaining unknowns, and next action.
5. Set the outcome to `ready_for_boundary`, `ready_for_spec`, `needs_more_interview`, or
   `blocked` as appropriate.

### Step 4: Handoff

Use the interview record to revise or confirm the SRS Boundary, then use
`.adc/skills/generate/srs.md` to generate or revise `docs/specs/srs.md`. Preserve Objective,
Boundary, interview, impact, and requirement Trace ID references.

## 6. Output

| Output           | Purpose                                                                     |
| ---------------- | --------------------------------------------------------------------------- |
| Interview record | Durable SRS Boundary clarification record under `docs/workflow/interviews/` |

Completion must report the interview record path, SRS Boundary path, unresolved questions,
and whether the Boundary is ready for revision or SRS generation.
