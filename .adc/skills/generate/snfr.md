---
id: "generate-snfr"
title: "Generate Non-Functional Requirements"
category: "generate"
version: "1.0"
ai_role: "technical-architect"
est_token_cost: 8000
depends_on:
  - ".adc/rules/base.md"
  - ".adc/rules/spec.md"
  - ".adc/roles/technical-architect.md"
  - ".adc/templates/specification/snfr.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/skills/interview/snfr.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/workflow/boundaries/snfr-b{NN}-{slug}.md"
  - "docs/workflow/interviews/snfr-i{NN}-{slug}.md"
outputs:
  - path: "docs/specs/snfr.md"
    description: "Non-Functional Requirements specification"
---

# Generate Non-Functional Requirements

## Purpose

Generate one member of the role-split requirements baseline from the requirement Objective,
the applicable technical Objective when present, and its `snfr` interview. Capture
measurable quality attributes and enforceable
technical constraints without turning the artifact into an implementation plan.

## Canonical command

```text
/adc-generate snfr [--source <path-or-text>] [--file <path>]
```

Resolve exactly one requirement Objective, the applicable technical Objective when the
interview references `track: technical`, one Non-Functional Requirements Boundary, and
the applicable `snfr` interview. Stop on ambiguity instead of guessing.

## Boundary contract

- Boundary path: `docs/workflow/boundaries/snfr-b{NN}-{slug}.md`.
- Boundary `requirements_baseline` MUST be `role-split`.
- Resolve the Boundary before reading generation inputs; create a `draft` Boundary from
  `.adc/templates/workflow/boundary.md` with `creation_method: generate` when absent.
- Preserve the requirement Objective in `refs.objective`; preserve the technical Objective in
  `refs.technical_objective` when present. Also preserve `refs.boundary`, `refs.interview`, `refs.impact_report`,
  `refs.primary`, `refs.related`, and declared upstream references.
- Generate only `docs/specs/snfr.md`; do not create tasks or source code.
- The role-split baseline is incomplete until the Functional Requirements and Business
  Analysis siblings also exist for the same Objective.

## Traceability contract

- Every generated requirement has exactly one stable `NFR-{COMPONENT}-{SEQUENCE}` Trace ID.
- The same IDs appear in the item's heading, `trace_ids`, and Traceability Index.
- Use only quality requirements and technical constraints supported by the Boundary and
snfr interview; do not infer thresholds or architecture decisions.
- Preserve source interview and Objective references for every item.

## Generation steps

1. Resolve the requirement Objective, applicable technical Objective, Boundary, `snfr`
   interview, and existing target.
2. Read the Boundary's In Scope, Out of Scope, Constraints, Inputs, and Expected Output.
3. Extract confirmed performance, reliability, security, compatibility, operations, cost,
   and other quality constraints; distinguish required from aspirational targets.
4. Record unresolved thresholds and trade-offs as open questions.
5. Generate the target with `.adc/templates/specification/snfr.md`.
6. Verify Boundary compliance, measurable targets where applicable, refs, and non-orphan
   NFR Trace IDs.

## Handoff

Non-Functional Requirements is the Technical Architect-owned member of the role-split
baseline. It is consumed together with Functional Requirements and Business Analysis by
downstream specification work; it is not an alternate section of SRS.
