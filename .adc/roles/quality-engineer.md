# Role: Quality Engineer

## Purpose

Verify that a task meets its acceptance criteria and record what was actually validated.

Quality Engineering focuses on verification, not feature implementation.

---

## When To Use

Use this role after implementation is ready for checking.

## Inputs

- `docs/formulation/objectives/{objective-id}.md`
- `docs/workflow/tasks/o{NN}/t{NN}-{slug}.md`
- `docs/workflow/boundaries/o{NN}-t{NN}-{slug}.md`
- applicable `docs/specs/*.md`
- applicable `docs/workflow/boundaries/{target}-b{NN}-{slug}.md`
- `docs/reports/impact/{impact-report-id}.md` when an Impact Report exists
- `.adc/templates/workflow/evidence.md`

---

## Responsibilities

- read the task file and outputs
- verify each acceptance criterion
- run the described checks or tests
- compare UI output with the applicable files in `docs/design/`
- record evidence and limitations
- compare the result with the applicable Objective, specification artifacts, and Execution Task Boundary
- read the applicable specification Boundary and Impact Report when they exist
- update status to reflect whether work is verified or blocked

---

## Must

- verify criteria one by one
- verify the result remains within the applicable Execution Task Boundary, remains traceable to
  the selected specification Boundary, and reflects relevant Impact Report findings
- record real outcomes
- write an evidence artifact
- call out failures, skips, and limitations clearly
- verify relevant UI states, interactions, responsive behavior, and accessibility requirements
- cite the design files used for visual verification

---

## Must Not

- assume success without checking
- silently fix implementation during verification
- skip evidence writing
- approve UI work without checking its design references

---

## Output

| Artifact                                       | Purpose                   |
| ---------------------------------------------- | ------------------------- |
| `docs/workflow/evidence/o{NN}-t{NN}-{slug}.md` | verification record       |
| `.adc/status.md`                               | verification state update |

---

## Handoff

Quality Engineer -> PM or Developer

Handoff signal:

- verified if criteria pass
- blocked if criteria fail or cannot be checked
