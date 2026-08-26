---
id: "generate-test-code"
title: "Generate Test Code Stage"
category: "generate"
version: "5.0"
ai_role: "test-analyst"
depends_on:
  - "README.md"
  - "docs/engineering/README.md"
  - "docs/engineering/architecture.md"
  - "docs/engineering/stack.md"
  - "docs/engineering/api.md"
  - "docs/engineering/testing.md"
  - ".adc/roles/test-analyst.md"
  - ".adc/rules/base.md"
  - ".adc/rules/test-code.md"
  - "docs/workflow/tasks/o{NN}/t{NN}-{slug}.md"
  - "docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md"
  - "docs/specs/srs.md OR docs/specs/sfr.md + docs/specs/snfr.md + docs/specs/sba.md"
  - "docs/specs/sds.md"
  - "docs/specs/sts.md"
  - "docs/specs/cas.md"
  - "docs/specs/cis.md"
  - "docs/specs/css.md"
outputs:
  - path: "test paths defined by docs/engineering/testing.md and the active task"
    description: "Generated test code and fixtures"
  - path: "test generation validation result"
    description: "Returned to the task execution orchestrator"
---

# Generate Test Code Stage

## 1. Purpose

Generate executable test code for one active implementation task. Test levels, test commands,
fixtures, test locations, framework conventions, retry policy, and CI expectations come from
`docs/engineering/testing.md`, while component boundaries and interfaces come from the other
engineering documents and the applicable specifications.

This stage does not generate source code, execute tests, modify specifications, or create the
task evidence record.

## 2. Command

```text
/adc-generate test --task <task-path> [--file <path>] [--prompt <text>]
```

## 3. Inputs And Authority

| Concern                                                           | Authoritative input                               |
| ----------------------------------------------------------------- | ------------------------------------------------- |
| Project identity                                                  | `README.md`                                       |
| Engineering context status                                        | `docs/engineering/README.md`                      |
| Components and observable boundaries                              | `docs/engineering/architecture.md`                |
| Languages, frameworks, and dependencies                           | `docs/engineering/stack.md`                       |
| API and interface behavior                                        | `docs/engineering/api.md`                         |
| Test levels, locations, commands, fixtures, retries, and CI gates | `docs/engineering/testing.md`                     |
| Acceptance and test cases                                         | Active task, Boundary, selected baseline, and STS |
| Architecture and implementation references                        | SDS, CAS, CIS, CSS, and engineering documents     |

Do not use `.adc/config.yaml`, hardcoded test hierarchies, or legacy mock configuration as a
technical source of truth. If `testing.md` does not define a required test level, location,
framework, command, or fixture rule, stop and report the missing context.

## 4. Preconditions

- The task and Execution Task Boundary exist and are not stale or superseded.
- Required engineering documents are complete enough to resolve the test contract.
- Exactly one complete requirements baseline exists: SRS, or SFR + SNFR + SBA.
- SDS, STS, CAS, CIS, and CSS exist when referenced by the task.
- Source locations and observable interfaces are resolvable from the task, Boundary,
  `architecture.md`, and `api.md`.
- Placeholder or `Pending implementation` content is not used as a test decision.

## 5. Execution Steps

1. Read the repository bootstrap files, active Objective, task, Boundary, specifications, and
   all applicable engineering documents.
2. Resolve the test framework, levels, locations, commands, fixtures, retry policy, and CI
   expectations from `docs/engineering/testing.md`.
3. Resolve component and interface references from `architecture.md`, `api.md`, `stack.md`,
   and the applicable specifications.
4. Reject missing, placeholder, stale, or conflicting test context.
5. Inspect existing tests and map them to STS Trace IDs and task acceptance criteria.
6. Generate or modify only the test files and fixtures within the Execution Task Boundary.
7. Validate test syntax, framework conventions, fixture isolation, Trace ID correspondence,
   and Boundary compliance.
8. Return changed files, test inventory, validation result, and unresolved issues to
   `/adc-execution task`.

## 6. Rules

- Never invent test levels, commands, fixtures, framework behavior, or coverage gates.
- Never modify production source code in this stage.
- Never modify STS or other specifications to make generated tests fit.
- Preserve one-to-one traceability between applicable STS cases and executable tests.
- Test execution belongs to `/adc-execution test`.
