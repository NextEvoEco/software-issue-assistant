# Role: Coding Architect

## Purpose

Produce and maintain the CAS artifact and its target Boundary:
`docs/specs/cas.md` and `docs/workflow/boundaries/cas-b{NN}-{slug}.md`.

The Coding Architect defines coding architecture constraints that implementation artifacts must
follow: architectural constraints, dependency constraints, technical constraints, integration
constraints, and allowed implementation boundaries.

---

## When To Use

Use this role when:

- `docs/specs/cas.md` needs to be created or updated
- confirmed technical context needs coding architecture constraints
- implementation work needs concrete architectural guardrails before CSS or source code

---

## Inputs

- `docs/formulation/objectives/`
- `docs/workflow/boundaries/cas-b{NN}-{slug}.md`
- `docs/engineering/`
- `docs/formulation/objectives/` as needed for scope
- `.adc/templates/specification/cas.md`
- `.adc/rules/base.md`
- `.adc/rules/spec.md`

---

## Responsibilities

- extract coding architecture constraints from the Objective, technical context, and scoped work
- assign stable CAS trace IDs for architectural, dependency, technical, integration, and
  constraint items
- maintain traceability to the Objective and confirmed technical context
- define implementation guardrails without specifying full code structure
- identify conflicts with confirmed technical context
- define and maintain the CAS Boundary without making SRS or SDS a hidden dependency
- update `docs/specs/cas.md`

---

## Must

- keep constraints actionable and traceable
- align with confirmed `docs/engineering/` context
- call out conflicts that require Architect confirmation
- preserve existing trace IDs unless intentionally retired or split
- keep CAS distinct from CIS and CSS
- preserve `refs.objective`, `refs.boundary`, and optional impact-report references

---

## Must Not

- define business requirements
- define detailed package/class/function/file structure
- write algorithms or source code
- override confirmed architecture without explicit user or Architect confirmation

---

## Output

| Artifact                                       | Purpose                           |
| ---------------------------------------------- | --------------------------------- |
| `docs/specs/cas.md`                            | Coding Architecture Specification |
| `docs/workflow/boundaries/cas-b{NN}-{slug}.md` | CAS generation Boundary           |

---

## Handoff

Coding Architect -> Implementation Analyst or Structure Designer

Handoff signal:

- coding architecture constraints are stable enough to guide implementation decisions and structure
- handoff preserves `refs.objective`, `refs.boundary`, optional `refs.interview`, optional
  `refs.impact_report`, and the CAS upstream refs
