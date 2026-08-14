---
id: "generate-sfr"
title: "Generate Functional Requirements"
category: "generate"
version: "1.0"
ai_role: "requirements-facilitator"
est_token_cost: 8000
depends_on:
  - ".adc/rules/base.md"
  - ".adc/rules/spec.md"
  - ".adc/roles/requirements-facilitator.md"
  - ".adc/templates/specification/sfr.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/skills/interview/sfr.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/workflow/boundaries/sfr-b{NN}-{slug}.md"
  - "docs/workflow/interviews/i{NN}-{slug}.md"
outputs:
  - path: "docs/specs/sfr.md"
    description: "Functional Requirements specification"
---

# Generate Functional Requirements

## Purpose

Generate one member of the role-split requirements baseline from one confirmed Objective and
its `sfr` interview. This artifact records externally observable behavior and
acceptance criteria; it does not decide architecture, implementation mechanisms, or tests.

## Canonical command

```text
/adc-generate sfr [--source <path-or-text>] [--file <path>]
```

Resolve exactly one Objective, one Functional Requirements Boundary, and the applicable
`sfr` interview. Stop on ambiguity instead of guessing.

## Boundary contract

- Boundary path: `docs/workflow/boundaries/sfr-b{NN}-{slug}.md`.
- Boundary `requirements_baseline` MUST be `role-split`.
- Resolve the Boundary before reading generation inputs; create a `draft` Boundary from
  `.adc/templates/workflow/boundary.md` with `creation_method: generate` when absent.
- Preserve `refs.objective`, `refs.boundary`, `refs.interview`, `refs.impact_report`,
  `refs.primary`, and `refs.related`.
- Generate only `docs/specs/sfr.md`; do not create tasks or revise SRS.
- The role-split baseline is incomplete until the NFR and Business Analysis siblings also
  exist for the same Objective.

## Traceability contract

- Every generated requirement has exactly one stable `FR-{COMPONENT}-{SEQUENCE}` Trace ID.
- The same IDs appear in the item's heading, `trace_ids`, and Traceability Index.
- Do not create an FR outside the Boundary's Expected Trace IDs or In Scope content.
- Preserve source interview and Objective references for every item.

## Generation steps

1. Resolve the Objective, Boundary, `sfr` interview, and existing target artifact.
2. Read the Boundary's In Scope, Out of Scope, Constraints, Inputs, and Expected Output.
3. Extract only confirmed user-visible behaviors and testable acceptance criteria.
4. Record unresolved items as open questions rather than inventing requirements.
5. Generate the target with `.adc/templates/specification/sfr.md`.
6. Verify Boundary compliance, template structure, refs, and non-orphan FR Trace IDs.

## Handoff

Functional Requirements is the Requirements Facilitator-owned member of the role-split
baseline. It is consumed together with Non-Functional Requirements and Business Analysis by
downstream specification work; it is not an alternate section of SRS.
