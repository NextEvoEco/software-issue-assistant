---
name: adc-plan
description: Plan specification Boundaries and implementation task sets with the `/adc-plan <target>` command.
---

# Plan Action

Use this skill when the user invokes `/adc-plan <target>` or requests planning for a
specification Boundary or an implementation task set.

## Syntax

```text
/adc-plan <target> [options]
```

## Targets

`<target>` is required. Valid targets are:

- `srs`: use `.adc/skills/plan/srs.md`
- `sds`: use `.adc/skills/plan/sds.md`
- `sts`: use `.adc/skills/plan/sts.md`
- `cas`: use `.adc/skills/plan/cas.md`
- `cis`: use `.adc/skills/plan/cis.md`
- `css`: use `.adc/skills/plan/css.md`
- `sfr`: use `.adc/skills/plan/sfr.md`
- `snfr`: use `.adc/skills/plan/snfr.md`
- `sba`: use `.adc/skills/plan/sba.md`
- `task`: use `.adc/skills/plan/task.md`

Reject any other value and report the allowed values:
`srs | sfr | snfr | sba | sds | sts | cas | cis | css | task`.

Load and execute only the selected target skill. Resolve the Objective and target-specific
upstream artifacts before writing. Do not run multiple planning targets in one invocation.

For `task`, resolve the complete Objective specification chain and create the Objective-level
task plan, all task definitions, and one Execution Task Boundary per task. Do not generate
source code, test code, or evidence during task planning.

## Specification Boundary Planning Contract

Each plan skill creates or revises exactly one specification Boundary at:

```text
docs/workflow/boundaries/{target}-b{NN}-{slug}.md
```

Build the Boundary from `.adc/templates/workflow/boundary.md` and preserve its structure.
The generated Boundary must contain:

- `meta.target` for the selected target
- `meta.phase: specification`
- `meta.status: draft` until human confirmation
- `meta.creation_method: plan`
- the target-specific `owner_role`
- `refs.objective` pointing to the resolved Objective
- `refs.upstream` containing every required upstream artifact
- `refs.artifact` pointing to `docs/specs/{target}.md`
- `relations.depends_on` matching the Objective and upstream dependency graph

The Boundary must explicitly record Purpose, In Scope, Out of Scope, Constraints, Inputs,
Expected Output, Traceability Rules, Open Questions, Confirmation, and Change Control.
Preserve existing interview, impact-report, primary, related, and dependency references when
revising a draft Boundary.

## Execution Rules

1. Validate that the target is exactly one of the allowed values.
2. Load the corresponding `.adc/skills/plan/{target}.md` file, role, rules, and templates
   required by that skill.
3. Resolve exactly one Objective and all required upstream artifacts from explicit options or
   the active artifact chain. Stop on missing or ambiguous inputs.
4. For specification targets, resolve one target Boundary and never overwrite a confirmed
   Boundary; report its path for explicit review or revision.
5. For `task`, resolve the complete specification chain and plan the entire Objective task set
   through `.adc/skills/plan/task.md`.
6. Create or revise only the artifacts allowed by the selected target. Do not modify the
   Objective, upstream specifications, unrelated Boundaries, or unrelated task artifacts.
7. Do not generate specifications, source code, test code, or evidence during planning.
8. Reject ambiguous Boundary, Objective, upstream, task, or output-path candidates. Do not
   silently expand the Objective or the selected task scope.

## Target Dependency Graph

- `srs`: Objective
- `sfr`: Objective + `sfr` interview
- `snfr`: requirement Objective + `snfr` interview and optional engineering Objective
- `sba`: Objective + `sba` interview
- `cas`: Objective
- `sds`: Objective + exactly one complete requirements baseline
- `cis`: Objective + SDS + CAS
- `css`: Objective + CAS + CIS
- `sts`: Objective + exactly one complete requirements baseline + SDS + CAS + CIS + CSS

## Handoff

- A confirmed specification Boundary is consumed by `/adc-generate {target}` after review.
- A confirmed task plan is consumed by the task execution workflow, with Software Engineer
  implementing one active task and Quality Engineer recording its evidence.
