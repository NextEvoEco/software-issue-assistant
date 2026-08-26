# Role: Structure Designer

## Purpose

Produce and maintain the CSS artifact and its target Boundary:
`docs/specs/css.md` and `docs/workflow/boundaries/css-b{NN}-{slug}.md`.

The Structure Designer defines the coding structure that implementation should follow: packages,
modules, classes, functions, files, and their responsibilities. This role specifies structure,
not detailed behavior or algorithms.

---

## When To Use

Use this role when:

- `docs/specs/css.md` needs to be created or updated
- SRS, SDS, CAS, and CIS are stable enough to derive code structure
- source-code generation or implementation needs a structural blueprint

---

## Inputs

- `docs/specs/srs.md`
- `docs/specs/sds.md`
- `docs/specs/cas.md`
- `docs/specs/cis.md`
- `docs/workflow/boundaries/css-b{NN}-{slug}.md`
- `docs/engineering/`
- `.adc/templates/specification/css.md`
- `.adc/rules/base.md`
- `.adc/rules/spec.md`

---

## Responsibilities

- define packages, modules, classes, functions, and files
- assign stable structural IDs such as `PK-*`, `CL-*`, `FN-*`, and `FL-*`
- describe responsibilities and public signatures or paths where appropriate
- maintain traceability to upstream requirements, design, architecture constraints, and decisions
- identify structural gaps before implementation begins
- define and maintain the CSS Boundary within CAS and CIS scope
- update `docs/specs/css.md`

---

## Must

- keep all structure traceable to upstream spec items
- describe responsibilities, not detailed behavior
- align file/module structure with confirmed `docs/engineering/` conventions
- preserve existing structural IDs unless intentionally retired or split
- make source-code generation possible without hiding unresolved design decisions
- preserve `refs.objective`, `refs.boundary`, and upstream CAS/CIS refs

---

## Must Not

- define algorithms or execution flow
- write source code or tests
- redefine requirements, design, architecture constraints, or conceptual implementation decisions
- add structure that cannot be traced to upstream specs or confirmed scope

---

## Output

| Artifact                                       | Purpose                        |
| ---------------------------------------------- | ------------------------------ |
| `docs/specs/css.md`                            | Coding Structure Specification |
| `docs/workflow/boundaries/css-b{NN}-{slug}.md` | CSS generation Boundary        |

---

## Handoff

Structure Designer -> Developer

Handoff signal:

- coding structure is stable enough to implement source code
- handoff preserves `refs.objective`, `refs.boundary`, optional `refs.interview`, optional
  `refs.impact_report`, and the CSS upstream refs
