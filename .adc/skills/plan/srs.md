---
id: "plan-srs-boundary"
title: "Plan SRS Boundary"
category: "plan"
version: "1.0"
ai_role: "system-analyst"
est_token_cost: 8000
depends_on:
  - ".adc/roles/system-analyst.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/srs.md"
outputs:
  - path: "docs/workflow/boundaries/srs-b{NN}-{slug}.md"
    description: "SRS specification boundary"
---

# Plan SRS Boundary

## Purpose

Define the scope, constraints, traceability expectations, and expected output for one SRS
Boundary. This skill plans the Boundary only; it does not generate `docs/specs/srs.md`.

## Canonical command

```text
/adc-plan srs [--objective <objective-path>] [--source <path-or-text>] [--file <boundary-path>]
```

## Input contract

- Resolve exactly one Objective from the explicit path or the active artifact chain.
- Read the Objective and use it as the outcome and scope authority.
- Do not require SDS, CAS, CIS, CSS, STS, source code, or test code; SRS is parallel with
  CAS.

## Boundary contract

- `meta.requirements_baseline`: `srs`
- `meta.target`: `srs`
- `meta.phase`: `specification`
- `meta.status`: `draft` until human confirmation
- `meta.creation_method`: `plan`
- `meta.owner_role`: `system-analyst`
- `meta.id` and the file path: `srs-b{NN}-{slug}` and
  `docs/workflow/boundaries/srs-b{NN}-{slug}.md`
- `refs.objective`: the resolved Objective path
- `refs.artifact`: `docs/specs/srs.md`
- `refs.upstream`: `[]`
- `relations.depends_on`: the Objective path and any explicitly declared supporting input

Preserve existing interview, impact-report, primary, related, and change-control references
when revising a draft Boundary.

## Planning workflow

1. Validate the target and resolve one Objective; stop on missing or ambiguous candidates.
2. Load this skill, the base and specification rules, the system-analyst role, and the
   Boundary template.
3. Choose the next available `NN` and a stable slug, unless `--file` identifies the exact
   Boundary path.
4. Record Purpose, In Scope, Out of Scope, Constraints, Inputs, Expected Output,
   Traceability Rules, Open Questions, and Confirmation using the Boundary template.
5. Create or revise only the SRS Boundary. Do not modify the Objective or generate SRS.
6. Verify that all metadata, Objective references, scope limits, and output paths are
   deterministic and complete.

If a confirmed Boundary already exists, do not overwrite it. Stop and report the existing
path for explicit review or revision.

## Handoff

The resulting Boundary is consumed by `/adc-generate srs`.
