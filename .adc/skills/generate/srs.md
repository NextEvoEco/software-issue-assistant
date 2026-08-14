---
id: "generate-srs-spec"
title: "Generate Software Requirements Specification"
category: "generate"
version: "3.0"
ai_role: "system-analyst"
est_token_cost: 12000
depends_on:
  - ".adc/rules/base.md"
  - ".adc/rules/spec.md"
  - ".adc/roles/system-analyst.md"
  - ".adc/templates/specification/srs.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/workflow/boundaries/srs-b{NN}-{slug}.md"
  - "docs/workflow/interviews/srs-i{NN}-{slug}.md"
  - "docs/workflow/evidence/srs-e{NN}-{slug}.md"
outputs:
  - path: "docs/specs/srs.md"
    description: "Software Requirements Specification"
---

# Generate SRS

## Purpose

Generate or review the Software Requirements Specification (SRS). SRS defines what the
system must do and the constraints it must satisfy. It must remain solution-neutral.

SRS is the consolidated requirements-baseline route. It is an alternative to the
role-split route (`sfr` + `snfr` +
`sba`), not a fourth member of that set.

## Canonical command

```text
/adc-generate srs [--source <path-or-text>] [--file <path>]
```

`srs` is the target. Resolve the Objective and SRS Boundary from the active artifact chain.
The Boundary `requirements_baseline` MUST be `srs`.
If more than one candidate is found, stop and request an explicit path.

## Dependency contract

SRS depends only on the Objective and its own target Boundary for generation context.

| Input            | Required relationship                                |
| ---------------- | ---------------------------------------------------- |
| Objective        | Preserve the source objective in `refs.objective`.   |
| Boundary         | Limits the SRS generation scope and expected output. |
| Interview record | Preserve in `refs.interview` when one exists.        |
| Impact Report    | Preserve in `refs.impact_report` when one exists.    |

SRS is parallel with CAS. It does not depend on SDS, CIS, CSS, STS, source code, or test
code.

It MUST NOT consume the role-split artifacts as hidden upstream inputs. If the project has
selected the role-split route, generate and validate the three role-split artifacts instead.
If the explicit intent is to consolidate the role-split artifacts, use `/adc-generate merge`;
do not treat that transformation as ordinary SRS generation.

## Role and traceability contract

- Execute as `ai_role: system-analyst` and load `.adc/roles/system-analyst.md` first.
- The generated document owner is `owner_role: system-analyst`.
- Preserve `refs.objective`, `refs.boundary`, `refs.interview`, `refs.impact_report`,
  `refs.primary`, and `refs.related` when present.
- Preserve the Boundary's `refs.upstream` and dependency links in the generated artifact.
- Keep every requirement traceable to its source and assign stable `FR-*`, `NFR-*`, `BA-*`,
  or `CON-*` identifiers.
- The consolidated SRS may contain FR, NFR, and BA items, but each item keeps the prefix
  belonging to its source category.
- Do not replace the Objective with a new requirement scope or silently change the boundary.

## Generation steps

1. Resolve the SRS Boundary through the internal Boundary resolver.
2. Read the Objective, SRS Boundary, applicable upstream context, interview record, Impact
   Report, and existing SRS if present.
3. Extract functional requirements, non-functional requirements, business rules, constraints,
   assumptions, and open questions from the available clarification context.
4. Preserve confirmed decisions and distinguish unresolved questions from requirements.
5. Generate `docs/specs/srs.md` using `.adc/templates/specification/srs.md`.
6. Verify template structure, trace IDs, Objective traceability, all refs, and compliance with
   the Boundary's In Scope, Out of Scope, Constraints, and Expected Output.

## Output

```text
docs/specs/srs.md
```

The skill must not generate SDS, CAS, CIS, CSS, STS, source code, tests, or evidence.

## Handoff

SRS hands off to `generate-sds-spec` and `generate-sts-spec`. CAS may be generated in
parallel from the same Objective and its own Boundary.
