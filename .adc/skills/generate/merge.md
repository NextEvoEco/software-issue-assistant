---
id: "generate-merge-specification"
title: "Merge Role-Split Requirements Into SRS"
category: "generate"
version: "1.0"
ai_role: "system-analyst"
est_token_cost: 12000
depends_on:
  - ".adc/rules/base.md"
  - ".adc/rules/spec.md"
  - ".adc/roles/system-analyst.md"
  - ".adc/roles/requirements-facilitator.md"
  - ".adc/roles/technical-architect.md"
  - ".adc/roles/product-manager.md"
  - ".adc/templates/specification/srs.md"
  - ".adc/templates/specification/sfr.md"
  - ".adc/templates/specification/snfr.md"
  - ".adc/templates/specification/sba.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/specs/sfr.md"
  - "docs/specs/snfr.md"
  - "docs/specs/sba.md"
  - "docs/workflow/boundaries/merge-b{NN}-{slug}.md"
outputs:
  - path: "docs/specs/srs.md"
    description: "Merged SRS"
  - path: "docs/specs/sfr.md"
    description: "Preserved source SFR"
  - path: "docs/specs/snfr.md"
    description: "Preserved source SNFR"
  - path: "docs/specs/sba.md"
    description: "Preserved source SBA"
---

# Merge Role-Split Requirements

## Purpose

Merge the complete role-split requirements baseline into one SRS while retaining SBA, SFR,
and SNFR as authoritative source artifacts. This is a lineage-preserving transformation, not
normal SRS generation from hidden inputs.

## Canonical command

```text
/adc-generate merge [--sfr <sfr-path>] [--snfr <snfr-path>] [--sba <sba-path>] [--boundary <boundary-path>]
```

Resolve exactly one complete set of confirmed role-split artifacts with
`requirements_baseline: role-split`, one Objective, and one transformation Boundary with
`meta.operation: merge`. The default Boundary path is:

```text
docs/workflow/boundaries/merge-b{NN}-{slug}.md
```

If it does not exist, create a draft from `.adc/templates/workflow/boundary.md` with:

```yaml
meta:
  target: "merge"
  operation: "merge"
  requirements_baseline: "not_applicable"
  input_requirements_baseline: "role-split"
  output_requirements_baseline: "srs"
refs:
  artifact: "docs/specs/srs.md"
  source_artifacts:
    - "docs/specs/sba.md"
    - "docs/specs/sfr.md"
    - "docs/specs/snfr.md"
relations:
  merged_from:
    - "docs/specs/sba.md"
    - "docs/specs/sfr.md"
    - "docs/specs/snfr.md"
```

## Transformation contract

1. Read SBA, SFR, SNFR, Objective, merge Boundary, and any referenced interview or impact
   evidence. Validate that all three files belong to the same Objective and baseline.
2. Preserve `docs/specs/sba.md`, `docs/specs/sfr.md`, and `docs/specs/snfr.md`. Do not delete,
   truncate, or silently rewrite the source artifacts.
3. Map `BA-*`, `FR-*`, and `NFR-*` items into the SRS without changing their stable Trace IDs.
   Reconcile only explicitly shared metadata or sections supported by all source artifacts.
4. Generate `docs/specs/srs.md` from `.adc/templates/specification/srs.md` with
   `requirements_baseline: srs`, `refs.source_sba`, `refs.source_sfr`, `refs.source_snfr`, and
   `refs.transform: merge`.
5. Preserve Objective, Boundary, interview, impact, upstream, role, and source lineage
   references. Record `merged_from` in the Boundary and the merged artifact.

## Safety checks

Stop without writing the SRS when any source item has a missing, duplicate, conflicting, or
ambiguous Trace ID, when the three inputs do not share one Objective, or when an existing
confirmed SRS conflicts with the merged result. Never silently overwrite a confirmed output.

The transformation is complete only when the merged SRS exists and all three role-split source
artifacts remain present and unchanged. Downstream work must select either `srs` or the complete
`sfr` + `snfr` + `sba` route; the coexistence created by this action does not authorize mixing.

## Handoff

Review the merged `srs`. Downstream planning selects one requirements-baseline route and keeps
the source role-split artifacts as lineage references.
