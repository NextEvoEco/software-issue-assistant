---
id: "plan-css-boundary"
title: "Plan CSS Boundary"
category: "plan"
version: "1.0"
ai_role: "structure-designer"
est_token_cost: 8000
depends_on:
  - ".adc/roles/structure-designer.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/specs/css.md"
  - "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
  - "docs/workflow/boundaries/cis-b{NN}-{slug}.md"
outputs:
  - path: "docs/workflow/boundaries/css-b{NN}-{slug}.md"
    description: "CSS specification boundary"
---

# Plan CSS Boundary

## Purpose

Define the scope, constraints, traceability expectations, and expected output for one CSS
Boundary. This skill plans the Boundary only; it does not generate `docs/specs/css.md`.

## Canonical command

```text
/adc-plan css [--cas <cas-path>] [--cis <cis-path>] [--objective <objective-path>] [--source <path-or-text>] [--file <boundary-path>]
```

## Input contract

- Resolve exactly one Objective, one CAS, one CIS, one `docs/specs/css.md` source, and the CAS
  and CIS Boundaries from explicit paths or the active chain.
- Read CAS for architectural constraints and CIS for conceptual implementation guidance. Use
  changed Trace IDs in those Boundaries to determine the affected CSS content.
- Do not require STS, source code, or test code; CSS depends on CAS and CIS only.

## Boundary contract

- `meta.target`: `css`
- `meta.phase`: `specification`
- `meta.status`: `draft` until human confirmation
- `meta.creation_method`: `plan`
- `meta.owner_role`: `structure-designer`
- `meta.id` and the file path: `css-b{NN}-{slug}` and
  `docs/workflow/boundaries/css-b{NN}-{slug}.md`
- `refs.objective`: the resolved Objective path
- `refs.artifact`: `docs/specs/css.md`
- `refs.upstream`: the resolved CAS, CIS, `docs/specs/css.md`, CAS Boundary, and CIS Boundary
  paths
- `relations.depends_on`: the Objective, CAS, CIS, `docs/specs/css.md`, and the CAS and CIS
  Boundary paths

Preserve existing interview, impact-report, primary, related, and change-control references
when revising a draft Boundary.

## Upstream Trace Propagation

The CAS and CIS Boundaries are the change-impact sources for CSS planning.

1. Compare each resolved upstream Boundary with its previous revision or recorded change
   evidence.
2. Collect only the CAS and CIS Trace IDs whose scope, constraints, expected output, or
   traceability mapping changed.
3. Resolve every related item in `docs/specs/css.md` for those changed Trace IDs.
4. Include all resolved related CSS items in the CSS Boundary's In Scope, Inputs, Expected
   Output, and Traceability Rules sections.
5. Preserve both upstream Boundary paths and all propagated Trace IDs in the CSS Boundary
   references.

Do not omit a related item from `docs/specs/css.md`, include unrelated CAS or CIS content, or
invent Trace IDs that are not present in the resolved inputs.

## Planning workflow

1. Validate the target and resolve one Objective, CAS, CIS, `docs/specs/css.md`, and both
   upstream Boundaries; stop on missing or ambiguous candidates.
2. Load this skill, the structure-designer role, and the Boundary template.
3. Choose the next available `NN` and a stable slug, unless `--file` identifies the exact
   Boundary path.
4. Record Purpose, In Scope, Out of Scope, Constraints, Inputs, Expected Output,
   Traceability Rules, Open Questions, and Confirmation using the Boundary template.
5. Create or revise only the CSS Boundary. Do not modify upstream specifications or generate
   CSS, STS, source code, or test code.
6. Verify that every CSS item related to a changed CAS or CIS Trace ID is included, each
   structural element traces to CAS and/or CIS, and the plan does not define behavior or
   algorithms.

If a confirmed Boundary already exists, do not overwrite it. Stop and report the existing
path for explicit review or revision.

## Handoff

The resulting Boundary is consumed by `/adc-generate css`.
