---
name: adc-loop-task
description: Execute all implementation tasks belonging to one Objective in dependency order.
---

# Objective Task Loop

## Command

```text
/adc-loop task --objective <objective-path>
```

## Purpose

Execute the complete task set for one Objective while keeping each task's
generation, test execution, and evidence traceable to its own task boundary.

## Required context

Read, in order:

1. `README.md`, `AGENTS.md`, `.adc/status.md`, and `.adc/memory.md` when present.
2. The selected Objective.
3. `docs/workflow/tasks/o{NN}/plan.md`.
4. Every task definition and execution boundary referenced by the plan.
5. Exactly one complete requirements baseline: either `docs/specs/srs.md`, or all three
   `docs/specs/sfr.md`, `docs/specs/snfr.md`, and `docs/specs/sba.md`.
6. The selected baseline Boundaries, review results, and downstream specifications referenced
   by the plan.
7. `docs/engineering/README.md`, `architecture.md`, `stack.md`, `dependencies.md`,
   `conventions.md`, `repo-structure.md`, and `testing.md` as applicable.
8. `.adc/skills/execution/run-task.md`.

The engineering documents are the technical source of truth for delegated
generation and test execution. Do not substitute an undocumented configuration
file or infer missing commands.

## Preconditions

Stop and mark the loop blocked if any of these conditions is false:

- exactly one Objective is selected;
- the Objective task plan exists and identifies an ordered, acyclic task graph;
- exactly one requirements baseline route is selected and complete: SRS, or SFR + SNFR + SBA;
- the selected baseline and required downstream specifications have confirmed or approved
  review state, with no mixed SRS/role-split references;
- every planned task and its Execution Task Boundary exists and is confirmed;
- task boundaries are not stale, superseded, or shared with another Objective;
- the engineering context contains the implementation and test inputs required by the next task.

## Procedure

1. Resolve the Objective ID, selected requirements baseline route, and load its task plan.
2. Validate baseline route, task IDs, dependency references, boundary references, review state,
   and ordering before changing files.
3. For each task in dependency order:
   - confirm all dependencies are completed;
   - update `.adc/status.md` with the current Objective and task;
   - invoke `/adc-execution task --task <task-path>` and wait for its result;
   - require the task's evidence artifact before advancing.
4. If a task fails, is blocked, or cannot produce evidence, stop the loop. Do not skip it or continue unrelated tasks.
5. When all tasks complete, update `.adc/status.md` to show the Objective task loop is complete and point to every task evidence artifact.

## Evidence contract

`/adc-loop task` does not create a second copy of task evidence. Each delegated
task must produce its normal `docs/workflow/evidence/` artifact. The loop only
updates runtime status and reports the completed task set through the existing
artifacts.

## Safety

- Run tasks sequentially unless the plan explicitly defines safe parallelism.
- Never execute a task from another Objective.
- Never execute a task when the plan mixes SRS with the role-split baseline or when the selected
  baseline is incomplete.
- Never silently edit the Objective, plan, specification, or boundary to make a task executable.
- If context is incomplete, record the exact missing artifact or command in status and stop.
