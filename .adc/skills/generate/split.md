---
id: "generate-split-specification"
title: "Split SRS Into Role-Split Requirements"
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
  - "docs/specs/srs.md"
  - "docs/workflow/boundaries/split-b{NN}-{slug}.md"
outputs:
  - path: "docs/specs/sfr.md"
  - path: "docs/specs/snfr.md"
  - path: "docs/specs/sba.md"
  - path: "docs/specs/srs.md"
    description: "Preserved source SRS"
---

# Split SRS

## Purpose

Split one complete Software Requirements Specification into the three role-split
requirements baselines while retaining the original SRS as an authoritative source artifact.
This is a lineage-preserving transformation, not normal independent specification generation.

## Canonical command

```text
/adc-generate split [--srs <srs-path>] [--boundary <boundary-path>]
```

Resolve exactly one confirmed SRS with `requirements_baseline: srs`, one Objective, and one
transformation Boundary with `meta.operation: split`. If paths are supplied, validate them
against the Boundary instead of selecting another candidate.

The default Boundary path is:

```text
docs/workflow/boundaries/split-b{NN}-{slug}.md
```

If it does not exist, create a draft from `.adc/templates/workflow/boundary.md` with:

```yaml
meta:
  target: "split"
  operation: "split"
  requirements_baseline: "not_applicable"
  input_requirements_baseline: "srs"
  output_requirements_baseline: "role-split"
refs:
  artifact: "transform output set"
  source_artifacts:
    - "docs/specs/srs.md"
relations:
  derived_from:
    - "docs/specs/srs.md"
```

## Transformation contract

1. Read the complete SRS, Objective, split Boundary, and any referenced interview or impact
   evidence.
2. Preserve `docs/specs/srs.md` exactly as the source artifact. Do not delete, truncate, or
   silently rewrite it.
3. Map stable requirement IDs by category: `FR-*` to SFR, `NFR-*` to SNFR, and `BA-*` to SBA.
   Copy a `CON-*` item only to the explicitly relevant output and retain its source lineage.
4. Generate all three outputs from their templates: `docs/specs/sfr.md`,
   `docs/specs/snfr.md`, and `docs/specs/sba.md`.
5. Each output MUST set `requirements_baseline: role-split`, `refs.source_srs` to the source
   path, and `refs.transform` to `split`.
6. Preserve Objective, Boundary, interview, impact, upstream, and role references. Preserve the
   exact source Trace IDs; splitting must not renumber or invent requirement IDs.
7. Record the source-to-output lineage in the Boundary and in each generated artifact.

## Safety checks

Stop without writing outputs when an item has a missing, duplicate, unmapped, or ambiguous
Trace ID, when a required category cannot be assigned, or when a confirmed output conflicts
with the source. Never silently overwrite a confirmed output.

The transformation is complete only when all three role-split artifacts exist and the source
SRS remains present and unchanged. Downstream work must still select either `srs` or the complete
`sfr` + `snfr` + `sba` route; the coexistence created by this action does not authorize mixing.

## Handoff

Review `sfr`, `snfr`, and `sba` independently. After review, downstream planning selects one
requirements-baseline route.
