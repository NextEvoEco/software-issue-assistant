---
id: "plan-sds-boundary"
title: "Plan SDS Boundary"
category: "plan"
version: "1.0"
ai_role: "system-designer"
est_token_cost: 8000
depends_on:
  - ".adc/roles/system-designer.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/srs.md"
  - "docs/specs/sfr.md"
  - "docs/specs/snfr.md"
  - "docs/specs/sba.md"
  - "docs/specs/sds.md"
  - "docs/workflow/boundaries/srs-b{NN}-{slug}.md"
outputs:
  - path: "docs/workflow/boundaries/sds-b{NN}-{slug}.md"
    description: "SDS specification boundary"
---

# Plan SDS Boundary

## Purpose

Define the scope, constraints, traceability expectations, and expected output for one SDS
Boundary. This skill plans the Boundary only; it does not generate `docs/specs/sds.md`.

## Canonical command

```text
/adc-plan sds [--srs <srs-path>] [--objective <objective-path>] [--source <path-or-text>] [--file <boundary-path>]
```

## Input contract

- Resolve exactly one Objective, one `docs/specs/sds.md` source, and one requirements baseline:
  either SRS plus its Boundary, or the complete FR/NFR/BA set plus their Boundaries.
- Read the Objective for outcome authority and use changed Trace IDs from the selected
  baseline Boundaries to determine the affected requirements content.
- Do not require CAS, CIS, CSS, STS, source code, or test code; SDS is parallel with CAS.

## Boundary contract

- `meta.target`: `sds`
- `meta.phase`: `specification`
- `meta.status`: `draft` until human confirmation
- `meta.creation_method`: `plan`
- `meta.owner_role`: `system-designer`
- `meta.id` and the file path: `sds-b{NN}-{slug}` and
  `docs/workflow/boundaries/sds-b{NN}-{slug}.md`
- `refs.objective`: the resolved Objective path
- `refs.artifact`: `docs/specs/sds.md`
- `refs.upstream`: the resolved requirements-baseline paths, `docs/specs/sds.md`, and the
  applicable baseline Boundary paths
- `relations.depends_on`: the Objective, requirements-baseline paths, `docs/specs/sds.md`, and
  applicable baseline Boundary paths

Preserve existing interview, impact-report, primary, related, and change-control references
when revising a draft Boundary.

## Requirements-Baseline Trace Propagation

The selected requirements-baseline Boundary set is the change-impact source for SDS planning.

1. Compare the resolved SRS Boundary with its previous revision or recorded change evidence.
2. Collect only the baseline Trace IDs whose scope, constraints, expected output, or
   traceability mapping changed.
3. Resolve every related item in `docs/specs/sds.md` for those changed Trace IDs.
4. Include all resolved related SDS items in the SDS Boundary's In Scope, Inputs, Expected
   Output, and Traceability Rules sections.
5. Preserve the selected baseline Boundary paths and all propagated Trace IDs in the SDS
   Boundary references.

Do not omit a related item from `docs/specs/sds.md`, include unrelated baseline content, or
invent Trace IDs that are not present in the resolved inputs.

## Planning workflow

1. Validate the target and resolve one Objective, one `docs/specs/sds.md` source, and exactly
   one complete requirements baseline route; stop on missing or ambiguous candidates.
2. Load this skill, the system-designer role, and the Boundary template.
3. Choose the next available `NN` and a stable slug, unless `--file` identifies the exact
   Boundary path.
4. Record Purpose, In Scope, Out of Scope, Constraints, Inputs, Expected Output,
   Traceability Rules, Open Questions, and Confirmation using the Boundary template.
5. Create or revise only the SDS Boundary. Do not modify the Objective or generate SDS.
6. Verify that every planned design scope item can trace to SRS and that every SDS item
   related to a changed SRS Trace ID is included. Confirm that metadata and output paths are
   deterministic and complete.

If a confirmed Boundary already exists, do not overwrite it. Stop and report the existing
path for explicit review or revision.

## Handoff

The resulting Boundary is consumed by `/adc-generate sds`.
