---
id: "plan-sts-boundary"
title: "Plan STS Boundary"
category: "plan"
version: "1.0"
ai_role: "test-analyst"
est_token_cost: 10000
depends_on:
  - ".adc/roles/test-analyst.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/srs.md"
  - "docs/specs/sfr.md"
  - "docs/specs/snfr.md"
  - "docs/specs/sba.md"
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
outputs:
  - path: "docs/workflow/boundaries/sts-b{NN}-{slug}.md"
    description: "STS specification boundary"
---

# Plan STS Boundary

## Purpose

Define the scope, constraints, traceability expectations, and expected output for one STS
Boundary. This skill plans the Boundary only; it does not generate `docs/specs/sts.md`.

## Canonical command

```text
/adc-plan sts [--srs <srs-path>] [--sds <sds-path>] [--cas <cas-path>] [--cis <cis-path>] [--css <css-path>] [--objective <objective-path>] [--source <path-or-text>] [--file <boundary-path>]
```

## Input contract

- Resolve exactly one Objective, one complete requirements baseline route (SRS or FR/NFR/BA),
  the four other upstream specifications, `docs/specs/sts.md`, and all applicable Boundaries.
- Read the specifications as the complete test-planning context and preserve their paths in
  `refs.upstream`. Use changed Trace IDs in the selected upstream Boundaries to determine the affected
  test content.
- STS is specification-phase work; do not use source code, test code, implementation tasks,
  or execution boundaries as inputs.

## Boundary contract

- `meta.target`: `sts`
- `meta.phase`: `specification`
- `meta.status`: `draft` until human confirmation
- `meta.creation_method`: `plan`
- `meta.owner_role`: `test-analyst`
- `meta.id` and the file path: `sts-b{NN}-{slug}` and
  `docs/workflow/boundaries/sts-b{NN}-{slug}.md`
- `refs.objective`: the resolved Objective path
- `refs.artifact`: `docs/specs/sts.md`
- `refs.upstream`: the resolved requirements baseline, SDS, CAS, CIS, CSS, `docs/specs/sts.md`,
  and all applicable upstream Boundary paths
- `relations.depends_on`: the Objective, requirements-baseline paths, the five other
  specification paths, `docs/specs/sts.md`, and applicable upstream Boundary paths

Preserve existing interview, impact-report, primary, related, and change-control references
when revising a draft Boundary.

## Upstream Trace Propagation

The requirements-baseline and four other upstream Boundaries are the change-impact sources for
STS planning.

1. Compare each resolved upstream Boundary with its previous revision or recorded change
   evidence.
2. Collect only the Trace IDs whose scope, constraints, expected output, or traceability
   mapping changed in the selected baseline, SDS, CAS, CIS, or CSS.
3. Resolve every related test item in `docs/specs/sts.md` for those changed Trace IDs.
4. Include all resolved related STS items in the STS Boundary's In Scope, Inputs, Expected
   Output, and Traceability Rules sections.
5. Preserve every selected upstream Boundary path and all propagated Trace IDs in the STS Boundary
   references.

Do not omit a related item from `docs/specs/sts.md`, include unrelated upstream content, or
invent Trace IDs that are not present in the resolved inputs.

## Planning workflow

1. Validate the target and resolve one Objective, a complete requirements baseline, all other
   upstream specifications, `docs/specs/sts.md`, and applicable Boundaries; stop on missing or
   ambiguous candidates.
2. Load this skill, the test-analyst role, and the Boundary template.
3. Choose the next available `NN` and a stable slug, unless `--file` identifies the exact
   Boundary path.
4. Record Purpose, In Scope, Out of Scope, Constraints, Inputs, Expected Output,
   Traceability Rules, Open Questions, and Confirmation using the Boundary template.
5. Create or revise only the STS Boundary. Do not modify upstream specifications or generate
   STS, source code, or test code.
6. Verify that planned test scope is observable, every STS item related to a changed upstream
   Trace ID is included, all items trace to upstream IDs and Objective success criteria, and
   the plan stays implementation-agnostic.

If a confirmed Boundary already exists, do not overwrite it. Stop and report the existing
path for explicit review or revision.

## Handoff

The resulting Boundary is consumed by `/adc-generate sts`.
