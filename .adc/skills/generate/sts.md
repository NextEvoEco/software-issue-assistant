---
id: "generate-sts-spec"
title: "Generate Software Test Specification"
category: "generate"
version: "3.0"
ai_role: "test-analyst"
est_token_cost: 20000
depends_on:
  - ".adc/rules/base.md"
  - ".adc/rules/spec.md"
  - ".adc/roles/test-analyst.md"
  - ".adc/templates/specification/sts.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/srs.md"
  - "docs/specs/sfr.md"
  - "docs/specs/snfr.md"
  - "docs/specs/sba.md"
  - "docs/specs/sds.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/specs/css.md"
  - "docs/workflow/boundaries/sts-b{NN}-{slug}.md"
  - "docs/workflow/interviews/sts-i{NN}-{slug}.md"
  - "docs/workflow/evidence/sts-e{NN}-{slug}.md"
outputs:
  - path: "docs/specs/sts.md"
    description: "Software Test Specification"
---

# Generate STS

## Purpose

Generate or review the Software Test Specification (STS). STS defines test strategy,
acceptance conditions, test scope, preconditions, actions, and observable results before test
code is written.

STS belongs to the Specification phase. It is generated from specifications, not from source
code, and must be complete before Implementation task splitting and test-code generation.

## Canonical command

```text
/adc-generate sts [--source <path-or-text>] [--file <path>]
```

`sts` is the target. Resolve the Objective, exactly one requirements baseline route, all five
other upstream specifications, and the STS Boundary from the active artifact chain; ambiguous
artifacts must be reported for explicit selection.

## Dependency contract

| Input                 | Required relationship                                              |
| --------------------- | ------------------------------------------------------------------ |
| Requirements baseline | Either SRS, or the complete role-split set FR + NFR + BA.          |
| SDS                   | Abstract design and component interactions.                        |
| CAS                   | Architectural boundaries and interface constraints.                |
| CIS                   | Conceptual implementation and integration guidance.                |
| CSS                   | Structural units and signatures to cover.                          |
| Boundary              | Limits the STS generation scope and expected output.               |
| Objective             | Preserve in `refs.objective` and verify success criteria coverage. |
| Interview record      | Preserve in `refs.interview` when one exists.                      |
| Impact Report         | Preserve in `refs.impact_report` when one exists.                  |

The dependency graph is `requirements baseline + SDS + CAS + CIS + CSS -> STS`. STS must not
depend on source code, test code, an implementation task, or an execution boundary.

## Role and traceability contract

- Execute as `ai_role: test-analyst` and load `.adc/roles/test-analyst.md` first.
- The generated document owner is `owner_role: test-analyst`.
- Preserve `refs.objective`, `refs.boundary`, `refs.interview`, `refs.impact_report` when
  present, `refs.primary`, `refs.related`, the selected requirements-baseline references,
  and all other upstream specification references.
- Every test case must trace to the applicable upstream IDs and Objective success criteria.
- Keep STS implementation-agnostic: specify observable behavior, not test framework code.

## Generation steps

1. Resolve the STS Boundary through the internal Boundary resolver.
2. Read the Objective, STS Boundary, the selected SRS or complete role-split baseline, SDS,
   CAS, CIS, CSS, applicable interview record, Impact Report, template, rules, and existing STS.
3. Derive unit, integration, and end-to-end scenarios from the five specifications. E2E
   scenarios must use user outcomes and observable interfaces described by the specifications;
   do not inspect source code because it does not yet exist in this phase.
4. Assign stable `STS-TC-UNIT-*`, `STS-TC-INT-*`, and `STS-TC-E2E-*` identifiers.
5. Generate `docs/specs/sts.md` using `.adc/templates/specification/sts.md`.
6. Verify Objective success criteria coverage, the selected baseline and all upstream refs, trace IDs, and the
   Boundary's In Scope, Out of Scope, Constraints, and Expected Output.

## Output

```text
docs/specs/sts.md
```

The skill must not generate source code, test code, implementation tasks, or evidence.

## Handoff

STS completes the Specification phase. The next action is to split the confirmed Objective
and specification set into Execution Tasks.
