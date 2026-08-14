---
id: "generate-cis-spec"
title: "Generate Conceptual Implementation Specification"
category: "generate"
version: "3.0"
ai_role: "implementation-analyst"
est_token_cost: 15000
depends_on:
  - ".adc/rules/base.md"
  - ".adc/rules/spec.md"
  - ".adc/roles/implementation-analyst.md"
  - ".adc/templates/specification/cis.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/sds.md"
  - "docs/specs/cas.md"
  - "docs/workflow/boundaries/cis-b{NN}-{slug}.md"
  - "docs/workflow/interviews/cis-i{NN}-{slug}.md"
  - "docs/workflow/evidence/cis-e{NN}-{slug}.md"
outputs:
  - path: "docs/specs/cis.md"
    description: "Conceptual Implementation Specification"
---

# Generate CIS

## Purpose

Generate or review the Conceptual Implementation Specification (CIS). CIS explains how SDS
decisions are applied within CAS constraints, including conceptual implementation guidance,
mapping, sequencing, integration patterns, and technical considerations.

## Canonical command

```text
/adc-generate cis [--source <path-or-text>] [--file <path>]
```

`cis` is the target. Resolve the Objective, SDS, CAS, and CIS Boundary from the active artifact
chain; do not guess when more than one candidate exists.

## Dependency contract

| Input            | Required relationship                                     |
| ---------------- | --------------------------------------------------------- |
| SDS              | Defines the abstract design CIS must explain.             |
| CAS              | Defines the architectural constraints CIS must apply.     |
| Boundary         | Limits the CIS generation scope and expected output.      |
| Objective        | Preserve in `refs.objective` for end-to-end traceability. |
| Interview record | Preserve in `refs.interview` when one exists.             |
| Impact Report    | Preserve in `refs.impact_report` when one exists.         |

The dependency graph is `SDS + CAS -> CIS`. CIS does not depend on CSS, STS, source code,
or test code.

## Role and traceability contract

- Execute as `ai_role: implementation-analyst` and load `.adc/roles/implementation-analyst.md` first.
- The generated document owner is `owner_role: implementation-analyst`.
- Preserve `refs.objective`, `refs.boundary`, `refs.interview`, `refs.impact_report` when
  present, `refs.primary`, `refs.related`, and upstream SDS/CAS references.
- Preserve the selected `requirements_baseline` route in the generated artifact and do not
  mix SRS with role-split requirements.
- Every guidance item must trace to SDS and/or CAS IDs.
- Keep CIS conceptual; do not write executable algorithms or file-level structure.

## Generation steps

1. Resolve the CIS Boundary through the internal Boundary resolver.
2. Read the Objective, CIS Boundary, SDS, CAS, applicable interview record, Impact Report,
   template, rules, and existing CIS.
3. Map abstract design decisions to architectural elements and define conceptual implementation
   guidance, sequencing, integration patterns, and technical considerations.
4. Record unresolved decisions rather than silently choosing outside the role boundary.
5. Generate `docs/specs/cis.md` using `.adc/templates/specification/cis.md`.
6. Verify upstream traceability, all refs, Boundary compliance, and conceptual scope.

## Output

```text
docs/specs/cis.md
```

The skill must not generate CSS, STS, source code, tests, or evidence.

## Handoff

CIS hands off with CAS to `generate-css-spec`.
