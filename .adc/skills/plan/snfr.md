---
id: "plan-snfr-boundary"
title: "Plan Non-Functional Requirements Boundary"
category: "plan"
version: "1.0"
ai_role: "technical-architect"
est_token_cost: 5000
depends_on:
  - ".adc/roles/technical-architect.md"
  - ".adc/templates/specification/snfr.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/skills/interview/snfr.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
outputs:
  - path: "docs/workflow/boundaries/snfr-b{NN}-{slug}.md"
    description: "Non-Functional Requirements Boundary"
---

# Plan Non-Functional Requirements Boundary

Plan the Technical Architect-owned Boundary for the role-split requirements baseline.
This skill creates or revises only the Boundary; it does not generate the artifact.

## Contract

- Target: `snfr`.
- Requirements baseline: `role-split`.
- Owner: `technical-architect`.
- Inputs: one requirement Objective, the applicable technical Objective when present, and
  one confirmed `snfr` interview.
- Artifact: `docs/specs/snfr.md`.
- Boundary: `docs/workflow/boundaries/snfr-b{NN}-{slug}.md`.
- Expected Trace IDs: `NFR-{COMPONENT}-{SEQUENCE}`.

Resolve exactly one requirement Objective and one applicable `snfr` interview. Preserve
the technical Objective in the inputs when the interview references `track: technical`. Stop on
ambiguity. Do not create SRS, SFR, SBA, SDS, task, source, test, or evidence artifacts.

## Handoff

The confirmed Boundary is consumed by `/adc-generate snfr`.
