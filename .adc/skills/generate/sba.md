---
id: "generate-sba"
title: "Generate Business Analysis"
category: "generate"
version: "1.0"
ai_role: "product-manager"
est_token_cost: 8000
depends_on:
  - ".adc/rules/base.md"
  - ".adc/rules/spec.md"
  - ".adc/roles/product-manager.md"
  - ".adc/templates/specification/sba.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/skills/interview/sba.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/workflow/boundaries/sba-b{NN}-{slug}.md"
  - "docs/workflow/interviews/sba-i{NN}-{slug}.md"
outputs:
  - path: "docs/specs/sba.md"
    description: "Business Analysis specification"
---

# Generate Business Analysis

## Purpose

Generate one member of the role-split requirements baseline from one confirmed Objective and the
existing `sba` interview. Record domain policies, decisions, eligibility,
calculations, workflow rules, exceptions, and business ownership; do not invent product
features or implementation details.

## Canonical command

```text
/adc-generate sba [--source <path-or-text>] [--file <path>]
```

Resolve exactly one Objective, one Business Analysis Boundary, and the applicable
`sba` interview. Stop on ambiguity instead of guessing.

## Boundary contract

- Boundary path: `docs/workflow/boundaries/sba-b{NN}-{slug}.md`.
- Boundary `requirements_baseline` MUST be `role-split`.
- Resolve the Boundary before reading generation inputs; create a `draft` Boundary from
  `.adc/templates/workflow/boundary.md` with `creation_method: generate` when absent.
- Preserve `refs.objective`, `refs.boundary`, `refs.interview`, `refs.impact_report`,
  `refs.primary`, `refs.related`, and declared upstream references.
- Generate only `docs/specs/sba.md`; do not create tasks or revise SRS.
- The role-split baseline is incomplete until the Functional Requirements and Non-Functional
  Requirements siblings also exist for the same Objective.

## Traceability contract

- Every generated rule has exactly one stable `BA-{COMPONENT}-{SEQUENCE}` Trace ID.
- The same IDs appear in the rule's heading, `trace_ids`, and Traceability Index.
- Use only business behavior supported by the Boundary and business interview; do not infer
  UI copy, database schema, algorithms, or technical mechanisms.
- Preserve source interview, Objective, and business owner references for every rule.

## Generation steps

1. Resolve the Objective, Boundary, `sba` interview, and existing target artifact.
2. Read the Boundary's In Scope, Out of Scope, Constraints, Inputs, and Expected Output.
3. Extract confirmed policies, actors, eligibility, conditions, calculations, outcomes,
   exceptions, approvals, audit, and communication obligations.
4. Record unresolved rule conflicts and approval needs as open questions.
5. Generate the target with `.adc/templates/specification/sba.md`.
6. Verify Boundary compliance, owner/source traceability, template structure, and non-orphan
   BA Trace IDs.

## Handoff

Business Analysis is the Product Manager-owned member of the role-split baseline. It is
consumed together with Functional Requirements and Non-Functional Requirements by downstream
specification work; it is not an alternate section of SRS.
