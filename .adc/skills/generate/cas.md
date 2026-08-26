---
id: "generate-cas-spec"
title: "Generate Coding Architecture Specification"
category: "generate"
version: "3.0"
ai_role: "coding-architect"
est_token_cost: 15000
depends_on:
  - ".adc/rules/base.md"
  - ".adc/rules/spec.md"
  - ".adc/roles/coding-architect.md"
  - ".adc/templates/specification/cas.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/workflow/boundaries/cas-b{NN}-{slug}.md"
  - "docs/workflow/interviews/cas-i{NN}-{slug}.md"
  - "docs/workflow/evidence/cas-e{NN}-{slug}.md"
outputs:
  - path: "docs/specs/cas.md"
    description: "Coding Architecture Specification"
---

# Generate CAS

## Purpose

Generate or review the Coding Architecture Specification (CAS). CAS defines programming
architecture constraints, technology-level boundaries, module responsibilities, interfaces,
and enforceable architectural rules.

## Canonical command

```text
/adc-generate cas [--source <path-or-text>] [--file <path>]
```

`cas` is the target. Resolve the Objective and CAS Boundary from the active artifact chain.
Ambiguous artifacts must be reported for explicit selection.

## Dependency contract

| Input            | Required relationship                                         |
| ---------------- | ------------------------------------------------------------- |
| Objective        | Preserve in `refs.objective` and use as the outcome boundary. |
| Boundary         | Limits architectural scope and expected output.               |
| Interview record | Preserve in `refs.interview` when one exists.                 |
| Impact Report    | Preserve in `refs.impact_report` when one exists.             |

CAS is parallel with SRS. It does not depend on SRS, SDS, CIS, CSS, STS, source code, or
test code. It may reference existing engineering documents as related context, but must not
make them hidden generation dependencies.

## Role and traceability contract

- Execute as `ai_role: coding-architect` and load `.adc/roles/coding-architect.md` first.
- The generated document owner is `owner_role: coding-architect`.
- Preserve `refs.objective`, `refs.boundary`, `refs.interview`, `refs.impact_report` when
  present, `refs.primary`, `refs.related`, and any explicit technical context references.
- Preserve the selected `requirements_baseline` route as context when CAS relates to the
  requirements baseline; CAS remains parallel and must not silently combine routes.
- Assign stable CAS IDs and record the source of each architectural constraint.
- Do not use CAS to rewrite abstract SDS decisions or define file-level CSS structure.

## Generation steps

1. Resolve the CAS Boundary through the internal Boundary resolver.
2. Read the Objective, CAS Boundary, applicable upstream context, interview record, Impact
   Report, rules, existing CAS, and relevant engineering context.
3. Define architectural layers, module boundaries, technology constraints, interface
   contracts, and assurance criteria.
4. Separate confirmed decisions from options and unresolved questions.
5. Generate `docs/specs/cas.md` using `.adc/templates/specification/cas.md`.
6. Verify Objective traceability, all refs, Boundary compliance, and separation from SDS/CIS/CSS.

## Output

```text
docs/specs/cas.md
```

The skill must not generate SRS, SDS, CIS, CSS, STS, source code, tests, or evidence.

## Handoff

CAS and SDS hand off together to `generate-cis-spec`.
