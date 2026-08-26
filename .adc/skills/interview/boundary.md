---
id: "interview-boundary"
title: "Interview Specification Boundary"
category: "interview"
version: "1.0"
ai_role: "specification-owner"
est_token_cost: 2500
depends_on:
  - ".adc/templates/workflow/boundary.md"
  - ".adc/templates/workflow/interview.md"
  - ".adc/roles/system-analyst.md"
  - ".adc/roles/system-designer.md"
  - ".adc/roles/test-analyst.md"
  - ".adc/roles/coding-architect.md"
  - ".adc/roles/implementation-analyst.md"
  - ".adc/roles/structure-designer.md"
  - "docs/formulation/objectives/"
  - "docs/specs/"
  - "docs/workflow/boundaries/"
outputs:
  - path: "docs/workflow/interviews/i{NN}-{slug}.md"
    description: "Boundary clarification interview record"
---

# Interview Specification Boundary

## 1. Purpose

Clarify one specification Boundary without changing the upstream Objective or silently
expanding the target specification.

The Boundary interview is a Specification workflow action. It produces one durable Interview
record; it does not produce a second result artifact and does not generate the specification.

## 2. Inputs

### 2.1 Syntax

```bash
/adc-interview boundary [--target srs|sds|sts|cas|cis|css] [--boundary <boundary-path>] [--objective <objective-path>]
```

### 2.2 Parameters

| Parameter   | Type   | Required | Default  | Description                                                       |
| ----------- | ------ | -------- | -------- | ----------------------------------------------------------------- |
| `target`    | string | No       | inferred | Specification target: `srs`, `sds`, `sts`, `cas`, `cis`, or `css` |
| `boundary`  | string | No       | inferred | Existing Boundary path under `docs/workflow/boundaries/`          |
| `objective` | string | No       | inferred | Upstream Objective path                                           |

If `boundary` is omitted, locate the unique Boundary matching the target and current Objective.
If more than one candidate exists, ask the user to select one before continuing.

## 3. Preconditions

- The target is one of `srs | sds | sts | cas | cis | css`.
- The target Boundary exists or can be resolved from the current Objective and target.
- Read the Objective, target Boundary, target specification when it exists, and all declared
  upstream artifacts before asking questions.
- Read any existing Interview records and Impact Report referenced by the Boundary.

## 4. Rules

- Ask only questions that clarify the Boundary's purpose, scope, constraints, inputs, expected
  output, dependencies, or open questions.
- Preserve the Objective as the upstream product and delivery boundary. Do not rewrite or
  broaden it during a Boundary interview.
- Keep the target Boundary filename in the form
  `docs/workflow/boundaries/{target}-b{NN}-{slug}.md`.
- Create or update exactly one Interview record using `.adc/templates/workflow/interview.md`.
- Set the Interview record `refs.target` and `refs.boundary` to the target Boundary path.
- Record the Boundary path in the Interview record even when no questions remain open.
- A confirmed interview may provide facts for a Boundary revision, but does not directly
  generate the target specification.
- Do not create a separate interview-result artifact, specification, task, source code, test
  code, or evidence artifact.

## Question Recommendation Rule

Before every question, provide a **Recommendation**, the **Rationale** (why it is
recommended), and an **Impact Assessment** (scope, traceability, and next-step impact). The recommendation
is guidance only and must not be treated as the user's confirmation.

## 5. Question Areas

Use only the areas that matter for the target Boundary.

### Scope

- What must this specification cover?
- What must remain out of scope?
- Does the Boundary stay within the Objective and target specification responsibility?

### Inputs And Dependencies

- Which upstream artifacts are authoritative for this target?
- Are all entries in `refs.upstream` and `relations.depends_on` correct?
- Is an existing interview or Impact Report relevant to the Boundary?

### Constraints

- Which constraints are confirmed?
- Which assumptions or unknowns block generation?
- Are expected outputs and acceptance conditions specific enough?

### Traceability

- Does the Boundary preserve `refs.objective`?
- Does the target artifact preserve `refs.boundary`, `refs.interview`, and
  `refs.impact_report` when applicable?

## 6. Steps

### Step 1: Resolve Context

1. Resolve `target`, the Boundary path, and the upstream Objective.
2. Read the resolved Boundary and all declared upstream artifacts.
3. Check existing Interview records to avoid creating a duplicate record for the same Boundary.

### Step 2: Ask Clarifying Questions

Ask concise questions only for uncertainties that affect Boundary scope, constraints, inputs,
dependencies, expected output, or traceability.

### Step 3: Record Interview

1. Create or update one `i{NN}-{slug}.md` under `docs/workflow/interviews/`.
2. Use `.adc/templates/workflow/interview.md` as the only Interview artifact template.
3. Set `meta.target` to `boundary` and `meta.owner_role` to `specification-owner`.
4. Set `refs.target` and `refs.boundary` to
   `docs/workflow/boundaries/{target}-b{NN}-{slug}.md`.
5. Record confirmed facts, remaining unknowns, and whether the Boundary is ready for revision
   or generation.
6. Set the Interview status to `clarified` only after the user confirms the record.

### Step 4: Handoff

Use the target generation skill to revise or generate the specification with the Boundary and
Interview record as inputs. Preserve the Objective and upstream dependency traceability.

## 7. Output

| Output           | Purpose                                                                 |
| ---------------- | ----------------------------------------------------------------------- |
| Interview record | Durable Boundary clarification record under `docs/workflow/interviews/` |

Completion must report the Interview record path, Boundary path, unresolved questions, and
whether the Boundary is ready for revision or specification generation.
