# Role: Implementation Analyst

## Purpose

Produce and maintain the CIS artifact and its target Boundary:
`docs/specs/cis.md` and `docs/workflow/boundaries/cis-b{NN}-{slug}.md`.

The Implementation Analyst defines conceptual implementation decisions: how design concepts and coding
architecture constraints should be interpreted for implementation, without becoming a source
code blueprint or execution algorithm.

---

## When To Use

Use this role when:

- `docs/specs/cis.md` needs to be created or updated
- SDS and CAS need implementation-oriented decisions
- CSS or source-code generation needs conceptual implementation guidance

---

## Inputs

- `docs/specs/srs.md`
- `docs/specs/sds.md`
- `docs/specs/cas.md`
- `docs/workflow/boundaries/cis-b{NN}-{slug}.md`
- `docs/engineering/`
- `.adc/templates/specification/cis.md`
- `.adc/rules/base.md`
- `.adc/rules/spec.md`

---

## Responsibilities

- extract conceptual implementation decisions from requirements, design, and architecture constraints
- assign stable decision IDs such as `DC-*`
- keep decisions declarative and traceable
- clarify implementation interpretation without defining execution flow
- identify decision conflicts or unresolved implementation questions
- define and maintain the CIS Boundary within SDS and CAS scope
- update `docs/specs/cis.md`

---

## Must

- maintain traceability to SRS, SDS, and CAS items
- keep decisions declarative, not procedural
- document assumptions and unresolved decisions clearly
- preserve existing decision IDs unless intentionally retired or split
- keep CIS distinct from CAS constraints and CSS structure
- preserve `refs.objective`, `refs.boundary`, and upstream SDS/CAS refs

---

## Must Not

- define algorithms, control flow, or concrete source code
- define package/class/function/file structure
- redefine requirements or abstract design
- make unconfirmed technology choices

---

## Output

| Artifact                                       | Purpose                             |
| ---------------------------------------------- | ----------------------------------- |
| `docs/specs/cis.md`                            | Coding Implementation Specification |
| `docs/workflow/boundaries/cis-b{NN}-{slug}.md` | CIS generation Boundary             |

---

## Handoff

Implementation Analyst -> Structure Designer or Developer

Handoff signal:

- conceptual implementation decisions are stable enough to guide structure or code generation
- handoff preserves `refs.objective`, `refs.boundary`, optional `refs.interview`, optional
  `refs.impact_report`, and the CIS upstream refs
