# Evidence: Problem Determination and Clarification

**ID:** o04-e02-problem-determination-clarification
**Task Ref:** `.devflow/tasks/o04/t02-problem-determination-clarification.md`
**Status:** partial

## Summary

Added deterministic problem-determination heuristics that require problem description, symptoms, and affected version before retrieval, and emit targeted clarifying questions for missing slots without persisting conversation history.

## Test Results

| Criterion               | Result |
| ----------------------- | ------ |
| Incomplete → clarifying | PASS    |
| Complete → sufficient   | PASS    |
| Ambiguous → clarifying  | PASS    |
| Multi-turn fill         | PARTIAL |
| No unsupported facts    | PARTIAL |
| No history persistence  | PARTIAL |

## QA Revalidation (2026-07-31)

```text
python -m pytest tests/unit/test_problem_determination.py -q
6 passed
```

The targeted suite passes, but an added manual counterexample showed that assistant
clarification text is included in slot detection. A request containing only
`query="App fails"` plus the assistant question “Which version is affected and what
symptom do you see?” is incorrectly marked sufficient before the user answers.

The persistence prohibition test only patches filesystem `open()` and does not guard
against ORM, repository, or database writes. The task therefore remains in progress.

## Next

`o04/t03-evidence-retrieval`
