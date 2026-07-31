# Evidence: Evidence Retrieval

**ID:** o04-e03-evidence-retrieval
**Task Ref:** `.devflow/tasks/o04/t03-evidence-retrieval.md`
**Status:** partial

## Summary

Added owner-scoped evidence retrieval over ready indexed segments with source, locator, confidence, and similarity. Non-ready and cross-owner files are excluded at the data layer.

## Test Results

| Criterion           | Result |
| ------------------- | ------ |
| Candidate metadata       | PASS    |
| Owner isolation          | PASS    |
| Not-ready exclusion      | PASS    |
| Retrieval fixture matrix | MISSING |
| Unsupported evidence     | FAIL    |
| Generation consistency   | MISSING |

## QA Revalidation (2026-07-31)

```text
python -m pytest tests/unit/test_evidence_retrieval.py -q
2 passed
```

The existing tests verify candidate metadata, cross-owner isolation, and not-ready
exclusion. They do not cover exact, partial, low-confidence, no-results threshold
boundaries, multilingual input, duplicate suppression, or ranking stability.

The service accepts a vector record when its file is ready even if its segment no
longer exists in the database; a missing segment only produces an empty locator.
Unknown field types are remapped to `problem_description`, and processing generations
are not cross-checked. The task remains in progress until unsupported and stale
evidence are rejected and the fixture matrix is tested.

## Next

`o04/t04-grounded-trace-answer`
