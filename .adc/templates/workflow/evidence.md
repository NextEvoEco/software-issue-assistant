---
meta:
  type: evidence
  id: "{evidence-id}"
  title: "{Title}"
  track: "requirement | technical | general"
  status: "completed | partial | blocked"
  author: human user
  generate: AI Model
  owner_role: "quality-engineer"
  executed_by: "{AI tool name}"
  execution_date: "YYYY-MM-DD"
  execution_time: "{time range and duration}"
  created: "YYYY-MM-DD"
  updated: "YYYY-MM-DD"
refs:
  goal: "docs/formulation/goals/{goal-id}.md"
  objective: "docs/formulation/objectives/{objective-id}.md"
  requirements_baseline: "srs | role-split"
  task: "docs/workflow/tasks/o{NN}/t{NN}-{slug}.md"
  execution_boundary: "docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md"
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
  primary: "{primary task path or source summary}"
  related:
    - "{optional related artifact path, document path, URL, or note}"
relations:
  supersedes: []
  superseded_by: null
---

# Evidence: {Title}

---

## 1. Summary

> One paragraph: what was built, what was verified, what is the state of the deliverables.

{Summary}

---

## 2. Files Changed

| File     | Change Type                  | Description    |
| -------- | ---------------------------- | -------------- |
| `{path}` | created / modified / deleted | {what changed} |
| `{path}` | created / modified / deleted | {what changed} |

---

## 3. Behavior Added

> What the system can now do that it could not do before.

* {Behavior 1}
* {Behavior 2}

---

## 4. Test Results

### Acceptance Criteria Verification

| Criterion                  | Result             | Notes    |
| -------------------------- | ------------------ | -------- |
| {Criterion from task file} | PASS / FAIL / SKIP | {detail} |
| {Criterion from task file} | PASS / FAIL / SKIP | {detail} |

### Test Output

```
{Paste test run output, CLI output, or screenshot description}
```

### UI Design Verification

> Required for UI-related tasks. Record the design files checked, states exercised, viewport or responsive checks, accessibility checks, and any deviations.

| Design Reference    | State / Check                                         | Result             | Evidence / Notes            |
| ------------------- | ----------------------------------------------------- | ------------------ | --------------------------- |
| {`docs/design/...`} | {screen, state, interaction, viewport, or a11y check} | PASS / FAIL / SKIP | {screenshot path or detail} |

---

## 5. Known Limitations

> Anything that was not fully completed, edge cases not handled, or known issues introduced.

* {Limitation 1}
* {Limitation 2 - or "None" if complete}

---

## 6. Next Suggested Task

> What should be executed next, and any context the next session should be aware of.

**Next task:** `{task ID and title}`
**Context:** {Any state the next executor should know that is not obvious from the code}
