---
id: "plan-implementation-task-set"
title: "Plan Implementation Task Set"
category: "plan"
version: "1.0"
ai_role: "delivery-planner"
est_token_cost: 8000
depends_on:
  - ".adc/roles/delivery-planner.md"
  - ".adc/templates/workflow/task.md"
  - ".adc/templates/workflow/boundary.md"
  - "docs/formulation/goals/"
  - "docs/formulation/objectives/o{NN}-{slug}.md"
  - "docs/specs/srs.md"
  - "docs/specs/sfr.md"
  - "docs/specs/snfr.md"
  - "docs/specs/sba.md"
  - "docs/specs/sds.md"
  - "docs/specs/sts.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/specs/css.md"
  - "docs/workflow/boundaries/"
outputs:
  - path: "docs/workflow/tasks/o{NN}/plan.md"
    description: "Objective-level task plan with order, dependencies, and acceptance coverage"
  - path: "docs/workflow/tasks/o{NN}/t{NN}-{slug}.md"
    description: "Independently executable implementation task definitions"
  - path: "docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md"
    description: "Execution Task Boundary for each planned task"
  - path: ".adc/status.md"
    description: "Planning state update"
---

# Plan Implementation Task Set

## 1. Purpose

Plan the complete implementation task set for one confirmed Objective. This skill combines
functional task decomposition with the per-task build, test, verification, and evidence
contract. It creates planning artifacts only; it does not implement source code, generate
test code, run tests, or produce execution evidence.

## 2. Canonical command

```text
/adc-plan task [--objective <objective-path>] [--goal <goal-path>] [--file <plan-path>]
```

`task` is the Phase 3 implementation-planning target. One invocation plans the entire
Objective task set; it must not silently plan only the next task or create a second task
planning track.

## 3. Input contract

Resolve exactly one confirmed Objective from the explicit path or the active artifact chain.
Read its Goal when one is referenced, then resolve exactly one complete requirements baseline
route followed by the rest of the specification chain:

- either `docs/specs/srs.md`, or all of:
  - `docs/specs/sfr.md`
  - `docs/specs/snfr.md`
  - `docs/specs/sba.md`
- `docs/specs/sds.md`
- `docs/specs/sts.md`
- `docs/specs/cas.md`
- `docs/specs/cis.md`
- `docs/specs/css.md`

Also read the applicable baseline and specification Boundaries and any related Impact Report, review
report, evidence, project context, or UI design references. Stop on missing, stale, or
ambiguous Objective, specification, Boundary, or upstream reference. Do not invent a
requirement, Trace ID, implementation detail, or dependency to fill a gap.

## 4. Planning boundary

The task plan controls one Objective and all tasks derived from it:

- plan path: `docs/workflow/tasks/o{NN}/plan.md`
- task path: `docs/workflow/tasks/o{NN}/t{NN}-{slug}.md`
- Execution Task Boundary path: `docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md`
- task planning owner: `delivery-planner`
- task phase: `implementation`

Each task must remain separate from all specification Boundaries. A task Boundary controls
source code, test code, configuration, and verification evidence for one task; it must not
be used to revise a specification Boundary.

## 5. Task decomposition contract

### 5.1 Primary split rule

Split by user-acceptable functionality or observable behavior. Trace IDs, modules, files,
and test cases are supporting checks; they must not replace an independently verifiable
user outcome as the task boundary.

### 5.2 Independent acceptance

Every task must be independently verifiable and must include:

- a clear Purpose and In Scope / Out of Scope boundary;
- explicit Must and Must Not constraints;
- concrete Inputs and Outputs;
- testable acceptance criteria;
- a Test Plan;
- references to the Objective, selected requirements baseline, and all applicable SDS, STS, CAS,
  CIS, and CSS inputs;
- the complete execution chain: generate Boundary, generate source code, generate test code,
  run test, and produce evidence.

### 5.3 Dependency order

Order tasks from foundation to integration and record every dependency in the task plan.
Do not create circular dependencies. Do not start a downstream task before its dependencies
are complete, and do not use a placeholder such as “handle later” to bypass an unfinished
dependency.

## 6. Output contract

### 6.1 Objective task plan

Create or revise exactly one `docs/workflow/tasks/o{NN}/plan.md` containing:

1. Objective and confirmed scope;
2. Goal, specification, Boundary, and related evidence references;
3. the complete task set for the Objective;
4. task order and dependency graph;
5. acceptance coverage mapped to the selected requirements baseline (SRS or SFR/SNFR/SBA),
   SDS, STS, CAS, CIS, and CSS Trace IDs;
6. execution constraints and task-level handoff rules; and
7. unresolved questions or explicit planning blockers.

### 6.2 Task definitions

For every task in the plan, create one file at
`docs/workflow/tasks/o{NN}/t{NN}-{slug}.md` using
`.adc/templates/workflow/task.md`. Preserve the template structure and populate the task
with stable metadata, Objective and specification references, its dependency list,
acceptance criteria, test plan, and the complete execution chain.

### 6.3 Execution Task Boundaries

For every task, create one Boundary from `.adc/templates/workflow/boundary.md` at
`docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md` with:

- `meta.target: task`;
- `meta.phase: implementation`;
- `meta.status: draft` until human confirmation;
- `meta.creation_method: plan`;
- `meta.owner_role: delivery-planner`;
- `refs.objective` pointing to the resolved Objective;
- `refs.artifact` pointing to the task file;
- `refs.upstream` containing the task plan, task inputs, and applicable specifications;
- In Scope and Out of Scope limited to that task; and
- expected source, test, configuration, and evidence outputs.

Do not overwrite a confirmed Execution Task Boundary. Stop and report its path for explicit
review or revision.

### 6.4 State and evidence contract

Use the task status values from `.adc/templates/workflow/task.md` and the evidence status
values from `.adc/templates/workflow/evidence.md`. Each task has one evidence file at
`docs/workflow/evidence/o{NN}-t{NN}-{slug}.md`; append repeated test runs to that file
instead of creating a second evidence record for the same task.

Update `.adc/status.md` so the task-planning state, active Objective, plan path, and next
action are resumable.

## 7. Traceability and scope rules

- Preserve Goal and Objective identity; task planning must not redefine either one.
- Preserve all relevant upstream specification and Boundary references.
- Map each task acceptance criterion to the applicable selected baseline IDs (SRS or FR/NFR/BA),
  SDS, STS, CAS, CIS, and CSS Trace IDs in the plan or task references.
- Keep implementation details within the task Boundary and the confirmed specifications.
- Do not generate new requirements, specifications, source code, test code, or evidence.
- Do not modify upstream Objective, specifications, specification Boundaries, or unrelated
  task artifacts.

## 8. Planning workflow

1. Resolve one Objective, Goal, exactly one complete requirements baseline route, all applicable
   specifications and Boundaries, and related evidence.
2. Confirm that the specification chain is complete and stable enough for implementation.
3. Extract user-acceptable outcomes and derive the complete task set.
4. Order the tasks by dependency and reject circular or deferred dependencies.
5. Write the Objective-level `plan.md` and its acceptance coverage matrix.
6. Write one template-compliant task file for every planned task.
7. Write one draft Execution Task Boundary for every task.
8. Validate paths, metadata, references, scope, dependency order, acceptance coverage, and
   the one-task/one-evidence-file rule.
9. Update `.adc/status.md` and report the plan, task files, Boundaries, blockers, and required
   human confirmation.

## 9. Handoff

After human confirmation, each task is executed independently by the task execution
workflow. The Software Engineer consumes the active task and its Execution Task Boundary;
the Quality Engineer verifies acceptance criteria and records the task's evidence.
