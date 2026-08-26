---
name: adc-loop-test
description: Run an Objective-level system test and generate its test report.
---

# Objective System Test Loop

## Command

```text
/adc-loop test --objective <objective-path>
```

## Purpose

Run the complete system-test scope for one Objective after its task set has been
implemented, then record a durable report that combines execution results with
task-level evidence.

## Required context

Read, in order:

1. `README.md`, `AGENTS.md`, `.adc/status.md`, and `.adc/memory.md` when present.
2. The selected Objective and `docs/workflow/tasks/o{NN}/plan.md`.
3. All task definitions, Execution Task Boundaries, and task evidence for the Objective.
4. Exactly one complete requirements baseline: `docs/specs/srs.md`, or all three
   `docs/specs/sfr.md`, `docs/specs/snfr.md`, and `docs/specs/sba.md`.
5. The selected baseline Boundaries, review results, and the relevant specifications, especially
   `docs/specs/sts.md` when present.
6. `docs/engineering/README.md`, `architecture.md`, `stack.md`, `dependencies.md`,
   `conventions.md`, `repo-structure.md`, and `testing.md`.
7. `.adc/templates/reports/test.md`.

The system-test command, test levels, environment, and reporting inputs must come
from `docs/engineering/testing.md` and the Objective's specifications. Do not
invent a command when the engineering context is still a scaffold or placeholder.

## Preconditions

Stop and record a blocked report if:

- exactly one Objective cannot be resolved;
- the task plan or required task evidence is missing;
- the requirements baseline route is missing, incomplete, unreviewed, or mixes SRS with SFR/SNFR/SBA;
- the system-test scope is not defined by the Objective/specifications; or
- `docs/engineering/testing.md` does not define a runnable command and environment.

Task evidence is the input to the report, not a replacement for the system test.
The system-test loop must not mix SRS with the role-split SFR/SNFR/SBA baseline.

## Procedure

1. Resolve the Objective ID, task plan, system-test scope, and required test levels.
2. Verify that every required task has evidence and collect each task's test result, limitations, and traceability references.
3. Resolve the full-system test command from `docs/engineering/testing.md`.
4. Run the command without modifying source or test code. Capture exit code, duration, environment, counts, coverage, and failure output.
5. Write `docs/reports/tests/o{NN}-system-test.md` from `.adc/templates/reports/test.md`.
6. Set report status to `completed` only when the required system tests pass; use `partial` or `blocked` when the scope or execution is incomplete, and retain failure details.
7. Update `.adc/status.md` with the report path, result, and resume point.

## Report contract

The report must contain:

- Objective and task-plan references;
- task/evidence aggregation;
- system-test command and test levels;
- result counts and coverage when available;
- test environment and dependencies;
- failed tests, failure analysis, and captured logs;
- traceability to specifications and task evidence;
- limitations and the next action when the result is not complete.

Do not create a separate task evidence artifact for this loop. Task evidence
remains authoritative for task execution; this report is authoritative for the
Objective-level system-test run.

## Safety

- Run the defined system-test command as one Objective-scoped operation.
- Do not silently change specifications, source code, tests, or engineering context.
- If the test command is unsafe or depends on unavailable external services, stop and record the limitation.
