---
id: "execution-test"
title: "Execute Test Stage"
category: "execution"
version: "3.0"
ai_role: "quality-engineer"
depends_on:
  - "README.md"
  - "docs/engineering/README.md"
  - "docs/engineering/architecture.md"
  - "docs/engineering/stack.md"
  - "docs/engineering/api.md"
  - "docs/engineering/testing.md"
  - ".adc/roles/quality-engineer.md"
  - ".adc/rules/base.md"
  - ".adc/rules/source-code.md"
  - ".adc/rules/test-code.md"
  - ".adc/templates/workflow/evidence.md"
  - "docs/workflow/tasks/o{NN}/t{NN}-{slug}.md"
  - "docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md"
  - "docs/specs/srs.md"
  - "docs/specs/sds.md"
  - "docs/specs/sts.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/specs/css.md"
outputs:
  - path: "docs/workflow/evidence/o{NN}-t{NN}-{slug}.md"
    description: "Test result appended to the task evidence record"
  - path: "test verification result"
    description: "Returned to the task execution orchestrator"
---

# Execute Test Stage

## 1. Purpose

Run the tests for one active implementation task and record the actual verification result.
Test commands, test levels, test locations, environment requirements, retry policy, and CI
gates come from `docs/engineering/testing.md`. Runtime and component context comes from the
other `docs/engineering/` documents.

This stage does not modify source code, test code, specifications, or the Execution Task
Boundary. A failed result is returned to `/adc-execution task`, which controls any fix-and-
rerun loop.

## 2. Command

```text
/adc-execution test --task <task-path> [--target <target>] [--test-level <level>]
```

## 3. Inputs And Authority

| Concern                                                       | Authoritative input                                     |
| ------------------------------------------------------------- | ------------------------------------------------------- |
| Project identity                                              | `README.md`                                             |
| Engineering context status                                    | `docs/engineering/README.md`                            |
| Runtime and component boundaries                              | `docs/engineering/architecture.md`                      |
| Languages and framework runtime                               | `docs/engineering/stack.md`                             |
| Interface behavior                                            | `docs/engineering/api.md`                               |
| Test commands, levels, paths, fixtures, retries, and CI gates | `docs/engineering/testing.md`                           |
| Task scope and expected outputs                               | Active task and Execution Task Boundary                 |
| Acceptance and traceability                                   | Objective, specifications, and task acceptance criteria |

Do not use `.adc/config.yaml`, hardcoded test commands, or legacy contract-coding settings.
If the engineering context does not define a required test command or environment, stop with
`blocked` and identify the missing document section.

## 4. Preconditions

- The task and Execution Task Boundary exist and are not stale or superseded.
- Source and test paths are resolvable from the task, Boundary, and engineering context.
- The test command and selected test level are defined by `testing.md`.
- Required services, fixtures, environment variables, and dependencies are documented.
- Existing evidence is loaded when this is a repeated test run.

## 5. Execution Steps

1. Read the repository bootstrap files, active Objective, task, Boundary, specifications, and
   all applicable engineering documents.
2. Resolve the test command, test level, source/test paths, environment setup, retry policy,
   and CI gates from `docs/engineering/testing.md`.
3. Validate that the requested target and test level are allowed by the task, Boundary, and
   engineering context.
4. Run the documented test command without changing implementation files.
5. Capture command, environment, exit code, counts, duration, coverage when available, and
   complete failure output.
6. Verify the result against every applicable task acceptance criterion and Trace ID.
7. Create or append the result to
   `docs/workflow/evidence/o{NN}-t{NN}-{slug}.md` using `.adc/templates/workflow/evidence.md`.
8. Return `passed`, `failed`, or `blocked` with the evidence path to `/adc-execution task`.

## 6. Failure Handling

- Test failure: record the failure and return `failed`; do not fix source or test code here.
- Missing command, dependency, fixture, or environment: return `blocked`.
- Boundary or acceptance mismatch: return `blocked` and identify the conflicting artifact.
- Repeated runs append to the same evidence file; never create a second task evidence file.

## 7. Rules

- Preserve the exact command and raw result needed to reproduce the run.
- Do not claim success when a configured test level was skipped.
- Do not infer a pass threshold that is not documented in `testing.md`.
- Do not modify `docs/engineering/` during test execution; update it through a separate
  technical-context change.
