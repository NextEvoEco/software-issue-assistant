---
name: adc-interview
description: Conduct goal, intent, objective, boundary, specification, SFR, SNFR, SBA, or engineering-baseline interviews with the `/adc-interview` command and a selected target.
---

# Interview Action

Use this skill when the user invokes `/adc-interview <target>` or requests a structured
goal, intent, objective, boundary, specification, NFR, business rules, requirements, or
engineering-baseline or non-functional-requirements interview.

## Syntax

```text
/adc-interview <target> [options]
```

## Target

`<target>` is required and accepts only:

- `goal`: use `.adc/skills/interview/goal.md`
- `intent`: use `.adc/skills/interview/intent.md`
- `objective`: use `.adc/skills/interview/objective.md`
- `boundary`: use `.adc/skills/interview/boundary.md`
- `srs`: use `.adc/skills/interview/srs.md`
- `sds`: use `.adc/skills/interview/sds.md`
- `sts`: use `.adc/skills/interview/sts.md`
- `cas`: use `.adc/skills/interview/cas.md`
- `cis`: use `.adc/skills/interview/cis.md`
- `css`: use `.adc/skills/interview/css.md`
- `snfr`: use `.adc/skills/interview/snfr.md`
- `sba`: use `.adc/skills/interview/sba.md`
- `sfr`: use `.adc/skills/interview/sfr.md`
- `engineering`: use `.adc/skills/interview/engineering.md`

Reject any other value and report the allowed values:
`goal | intent | objective | boundary | srs | sds | sts | cas | cis | css | snfr | sba | sfr | engineering`.

Load and execute only the stage file selected by `<target>`. Preserve and apply the
selected stage's documented options and workflow. Do not run multiple interview modes in
one invocation.
