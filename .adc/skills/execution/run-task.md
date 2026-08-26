---
id: "execution-run-task"
title: "Execute Implementation Task"
category: "execution"
version: "1.0"
ai_role: "software-engineer"
supporting_roles:
  - "quality-engineer"
est_token_cost: 20000
depends_on:
  - "README.md"
  - "docs/engineering/README.md"
  - "docs/engineering/architecture.md"
  - "docs/engineering/stack.md"
  - "docs/engineering/api.md"
  - "docs/engineering/testing.md"
  - ".adc/roles/software-engineer.md"
  - ".adc/roles/quality-engineer.md"
  - "docs/workflow/tasks/o{NN}/t{NN}-{slug}.md"
  - "docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md"
  - ".adc/skills/generate/source.md"
  - ".adc/skills/generate/test.md"
  - ".adc/skills/execution/run-test.md"
  - ".adc/templates/workflow/evidence.md"
outputs:
  - path: "source changes"
    description: "Implementation changes within the active Execution Task Boundary"
  - path: "test changes"
    description: "Test code within the active Execution Task Boundary"
  - path: "docs/workflow/evidence/o{NN}-t{NN}-{slug}.md"
    description: "One evidence record for the task, including repeated test runs"
  - path: ".adc/status.md"
    description: "Resumable task execution state"
---

# Execute Implementation Task

## 1. Purpose

Execute one confirmed implementation task through source generation, test generation,
test execution, failure handoff, and evidence recording. This skill is the orchestration
entry point; each stage remains responsible for its own contract.

## 2. Command

```text
/adc-execution task --task <task-path> [--max-iterations <number>]
```

## 3. Preconditions

- The task file exists and is the active task.
- The required `docs/engineering/` files exist and are complete enough for the task.
- The Execution Task Boundary exists at
  `docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md`.
- The Boundary is confirmed and has not been marked stale or superseded.
- The Objective and required specifications are available.
- The task has a single evidence path:
  `docs/workflow/evidence/o{NN}-t{NN}-{slug}.md`.
- No required engineering context remains a placeholder or `Pending implementation`.

## 4. Execution Loop

1. Read the repository bootstrap files, active Objective, task, Boundary, specifications,
   `docs/engineering/` context, and existing evidence.
2. Set the task status to `in_progress` in `.adc/status.md`.
3. Invoke `/adc-generate source --task <task-path>` within the Boundary.
4. Invoke `/adc-generate test --task <task-path>` within the Boundary.
5. Invoke `/adc-execution test --task <task-path>`.
6. Append the test result to the task's single evidence file.
7. If tests pass, verify every acceptance criterion and mark the task `completed` when
   evidence is complete.
8. If tests fail, pass the failure context back to source implementation, increment the
   iteration counter, and repeat from step 3 until `max-iterations` is reached.
9. If the failure is caused by a missing requirement, stale specification, Boundary conflict,
   test defect, or environment blocker, stop with task status `blocked` and record the reason.

## 5. Safety Rules

- Never expand the task beyond the confirmed Execution Task Boundary.
- Never modify specifications or the Execution Task Boundary during the loop.
- The test stage must not silently modify source or test code.
- Do not create a second evidence file for the same task.
- Do not mark a task complete without passing acceptance evidence.
- Preserve each test iteration's command, result, and failure details in the evidence file.

## 6. Handoffs

| Stage             | Owner                            | Handoff                                  |
| ----------------- | -------------------------------- | ---------------------------------------- |
| Source generation | Software Engineer                | Source changes ready for test generation |
| Test generation   | Software Engineer / Test Analyst | Test code ready for execution            |
| Test execution    | Quality Engineer                 | Pass/fail result and raw output          |
| Evidence          | Quality Engineer                 | Acceptance verification and task status  |

## 7. Outputs

- Source and test changes limited to the active Boundary.
- `docs/workflow/evidence/o{NN}-t{NN}-{slug}.md`.
- Updated `.adc/status.md`.
- Updated `.adc/memory.md` only when durable non-obvious facts are discovered.
