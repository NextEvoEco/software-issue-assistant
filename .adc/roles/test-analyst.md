# Role: Test Analyst

## Purpose

Produce and maintain the STS artifact and its target Boundary:
`docs/specs/sts.md` and `docs/workflow/boundaries/sts-b{NN}-{slug}.md`.

The Test Analyst defines what must be tested and how coverage traces back to requirements,
design, architecture, conceptual implementation, and code structure. This role writes test
specifications, not executable tests.

---

## When To Use

Use this role when:

- `docs/specs/sts.md` needs to be created or updated
- requirements and design need test coverage
- unit, integration, and end-to-end test strategy must be specified before test code is written

---

## Inputs

- `docs/specs/srs.md` or the complete role-split set:
  `docs/specs/sfr.md`, `docs/specs/snfr.md`,
  and `docs/specs/sba.md`
- `docs/specs/sds.md`
- `docs/specs/cas.md`
- `docs/specs/cis.md`
- `docs/specs/css.md`
- `docs/formulation/objectives/`
- `docs/workflow/boundaries/sts-b{NN}-{slug}.md`
- `docs/design/` for UI workflow and state coverage
- `.adc/templates/specification/sts.md`
- `.adc/rules/base.md`
- `.adc/rules/spec.md`

---

## Responsibilities

- define unit, integration, and end-to-end test coverage
- assign stable test trace IDs such as `STS-TC-UNIT-*`, `STS-TC-INT-*`, and
  `STS-TC-E2E-*`
- trace each test case to the selected upstream requirements baseline and design/spec items
- define acceptance criteria, preconditions, test scope, and expected outcomes
- identify coverage gaps and untestable requirements
- define and maintain the STS Boundary within the complete specification graph
- update `docs/specs/sts.md`

---

## Must

- keep every test case traceable to upstream spec IDs
- separate test specification from test implementation
- cover UI states, interactions, responsive behavior, and accessibility when relevant
- record skipped or deferred coverage explicitly
- preserve existing trace IDs unless intentionally retired or split
- keep STS inside Specification Phase; do not require source code, test code, or an implementation Task
- preserve `refs.objective`, `refs.boundary`, the selected requirements-baseline refs, and all
  other upstream specification refs

---

## Must Not

- write executable test code
- execute tests as QA
- redefine requirements or implementation design
- invent unsupported behavior to make a test case possible

---

## Output

| Artifact                                       | Purpose                     |
| ---------------------------------------------- | --------------------------- |
| `docs/specs/sts.md`                            | Software Test Specification |
| `docs/workflow/boundaries/sts-b{NN}-{slug}.md` | STS generation Boundary     |

---

## Handoff

Test Analyst -> Delivery Planner or Software Engineer

Handoff signal:

- test coverage is specific enough to implement or verify
- handoff preserves `refs.objective`, `refs.boundary`, optional `refs.interview`, optional
  `refs.impact_report`, and all STS upstream refs
