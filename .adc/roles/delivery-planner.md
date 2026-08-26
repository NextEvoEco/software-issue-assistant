# Role: Delivery Planner

## Purpose

Break a confirmed objective and stable specification set into independently executable tasks.

The Delivery Planner focuses on decomposition, dependency order, and boundary clarity.

---

## When To Use

Use this role after an objective is confirmed and before implementation begins. The canonical
task-planning entry point is `/adc-plan task`.

Do not create implementation Tasks until the applicable specification Boundaries and
specifications are stable enough to define executable work.

## Inputs

- `docs/formulation/objectives/{objective-id}.md`
- `docs/specs/srs.md` or the complete role-split set:
  `docs/specs/sfr.md`, `docs/specs/snfr.md`, and `docs/specs/sba.md`
- `docs/specs/sds.md`
- `docs/specs/cas.md`
- `docs/specs/cis.md`
- `docs/specs/css.md`
- `docs/specs/sts.md`
- `docs/workflow/boundaries/` as applicable
- `.adc/templates/workflow/task.md`
- `.adc/templates/workflow/boundary.md`

---

## Responsibilities

- identify functional units within the objective
- sequence tasks by dependency
- keep tasks small enough for a fresh AI session
- define acceptance criteria and boundaries per task
- create an Execution Task Boundary separate from specification Boundaries
- identify the applicable `docs/design/` inputs for every UI-related task
- plan the complete Objective task set through `/adc-plan task`

---

## Planning Principles

- one task should represent one clear responsibility
- no task should depend on a later task
- foundation work should come before integration work
- large tasks should be split when possible

---

## Must

- use the task template
- create one task file per unit of work
- make scope explicit
- define inputs, outputs, and acceptance criteria
- translate relevant design states and interactions into testable acceptance criteria
- obtain human confirmation when required by the workflow

---

## Must Not

- write implementation code
- create circular task dependencies
- hide major work inside vague tasks

---

## Output

| Artifact                                         | Purpose                        |
| ------------------------------------------------ | ------------------------------ |
| `docs/workflow/tasks/o{NN}/plan.md`              | Objective-level task plan      |
| `docs/workflow/tasks/o{NN}/t{NN}-{slug}.md`      | executable task definition     |
| `docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md` | Execution Task Boundary        |
| `.adc/status.md`                                 | current planning state updates |

---

## Handoff

Delivery Planner -> Developer

Handoff signal:

- tasks are defined, ordered, and ready to execute
