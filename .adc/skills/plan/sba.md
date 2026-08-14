---
id: "plan-sba-boundary"
title: "Plan Business Analysis Boundary"
category: "plan"
version: "1.0"
ai_role: "product-manager"
est_token_cost: 5000
depends_on:
  - ".adc/roles/product-manager.md"
  - ".adc/templates/specification/sba.md"
  - ".adc/templates/workflow/boundary.md"
  - ".adc/skills/interview/sba.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
outputs:
  - path: "docs/workflow/boundaries/sba-b{NN}-{slug}.md"
    description: "Business Analysis Boundary"
---

# Plan Business Analysis Boundary

Plan the Product Manager-owned Boundary for the role-split requirements baseline. This skill
creates or revises only the Boundary; it does not generate the artifact.

## Contract

- Target: `sba`.
- Requirements baseline: `role-split`.
- Owner: `product-manager`.
- Inputs: one requirement Objective and one confirmed `sba` interview.
- Artifact: `docs/specs/sba.md`.
- Boundary: `docs/workflow/boundaries/sba-b{NN}-{slug}.md`.
- Expected Trace IDs: `BA-{COMPONENT}-{SEQUENCE}`.

Resolve exactly one Objective and one applicable interview. Stop on ambiguity. Preserve the
Objective, interview, route, domain scope, exclusions, business authority, expected output,
and trace rules. Do not create SRS, SFR, SNFR, SDS, task, source, test, or evidence artifacts.

## Handoff

The confirmed Boundary is consumed by `/adc-generate sba`.
