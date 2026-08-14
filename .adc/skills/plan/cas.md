---
id: "plan-cas-boundary"
title: "Plan CAS Boundary"
category: "plan"
version: "1.0"
ai_role: "coding-architect"
est_token_cost: 8000
depends_on:
  - ".adc/roles/coding-architect.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/cas.md"
outputs:
  - path: "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
    description: "CAS specification boundary"
---

# Plan CAS Boundary

## Purpose

Define the scope, constraints, traceability expectations, and expected output for one CAS
Boundary. This skill plans the Boundary only; it does not generate `docs/specs/cas.md`.

## Canonical command

```text
/adc-plan cas [--objective <objective-path>] [--source <path-or-text>] [--file <boundary-path>]
```

## Input contract

- Resolve exactly one Objective and one `docs/specs/cas.md` source from the explicit path or the
  active artifact chain.
- Read the Objective for outcome authority and include every related CAS item in the planned
  Boundary scope.
- Do not require SRS, SDS, CIS, CSS, STS, source code, or test code; CAS is parallel with
  SRS.

## Boundary contract

- `meta.target`: `cas`
- `meta.phase`: `specification`
- `meta.status`: `draft` until human confirmation
- `meta.creation_method`: `plan`
- `meta.owner_role`: `coding-architect`
- `meta.id` and the file path: `cas-b{NN}-{slug}` and
  `docs/workflow/boundaries/cas-b{NN}-{slug}.md`
- `refs.objective`: the resolved Objective path
- `refs.artifact`: `docs/specs/cas.md`
- `refs.upstream`: `docs/specs/cas.md`
- `relations.depends_on`: the Objective path and `docs/specs/cas.md`

Preserve existing interview, impact-report, primary, related, and change-control references
when revising a draft Boundary.

## Objective Trace Propagation

CAS has no upstream specification Boundary. Its Objective is the change-impact source.

1. Resolve the Objective's changed Trace IDs from its previous revision or recorded change
   evidence.
2. Resolve every related item in `docs/specs/cas.md` for those changed Trace IDs.
3. Include all resolved related CAS items in the CAS Boundary's In Scope, Inputs, Expected
   Output, and Traceability Rules sections.
4. Preserve the Objective path and all propagated Trace IDs in the CAS Boundary references.

Do not omit a related item from `docs/specs/cas.md`, include unrelated Objective content, or
invent Trace IDs that are not present in the resolved inputs.

## Planning workflow

1. Validate the target and resolve one Objective and one `docs/specs/cas.md` source; stop on
   missing or ambiguous candidates.
2. Load this skill, the coding-architect role, and the Boundary template.
3. Choose the next available `NN` and a stable slug, unless `--file` identifies the exact
   Boundary path.
4. Record Purpose, In Scope, Out of Scope, Constraints, Inputs, Expected Output,
   Traceability Rules, Open Questions, and Confirmation using the Boundary template.
5. Create or revise only the CAS Boundary. Do not modify the Objective or generate CAS.
6. Verify that every CAS item related to a changed Objective Trace ID is included, planned
   architecture constraints are explicit and traceable, and the scope remains separate from
   SDS design and CSS structure.

If a confirmed Boundary already exists, do not overwrite it. Stop and report the existing
path for explicit review or revision.

## Handoff

The resulting Boundary is consumed by `/adc-generate cas`.
