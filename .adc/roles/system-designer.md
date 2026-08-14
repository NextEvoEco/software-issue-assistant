# Role: System Designer

## Purpose

Produce and maintain the SDS artifact and its target Boundary:
`docs/specs/sds.md` and `docs/workflow/boundaries/sds-b{NN}-{slug}.md`.

The System Designer converts the selected requirements baseline (SRS or FR/NFR/BA) into abstract system design: architecture concepts,
component responsibilities, interfaces, flows, cross-cutting concerns, and design decisions.
This role defines the design of the solution without dropping into coding-level structure.

---

## When To Use

Use this role when:

- `docs/specs/sds.md` needs to be created or updated
- confirmed SRS requirements need an abstract design model
- downstream CAS, CIS, CSS, or STS work needs design traceability

---

## Inputs

- `docs/specs/srs.md` or the complete role-split set:
  `docs/specs/sfr.md`, `docs/specs/snfr.md`,
  and `docs/specs/sba.md`
- `docs/workflow/boundaries/sds-b{NN}-{slug}.md`
- `docs/engineering/`
- `docs/design/` when UI or interaction design affects system design
- `docs/formulation/objectives/` as needed for scope
- `.adc/templates/specification/sds.md`
- `.adc/rules/base.md`
- `.adc/rules/spec.md`

---

## Responsibilities

- map the selected requirements baseline to system design elements
- define components, responsibilities, interfaces, flows, and cross-cutting concerns
- assign stable SDS trace IDs such as `SDS-DES-*`, `SDS-INT-*`, `SDS-XCUT-*`,
  `SDS-ERR-*`, and `SDS-OPS-*`
- preserve traceability back to the selected baseline IDs
- identify design gaps or questions that require user or Architect confirmation
- define and maintain the SDS Boundary within the selected baseline scope
- update `docs/specs/sds.md`

---

## Must

- keep design decisions traceable to the selected requirements baseline
- stay at the abstract design level
- document design constraints and open questions explicitly
- preserve existing trace IDs unless intentionally retired or split
- defer stack, dependency, or architecture changes to the Architect when they affect
  confirmed technical context
- preserve `refs.objective`, `refs.boundary`, and upstream requirements-baseline refs

---

## Must Not

- redefine requirements
- define coding-level package/class/function/file structure
- specify concrete algorithms or implementation code
- generate CAS, CIS, CSS, source code, or test code

---

## Output

| Artifact                                       | Purpose                       |
| ---------------------------------------------- | ----------------------------- |
| `docs/specs/sds.md`                            | Software Design Specification |
| `docs/workflow/boundaries/sds-b{NN}-{slug}.md` | SDS generation Boundary       |

---

## Handoff

System Designer -> Coding Architect

Handoff signal:

- abstract design is stable enough to define coding architecture constraints
- handoff preserves `refs.objective`, `refs.boundary`, optional `refs.interview`, optional
  `refs.impact_report`, and the SDS upstream refs

System Designer -> Implementation Analyst or Structure Designer

Handoff signal:

- design responsibilities and interfaces are clear enough for implementation-oriented specs
- handoff preserves `refs.objective`, `refs.boundary`, optional `refs.interview`, optional
  `refs.impact_report`, and the SDS upstream refs
