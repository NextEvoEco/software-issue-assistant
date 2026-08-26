---
name: adc-generate
description: Generate formulation, specification, or implementation artifacts with the `/adc-generate <target>` command.
---

# Generate Action

Use this skill when the user invokes `/adc-generate <target>` or requests a structured
artifact generation or revision.

## Syntax

```text
/adc-generate <target> [options]
```

## Targets

`<target>` is required. Valid targets are:

- `goal`: use `.adc/skills/generate/goal.md`
- `intent`: use `.adc/skills/generate/intent.md`
- `objective`: use `.adc/skills/generate/objective.md`
- `sfr`: use `.adc/skills/generate/sfr.md`
- `snfr`: use `.adc/skills/generate/snfr.md`
- `sba`: use `.adc/skills/generate/sba.md`
- `srs`: use `.adc/skills/generate/srs.md`
- `split`: use `.adc/skills/generate/split.md`
- `merge`: use `.adc/skills/generate/merge.md`
- `sds`: use `.adc/skills/generate/sds.md`
- `cas`: use `.adc/skills/generate/cas.md`
- `cis`: use `.adc/skills/generate/cis.md`
- `css`: use `.adc/skills/generate/css.md`
- `sts`: use `.adc/skills/generate/sts.md`
- `source`: use `.adc/skills/generate/source.md`
- `test`: use `.adc/skills/generate/test.md`

Reject any other value and report the allowed values:
`goal | intent | objective | sfr | snfr | sba | srs | split | merge | sds | cas | cis | css | sts | source | test`.

Load and execute only the selected target skill. Resolve its upstream artifacts before
writing. Preserve Objective, Boundary, interview, impact-report, role, and upstream
references defined by the selected skill. Do not run multiple generation targets in one
invocation.

## Internal Boundary Resolver

For specification targets `sfr | snfr | sba | srs | sds | sts | cas | cis | css`, generation must resolve the
target Boundary before reading generation inputs. For transformation targets `split` and `merge`, resolve an
action Boundary before reading the source baseline:

1. Resolve the current Objective, target, and upstream artifact candidates.
2. Locate the unique Boundary at
   `docs/workflow/boundaries/{target}-b{NN}-{slug}.md`.
3. If it does not exist, create a draft Boundary from
   `.adc/templates/workflow/boundary.md` with `creation_method: generate`.
4. Populate `refs.objective`, `refs.upstream`, `relations.depends_on`, `owner_role`, and the
   target artifact reference from the resolved context.
5. Preserve existing Boundary metadata and content when the Boundary already exists.
6. Return the resolved Boundary path to the selected generate skill.

For `split` and `merge`, use `docs/workflow/boundaries/{target}-b{NN}-{slug}.md`, set
`meta.operation` to the selected action, and set `meta.input_requirements_baseline` and
`meta.output_requirements_baseline` to the action's contract. A transformation Boundary must
declare every source artifact in `refs.source_artifacts` and its lineage relation. Create a draft
from `.adc/templates/workflow/boundary.md` when no unique Boundary exists. One invocation performs
one transformation and preserves all source artifacts.

The resolver must reject ambiguous Objective, Boundary, or upstream candidates. It must not
create an implementation Task Boundary or silently expand the Objective.
