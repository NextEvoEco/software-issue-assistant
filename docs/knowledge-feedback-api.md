# Knowledge Feedback API

Feedback, AI self-assessment, and structured issue creation for supported
`Software Issue Assistant` answers. Clarifying and `no_results` responses are
not eligible.

Supported chat answers include an optional `answerId` used by these endpoints.
Chat responses still exclude rating/assessment/issue payloads.

## Rating

`POST /api/answers/{answerId}/rating`

```json
{
  "rating": 8,
  "tags": ["incomplete", "missing_evidence"],
  "comment": "optional, max 500 chars",
  "idempotencyKey": "optional"
}
```

`GET /api/answers/{answerId}/rating` returns the saved feedback and nested
assessment status/result.

Rules:

- Rating integer 1–10 required
- Tags limited to: `incomplete`, `inaccurate`, `irrelevant`, `missing_evidence`, `unclear`, `other`
- One feedback row per `(owner, answer)`; idempotent retries reuse the same row
- Assessment is enqueued only after feedback commit; enqueue failures do not roll back feedback

## Assessment

`GET /api/answers/{answerId}/assessment`

`POST /api/answers/{answerId}/assessment/retry`

Statuses: `pending` → `running` → `success` | `failure`.

Scores (0.0–1.0): `overall`, `relevance`, `accuracy`, `completeness`,
`traceability`, `actionability`, plus short `notes`. Failures never mutate user
rating/tags/comment. Scores are audit signals only and never change retrieval.

## Structured issues

`GET /api/answers/{answerId}/issue-preview`

`POST /api/answers/{answerId}/issues`

```json
{
  "title": "Login fails after upgrade",
  "type": "bug",
  "severity": "high",
  "status": "open",
  "fields": { "problem_description": "...", "solution": "..." },
  "idempotencyKey": "optional"
}
```

Create returns a stable public id (`ISS-#####`). Source and evidence links are
taken from the server-side answer snapshot; clients cannot forge ownership or
evidence references. Creating an issue does not modify the original answer,
segments, or vector index.

## Local validation

```bash
cd src/backend
pytest tests/integration/test_feedback_api.py \
       tests/integration/test_issue_api.py \
       tests/integration/test_knowledge_feedback_e2e.py \
       tests/unit/test_assessment_worker.py -q

cd src/frontend
npm test -- feedback rating NewIssue knowledge-feedback
npm run type-check
```
