---
id: "generate-sds-spec"
title: "Generate Software Design Specification"
category: "generate"
version: "3.0"
ai_role: "system-designer"
est_token_cost: 15000
depends_on:
  - ".adc/rules/base.md"
  - ".adc/rules/spec.md"
  - ".adc/roles/system-designer.md"
  - ".adc/templates/specification/sds.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/srs.md"
  - "docs/specs/sfr.md"
  - "docs/specs/snfr.md"
  - "docs/specs/sba.md"
  - "docs/workflow/boundaries/sds-b{NN}-{slug}.md"
  - "docs/workflow/interviews/sds-i{NN}-{slug}.md"
  - "docs/workflow/evidence/sds-e{NN}-{slug}.md"
outputs:
  - path: "docs/specs/sds.md"
    description: "Software Design Specification"
---

# Generate SDS

## Purpose

Generate or review the Software Design Specification (SDS). SDS defines abstract system
design, component responsibilities, interactions, interfaces, and design constraints. It
must not contain programming-language implementation details.

## Canonical command

```text
/adc-generate sds [--source <path-or-text>] [--file <path>]
```

`sds` is the target. Resolve the Objective, exactly one requirements baseline route, and the
SDS Boundary from the active artifact chain; ambiguous candidates must be reported instead of
guessed.

## Dependency contract

| Input                 | Required relationship                                                                                         |
| --------------------- | ------------------------------------------------------------------------------------------------------------- |
| Requirements baseline | Either SRS, or the complete role-split set FR + NFR + BA; every design item must trace to the selected route. |
| Boundary              | Limits the SDS generation scope and expected output.                                                          |
| Objective             | Preserve in `refs.objective`; it is a traceability source, not a replacement for SRS.                         |
| Interview record      | Preserve in `refs.interview` when one exists.                                                                 |
| Impact Report         | Preserve in `refs.impact_report` when one exists.                                                             |

SDS does not depend on CAS, CIS, CSS, STS, source code, or test code. It MUST NOT mix SRS
with role-split requirements in one generation run.

## Role and traceability contract

- Execute as `ai_role: system-designer` and load `.adc/roles/system-designer.md` first.
- The generated document owner is `owner_role: system-designer`.
- Preserve `refs.objective`, `refs.boundary`, `refs.interview`, `refs.impact_report` when
  present, `refs.primary`, `refs.related`, and the selected requirements-baseline references.
- Keep design IDs and explicit baseline trace links stable when revising an existing document.
- Do not move implementation decisions from CAS, CIS, or CSS into SDS.

## Generation steps

1. Resolve the SDS Boundary through the internal Boundary resolver.
2. Read the Objective, SDS Boundary, the selected SRS or complete role-split baseline,
   applicable interview record, Impact Report, template, rules, and existing SDS.
3. Map requirements to abstract components, responsibilities, interactions, interfaces,
   cross-cutting concerns, errors, and operations.
4. Record assumptions and unresolved design questions explicitly.
5. Generate `docs/specs/sds.md` using `.adc/templates/specification/sds.md`.
6. Verify all design items trace to the selected requirements baseline, all refs are preserved,
   the Boundary is obeyed, and the document remains implementation-neutral.

## Output

```text
docs/specs/sds.md
```

The skill must not generate CIS, CSS, STS, source code, tests, or evidence.

## Handoff

SDS and CAS hand off together to `generate-cis-spec`.
