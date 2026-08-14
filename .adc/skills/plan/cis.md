---
id: "plan-cis-boundary"
title: "Plan CIS Boundary"
category: "plan"
version: "1.0"
ai_role: "implementation-analyst"
est_token_cost: 8000
depends_on:
  - ".adc/roles/implementation-analyst.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/sds.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/workflow/boundaries/sds-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
outputs:
  - path: "docs/workflow/boundaries/cis-b{NN}-{slug}.md"
    description: "CIS specification boundary"
---

# Plan CIS Boundary

## Purpose

Define the scope, constraints, traceability expectations, and expected output for one CIS
Boundary. This skill plans the Boundary only; it does not generate `docs/specs/cis.md`.

## Canonical command

```text
/adc-plan cis [--sds <sds-path>] [--cas <cas-path>] [--objective <objective-path>] [--source <path-or-text>] [--file <boundary-path>]
```

## Input contract

- Resolve exactly one Objective, one SDS, one CAS, one `docs/specs/cis.md` source, and the SDS
  and CAS Boundaries from explicit paths or the active chain.
- Read SDS for abstract design and CAS for architecture constraints. Use changed Trace IDs in
  those Boundaries to determine the affected CIS content.
- Do not require CSS, STS, source code, or test code; CIS depends on SDS and CAS only.

## Boundary contract

- `meta.target`: `cis`
- `meta.phase`: `specification`
- `meta.status`: `draft` until human confirmation
- `meta.creation_method`: `plan`
- `meta.owner_role`: `implementation-analyst`
- `meta.id` and the file path: `cis-b{NN}-{slug}` and
  `docs/workflow/boundaries/cis-b{NN}-{slug}.md`
- `refs.objective`: the resolved Objective path
- `refs.artifact`: `docs/specs/cis.md`
- `refs.upstream`: the resolved SDS, CAS, `docs/specs/cis.md`, SDS Boundary, and CAS Boundary
  paths
- `relations.depends_on`: the Objective, SDS, CAS, `docs/specs/cis.md`, and the SDS and CAS
  Boundary paths

Preserve existing interview, impact-report, primary, related, and change-control references
when revising a draft Boundary.

## Upstream Trace Propagation

The SDS and CAS Boundaries are the change-impact sources for CIS planning.

1. Compare each resolved upstream Boundary with its previous revision or recorded change
   evidence.
2. Collect only the SDS and CAS Trace IDs whose scope, constraints, expected output, or
   traceability mapping changed.
3. Resolve every related item in `docs/specs/cis.md` for those changed Trace IDs.
4. Include all resolved related CIS items in the CIS Boundary's In Scope, Inputs, Expected
   Output, and Traceability Rules sections.
5. Preserve both upstream Boundary paths and all propagated Trace IDs in the CIS Boundary
   references.

Do not omit a related item from `docs/specs/cis.md`, include unrelated SDS or CAS content, or
invent Trace IDs that are not present in the resolved inputs.

## Planning workflow

1. Validate the target and resolve one Objective, SDS, CAS, `docs/specs/cis.md`, and both
   upstream Boundaries; stop on missing or ambiguous candidates.
2. Load this skill, the implementation-analyst role, and the Boundary template.
3. Choose the next available `NN` and a stable slug, unless `--file` identifies the exact
   Boundary path.
4. Record Purpose, In Scope, Out of Scope, Constraints, Inputs, Expected Output,
   Traceability Rules, Open Questions, and Confirmation using the Boundary template.
5. Create or revise only the CIS Boundary. Do not modify upstream specifications or generate
   CIS, CSS, STS, source code, or test code.
6. Verify that every CIS item related to a changed SDS or CAS Trace ID is included, each
   guidance area traces to SDS and/or CAS, and the plan remains conceptual.

If a confirmed Boundary already exists, do not overwrite it. Stop and report the existing
path for explicit review or revision.

## Handoff

The resulting Boundary is consumed by `/adc-generate cis`.
