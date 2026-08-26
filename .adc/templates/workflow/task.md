---
meta:
  type: task
  id: "{task-id}"
  title: "{Title}"
  track: "requirement | technical | general"
  status: "pending | in_progress | completed | blocked | superseded"
  complexity: "S | M | L"
  estimated_duration: "{duration}"
  source: "{source-kind}"
  author: human user
  generate: AI Model
  created: "YYYY-MM-DD"
  updated: "YYYY-MM-DD"
  owner_role: "{role-name}"
refs:
  goal: "docs/formulation/goals/{goal-id}.md"
  objective: "docs/formulation/objectives/{objective-id}.md"
  requirements_baseline: "srs | role-split"
  specifications:
    - "docs/specs/srs.md"
    - "docs/specs/sfr.md"
    - "docs/specs/snfr.md"
    - "docs/specs/sba.md"
    - "docs/specs/sds.md"
    - "docs/specs/sts.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
  execution_boundary: "docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md"
  evidence: "docs/workflow/evidence/o{NN}-t{NN}-{slug}.md"
  primary: "{primary source path or text summary}"
  related:
    - "{optional related artifact path, document path, URL, or note}"
relations:
  depends_on: []
  supersedes: []
  superseded_by: null
---

# Task: {Title}

> This is an Implementation Task. Its Execution Task Boundary is separate from all
> specification Boundaries under `docs/workflow/boundaries/`.

> For technical-track tasks, see `.adc/skills/interview/engineering.md`.

---

## 1. Purpose

> What does this task accomplish within the objective?

{One paragraph. Describe what will exist after this task completes that did not exist before.}

---

## 2. Boundary

### In Scope

* {What this task must implement}
* {What this task must implement}

### Out of Scope

* {What this task must NOT implement, even if tempting}
* {Features that belong to other tasks}

---

## 3. Must / Must Not

### Must

* {Hard requirement 1}
* {Hard requirement 2}

### Must Not

* {Hard prohibition 1 - safety, scope, or quality constraint}
* {Hard prohibition 2}

---

## 4. Inputs

| Artifact                                 | Source                                  |
| ---------------------------------------- | --------------------------------------- |
| {Config file / prior task output / data} | {path or task ID}                       |
| {UI design spec or screen reference}     | {`docs/design/...` or "not applicable"} |

---

## 5. Outputs

| Artifact                | Path                                             |
| ----------------------- | ------------------------------------------------ |
| {Source file or report} | {path}                                           |
| {Test file}             | {path}                                           |
| Execution Task Boundary | `docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md` |
| Evidence                | `docs/workflow/evidence/o{NN}-t{NN}-{slug}.md`   |

---

## 6. Acceptance Criteria

> These criteria must all pass before the task is marked complete.

* [ ] {Specific, testable criterion - not vague}
* [ ] {Specific, testable criterion}
* [ ] {Specific, testable criterion}
* [ ] {For UI tasks: required visual states and interactions match the referenced design}

---

## 7. Test Plan

> How to verify the acceptance criteria.

```
{Command to run, or manual steps to verify}
```

---

## 8. Notes

> Implementation hints, known risks, or links to relevant docs.

{Optional. Leave blank if none.}
