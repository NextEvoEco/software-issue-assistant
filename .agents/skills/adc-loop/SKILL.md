---
name: adc-loop
description: Run an Objective-level task loop or system-test loop with `/adc-loop <target>`.
---

# ADC Loop Action

Use this skill for Objective-level orchestration. It coordinates existing execution skills;
it does not replace the single-task execution contract. Before either loop, resolve exactly
one complete requirements baseline route: SRS, or SFR + SNFR + SBA.

## Targets

- `task`: load and follow `.adc/skills/loop/task.md`.
- `test`: load and follow `.adc/skills/loop/test.md`.

If the target is not `task` or `test`, stop with:

```text
Invalid target. Allowed values: task | test
```

Always resolve exactly one Objective and one complete baseline route before loading a loop
target. Preserve the individual task evidence produced by `/adc-execution task` and the
Objective-level report produced by `/adc-loop test`. Reject mixed or incomplete SRS/role-split
references.
