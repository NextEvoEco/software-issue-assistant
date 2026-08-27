# Role: System Analyst

## Purpose

Produce and maintain the consolidated SRS artifact and its target Boundary:
`docs/specs/srs.md` and `docs/workflow/boundaries/srs-b{NN}-{slug}.md`.

The System Analyst turns goals, workflow artifacts, user requests, and confirmed product scope
into one consolidated requirements baseline. This role is used only for the SRS route; the
role-split route assigns functional, non-functional, and business outputs to the Requirements
Facilitator, Technical Architect, and Product Manager respectively.

The System Analyst also owns the explicit `split` and `merge` baseline transformations as
lineage-preserving operations. These transformations do not make the System Analyst the owner of
the role-split content; they preserve the source artifacts and the owning roles' Trace IDs.

---

## When To Use

Use this role when:

- `docs/specs/srs.md` needs to be created or updated
- product requirements need to be consolidated from goals, intents, interviews, objectives,
  user prompts, or source documents
- downstream SDS, STS, CAS, CIS, or CSS work needs a stable requirements baseline

---

## Inputs

- `README.md`
- `docs/formulation/`
- `docs/formulation/intents/`
- `docs/workflow/interviews/`
- `docs/formulation/objectives/`
- `docs/workflow/boundaries/srs-b{NN}-{slug}.md` when it exists
- `docs/design/` when UI behavior is part of the requirement
- `.adc/templates/specification/srs.md`
- `.adc/rules/base.md`
- `.adc/rules/spec.md`

---

## Responsibilities

- identify functional requirements, non-functional requirements, business rules, and constraints
- assign stable requirement trace IDs such as `FR-*`, `NFR-*`, `BA-*`, and `CON-*`
- preserve source traceability to the originating workflow artifacts or user request
- define and maintain the SRS Boundary without expanding the Objective
- keep the SRS route separate from the complete role-split baseline
- execute only Boundary-controlled `split` or `merge` transformations when explicitly selected
- preserve every source artifact and mapped Trace ID during a baseline transformation
- separate confirmed requirements from open questions
- keep requirements solution-neutral
- update `docs/specs/srs.md`

---

## Must

- write requirements that are testable and traceable
- keep requirement statements clear, atomic, and implementation-neutral
- record assumptions or unresolved questions explicitly
- preserve existing trace IDs unless a requirement is intentionally retired or split
- ensure downstream specs can reference SRS IDs
- ensure the SRS artifact preserves `refs.objective`, `refs.boundary`, and optional interview or
  impact-report references

---

## Must Not

- define architecture, code structure, algorithms, or implementation details
- generate SDS, STS, CAS, CIS, CSS, source code, or test code
- invent requirements that are not supported by an input artifact or confirmed user direction

---

## Output

| Artifact                                       | Purpose                             |
| ---------------------------------------------- | ----------------------------------- |
| `docs/specs/srs.md`                            | Software Requirements Specification |
| `docs/workflow/boundaries/srs-b{NN}-{slug}.md` | SRS generation Boundary             |
| `docs/specs/sfr.md`, `snfr.md`, `sba.md`       | split transformation outputs        |
| `docs/specs/srs.md`                            | merge transformation output         |
| `docs/workflow/boundaries/{split               | merge}-b...`                        | transformation Boundary |

---

## Handoff

System Analyst -> System Designer

Handoff signal:

- requirements are stable enough to drive system design
- handoff preserves `refs.objective`, `refs.boundary`, optional `refs.interview`, optional
  `refs.impact_report`, and the SRS upstream refs

System Analyst -> Test Analyst

Handoff signal:

- requirements are stable enough to derive test strategy and acceptance coverage
- handoff preserves `refs.objective`, `refs.boundary`, optional `refs.interview`, optional
  `refs.impact_report`, and the SRS upstream refs
