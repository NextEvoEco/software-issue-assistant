---
meta:
  type: example
  id: "role-split-end-to-end"
  title: "Role-Split Requirements Baseline End-To-End Example"
  status: "reference"
  requirements_baseline: "role-split"
  owner_role: "requirements-facilitator"
refs:
  objective: "docs/formulation/objectives/o01-authentication-baseline.md"
  sfr_interview: "docs/workflow/interviews/sfr-i01-authentication-baseline.md"
  snfr_interview: "docs/workflow/interviews/snfr-i01-authentication-baseline.md"
  sba_interview: "docs/workflow/interviews/sba-i01-authentication-baseline.md"
  sfr_boundary: "docs/workflow/boundaries/sfr-b01-authentication-baseline.md"
  snfr_boundary: "docs/workflow/boundaries/snfr-b01-authentication-baseline.md"
  sba_boundary: "docs/workflow/boundaries/sba-b01-authentication-baseline.md"
  specifications:
    - "docs/specs/sfr.md"
    - "docs/specs/snfr.md"
    - "docs/specs/sba.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
  examples:
    - ".adc/examples/specification/sfr.md"
    - ".adc/examples/specification/snfr.md"
    - ".adc/examples/specification/sba.md"
    - ".adc/examples/specification/sds.md"
    - ".adc/examples/specification/sts.md"
---

# Role-Split Requirements Baseline End-To-End Example

This example shows the complete role-split requirements route. It uses SFR, SNFR, and SBA
as the selected requirements baseline. It does not use SRS.

```text
Objective
  -> sfr interview + sfr boundary + docs/specs/sfr.md
  -> snfr interview + snfr boundary + docs/specs/snfr.md
  -> sba interview + sba boundary + docs/specs/sba.md
  -> SDS / STS consuming the complete role-split baseline
```

## 1. Objective

Start from one confirmed Objective:

```text
docs/formulation/objectives/o01-authentication-baseline.md
```

The Objective defines the product outcome and success boundary. It does not decide whether
the downstream requirements baseline will be SRS or role-split.

## 2. Role-Split Interviews

Run three separate interviews for the same Objective:

| Target | Interview path                                                   | Owner role                 | Purpose                                  |
| ------ | ---------------------------------------------------------------- | -------------------------- | ---------------------------------------- |
| `sfr`  | `docs/workflow/interviews/sfr-i01-authentication-baseline.md`    | Requirements Facilitator   | functional behavior and user outcomes    |
| `snfr` | `docs/workflow/interviews/snfr-i01-authentication-baseline.md`   | Technical Architect        | measurable quality requirements          |
| `sba`  | `docs/workflow/interviews/sba-i01-authentication-baseline.md`    | Product Manager            | business rules, authority, and policy    |

Each interview clarifies only its own responsibility area. Technical architecture decisions
belong in the engineering interview and may be referenced by SNFR, but they are not a
replacement for SNFR.

## 3. Role-Split Boundaries

Create or resolve one Boundary per role-split artifact:

| Target | Boundary path                                                     | Expected artifact  | Trace ID family |
| ------ | ----------------------------------------------------------------- | ------------------ | --------------- |
| `sfr`  | `docs/workflow/boundaries/sfr-b01-authentication-baseline.md`     | `docs/specs/sfr.md`  | `FR-*`          |
| `snfr` | `docs/workflow/boundaries/snfr-b01-authentication-baseline.md`    | `docs/specs/snfr.md` | `NFR-*`         |
| `sba`  | `docs/workflow/boundaries/sba-b01-authentication-baseline.md`     | `docs/specs/sba.md`  | `BA-*`          |

The three Boundaries must point to the same Objective and must preserve their interview
references. A Boundary for one role-split artifact must not silently absorb another role's
scope.

## 4. Role-Split Artifacts

Generate the three artifacts from their interviews and Boundaries:

| Artifact          | Example file                              | Required baseline value |
| ----------------- | ----------------------------------------- | ----------------------- |
| Functional        | `.adc/examples/specification/sfr.md`      | `role-split`            |
| Non-Functional    | `.adc/examples/specification/snfr.md`     | `role-split`            |
| Business Analysis | `.adc/examples/specification/sba.md`      | `role-split`            |

The role-split baseline is complete only when all three artifacts exist for the same
Objective.

## 5. Downstream Consumption

SDS and STS consume the complete role-split baseline:

```text
docs/specs/sfr.md
docs/specs/snfr.md
docs/specs/sba.md
  -> docs/specs/sds.md
  -> docs/specs/sts.md
```

Downstream artifacts must record `requirements_baseline: role-split` and reference all
three role-split artifacts. They must not mix in `docs/specs/srs.md` as an additional
requirements source.

## 6. Do Not Mix Routes

When the selected baseline is role-split:

- Use `docs/specs/sfr.md`, `docs/specs/snfr.md`, and `docs/specs/sba.md` together.
- Do not also use `docs/specs/srs.md` as a requirements baseline.
- Do not generate SDS, STS, tasks, source, tests, or evidence from an incomplete
  role-split set.
- If an SRS representation is needed, use `/adc-generate merge` and preserve lineage instead
  of mixing routes ad hoc.

## 7. Verification Checklist

- [ ] SFR, SNFR, and SBA all reference the same Objective.
- [ ] SFR, SNFR, and SBA each have their own interview and Boundary.
- [ ] `requirements_baseline` is `role-split` in all three artifacts.
- [ ] SDS and STS reference all three role-split artifacts.
- [ ] SRS is not used as a parallel requirements source.
- [ ] Trace IDs remain in their owner families: `FR-*`, `NFR-*`, and `BA-*`.
