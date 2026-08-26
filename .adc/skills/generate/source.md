---
id: "generate-source-code"
title: "Generate Source Code Stage"
category: "generate"
version: "3.0"
ai_role: "software-engineer"
depends_on:
  - "README.md"
  - "docs/engineering/README.md"
  - "docs/engineering/architecture.md"
  - "docs/engineering/stack.md"
  - "docs/engineering/api.md"
  - "docs/engineering/testing.md"
  - ".adc/roles/software-engineer.md"
  - ".adc/rules/base.md"
  - ".adc/rules/source-code.md"
  - "docs/workflow/tasks/o{NN}/t{NN}-{slug}.md"
  - "docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md"
  - "docs/specs/srs.md OR docs/specs/sfr.md + docs/specs/snfr.md + docs/specs/sba.md"
  - "docs/specs/sds.md"
  - "docs/specs/sts.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/specs/css.md"
outputs:
  - path: "source paths defined by the active task and engineering context"
    description: "Generated or updated source code"
  - path: "source validation result"
    description: "Returned to the task execution orchestrator"
---

# Generate Source Code Stage

## 1. Purpose

Generate or modify source code for one active implementation task. Technical decisions,
runtime structure, languages, frameworks, interfaces, and repository conventions come from
`docs/engineering/`; the task and Execution Task Boundary control the allowed change scope.

This stage does not generate test code, execute tests, modify specifications, or create the
task evidence record.

## 2. Command

```text
/adc-generate source --task <task-path> [--file <path>] [--prompt <text>]
```

## 3. Inputs And Authority

| Concern                                                 | Authoritative input                                                               |
| ------------------------------------------------------- | --------------------------------------------------------------------------------- |
| Project identity                                        | `README.md`                                                                       |
| Engineering context status and writing rules            | `docs/engineering/README.md`                                                      |
| Runtime components, module boundaries, source locations | `docs/engineering/architecture.md`                                                |
| Languages, frameworks, dependencies, and tools          | `docs/engineering/stack.md`                                                       |
| Implemented public interfaces                           | `docs/engineering/api.md`                                                         |
| Test locations and tooling references                   | `docs/engineering/testing.md`                                                     |
| Product and implementation scope                        | Active task and Execution Task Boundary                                           |
| Functional and technical behavior                       | Selected requirements baseline (SRS or SFR/SNFR/SBA), SDS, CAS, CIS, CSS, and STS |

Do not use `.adc/config.yaml` or another legacy project configuration as a technical source
of truth. If the engineering documents do not state a required path, language, framework,
or boundary, stop and report the missing or ambiguous context.

## 4. Preconditions

- The task and Execution Task Boundary exist and are not stale or superseded.
- Required engineering documents exist and contain verified context for this task.
- Exactly one complete requirements baseline exists: SRS, or SFR + SNFR + SBA.
- Required downstream specifications and source-code rules exist.
- Any required source path is explicitly resolvable from the task, Boundary, or
  `docs/engineering/architecture.md`.
- Placeholder or `Pending implementation` content is not used as an implementation decision.

## 5. Execution Steps

1. Read the repository bootstrap files, active Objective, task, Boundary, selected requirements
   baseline, downstream specifications, and
   all applicable engineering documents.
2. Resolve source paths, language, framework, module boundaries, interface constraints, and
   repository conventions from the engineering context and task.
3. Reject missing, placeholder, stale, or conflicting technical context.
4. Inspect existing source and map affected modules to the relevant specification Trace IDs.
5. Generate or modify only the source files within the Execution Task Boundary.
6. Validate syntax, structure, API compatibility, engineering conventions, Trace IDs, and
   Boundary compliance.
7. Update the Boundary's Actual Scope only for files permitted by the task contract.
8. Return the changed files, validation result, Trace IDs, and unresolved issues to
   `/adc-execution task`.

## 6. Rules

- Never invent architecture, dependencies, paths, or framework choices.
- Never expand the active task or modify an upstream specification.
- Do not modify test code in this stage.
- Do not claim that tests pass; test execution belongs to `/adc-execution test`.
- Preserve traceability to Objective, the selected baseline route, downstream specifications,
  task, and Boundary.

## 7. Failure Handling

- Missing or ambiguous engineering context: stop with `blocked`.
- Boundary violation: stop and revert the out-of-scope change.
- Source generation or validation failure: return the failure context to the orchestrator.
- Test failure: defer to `/adc-execution test`; do not fix it in this stage.
