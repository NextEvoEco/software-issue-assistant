---
name: ai-development-analysis
description: Run impact or Objective-level quality analysis with `/adc-analysis target` and an optional Objective path.
---

# AI Development Analysis

Use this skill when the user invokes `/adc-analysis <target>` or requests impact or
Objective-level quality analysis.

## Syntax

```text
/adc-analysis <target> [--objective <objective-path>]
```

## Target

`<target>` is required and accepts only:

- `impact`: use `.adc/skills/analysis/impact.md`
- `quality`: use `.adc/skills/analysis/quality.md`; require exactly one Objective
  path for Objective-level quality analysis.

Reject any other value and report the allowed values: `impact | quality`.

Load and execute only the stage file selected by `<target>`. Do not run both analysis
modes in one invocation.
