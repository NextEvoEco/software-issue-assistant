---
id: "generate-css-spec"
title: "Generate Coding Structure Specification"
category: "generate"
version: "3.0"
ai_role: "structure-designer"
est_token_cost: 15000
depends_on:
  - ".adc/rules/base.md"
  - ".adc/rules/spec.md"
  - ".adc/roles/structure-designer.md"
  - ".adc/templates/specification/css.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/workflow/boundaries/css-b{NN}-{slug}.md"
  - "docs/workflow/interviews/css-i{NN}-{slug}.md"
  - "docs/workflow/evidence/css-e{NN}-{slug}.md"
outputs:
  - path: "docs/specs/css.md"
    description: "Coding Structure Specification"
---

# Generate CSS

## Purpose

Generate or review the Coding Structure Specification (CSS). CSS defines the concrete code
structure required by CAS and CIS: files, packages, classes, functions, signatures, and
structural responsibilities. It defines structure, not behavior or algorithms.

## Canonical command

```text
/adc-generate css [--source <path-or-text>] [--file <path>]
```

`css` is the target. Resolve the Objective, CAS, CIS, and CSS Boundary from the active artifact
chain; ambiguous artifacts must be reported for explicit selection.

## Dependency contract

| Input            | Required relationship                                     |
| ---------------- | --------------------------------------------------------- |
| CAS              | Defines architectural boundaries and constraints.         |
| CIS              | Defines conceptual implementation guidance and mapping.   |
| Boundary         | Limits the CSS generation scope and expected output.      |
| Objective        | Preserve in `refs.objective` for end-to-end traceability. |
| Interview record | Preserve in `refs.interview` when one exists.             |
| Impact Report    | Preserve in `refs.impact_report` when one exists.         |

The dependency graph is `CAS + CIS -> CSS`. CSS does not depend on STS, source code, or test
code.

## Role and traceability contract

- Execute as `ai_role: structure-designer` and load `.adc/roles/structure-designer.md` first.
- The generated document owner is `owner_role: structure-designer`.
- Preserve `refs.objective`, `refs.boundary`, `refs.interview`, `refs.impact_report` when
  present, `refs.primary`, `refs.related`, and upstream CAS/CIS references.
- Preserve the selected `requirements_baseline` route in the generated artifact and do not
  mix SRS with role-split requirements.
- Every structural item must trace to CAS and/or CIS IDs.
- Do not introduce behavior, algorithms, or implementation changes through CSS.

## Generation steps

1. Resolve the CSS Boundary through the internal Boundary resolver.
2. Read the Objective, CSS Boundary, CAS, CIS, applicable interview record, Impact Report,
   template, rules, and existing CSS.
3. Define the required package, module, class, function, and file structure.
4. Keep each structural element tied to one responsibility and an upstream trace.
5. Generate `docs/specs/css.md` using `.adc/templates/specification/css.md`.
6. Verify upstream traceability, all refs, Boundary compliance, and structure-only scope.

## Output

```text
docs/specs/css.md
```

The skill must not generate STS, source code, tests, or evidence.

## Handoff

CSS hands off to `generate-sts-spec` and then to Implementation task splitting.
