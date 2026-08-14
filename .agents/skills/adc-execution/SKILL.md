---
name: adc-execution
description: Execute one implementation task or run its tests with `/adc-execution <target>`.
---

# ADC Execution Action

Use this skill for both implementation-task execution and test execution. It is the single
agent-facing wrapper for the execution skills previously exposed through separate wrappers.

Valid targets:

- `task`: use `.adc/skills/execution/run-task.md`
- `test`: use `.adc/skills/execution/run-test.md`

Reject any other target and report:

```text
Invalid target. Allowed values: task | test
```

Load only the selected execution skill. Preserve the active task, Execution Task Boundary,
Objective, engineering context, specification, status, and evidence references. Do not execute
a different task or create a second evidence file for the same task.

The legacy `execution-run-test` and `planning-execute-task` wrappers are removed. Use this
skill with `/adc-execution task` or `/adc-execution test`.
