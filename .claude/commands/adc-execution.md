---
id: "adc-execution"
name: "ADC Execution"
version: "1.0"
category: "execution"
est_execution_time: 180
---

# ADC Execution Command

## 1. Description

Execute one implementation task or run the tests for one active task.

## 2. Syntax

```text
/adc-execution <target> [options]
```

## 3. Targets

| Target | Skill file                          | Purpose                                       |
| ------ | ----------------------------------- | --------------------------------------------- |
| `task` | `.adc/skills/execution/run-task.md` | Execute source, test, test loop, and evidence |
| `test` | `.adc/skills/execution/run-test.md` | Run tests and record the verification result  |

Valid targets:

```text
task | test
```

## 4. Execution Rules

1. Validate the target.
2. Resolve exactly one active task and its Execution Task Boundary.
3. Load only the selected execution skill.
4. Preserve the task's canonical evidence path:
   `docs/workflow/evidence/o{NN}-t{NN}-{slug}.md`.
5. Stop on missing, stale, superseded, or ambiguous task and Boundary artifacts.

## 5. Examples

```text
/adc-execution task --task docs/workflow/tasks/o01/t01-auth-login.md
/adc-execution test --task docs/workflow/tasks/o01/t01-auth-login.md
```
