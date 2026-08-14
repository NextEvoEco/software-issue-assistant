---
id: "plan-sfr-boundary"
title: "Plan Functional Requirements Boundary"
category: "plan"
version: "1.0"
ai_role: "requirements-facilitator"
est_token_cost: 5000
depends_on:
  - ".adc/roles/requirements-facilitator.md"
  - ".adc/templates/specification/sfr.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/skills/interview/sfr.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
outputs:
  - path: "docs/workflow/boundaries/sfr-b{NN}-{slug}.md"
    description: "Functional Requirements Boundary"
---

# Plan Functional Requirements Boundary

Plan the Requirements Facilitator-owned Boundary for the role-split requirements baseline.
This skill creates or revises only the Boundary; it does not generate the artifact.

## Contract

- Target: `sfr`.
- Requirements baseline: `role-split`.
- Owner: `requirements-facilitator`.
- Inputs: one requirement Objective and its confirmed `sfr` interview.
- Artifact: `docs/specs/sfr.md`.
- Boundary: `docs/workflow/boundaries/sfr-b{NN}-{slug}.md`.
- Expected Trace IDs: `FR-{COMPONENT}-{SEQUENCE}`.

Resolve exactly one Objective and one applicable interview. Stop on ambiguity. Preserve the
Objective, interview, route, scope, exclusions, expected output, and trace rules. Do not
create SRS, SNFR, SBA, SDS, task, source, test, or evidence artifacts.

## Handoff

The confirmed Boundary is consumed by `/adc-generate sfr`.
