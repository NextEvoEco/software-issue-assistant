# API Reference

**Status:** Complete public REST API with three major subsystems: file upload, conversational chat, and knowledge feedback.

---

## Overview

The Software Issue Assistant exposes a REST API for document ingestion, conversational search, and structured feedback collection. All endpoints authenticate via owner scope (per-user data isolation).

---

## Base URL & Versioning

| Environment | Base URL                                           |
| ----------- | -------------------------------------------------- |
| Local       | `http://localhost:8000/api`                        |
| Production  | `https://api.software-issue-assistant.example/api` |

**Versioning scheme:** None currently; breaking changes will be announced in CHANGELOG.md.

---

## Authentication

All endpoints require owner authentication. Backend does not persist personal conversation history.

---

## Error Handling Conventions

Errors return JSON with `detail` field describing the issue. Not yet fully standardized across all endpoints.

---

## Rate Limiting

None currently enforced.

---

## File Upload API

Document ingestion with asynchronous processing through parsing, indexing, and ready states.

### `POST /api/files`

Upload one or more documents for indexing.

**Request:** Multipart form with `files` field

- Max files per request: **5**
- Max file size: **20 MB each**

**Response `200`:**

```json
{
  "uploadId": "string",
  "files": [
    {
      "id": "string",
      "fileName": "string",
      "status": "upload"
    }
  ]
}
```

---

### `GET /api/files`

Paginated list of uploaded documents.

**Query parameters:**

| Parameter      | Type     | Description                          |
| -------------- | -------- | ------------------------------------ |
| `search`       | string   | Search file name or metadata         |
| `fileType`     | string   | Filter by file type (pdf, txt, etc.) |
| `documentType` | string   | Filter by document category          |
| `startDate`    | ISO 8601 | Filter by upload date (start)        |
| `endDate`      | ISO 8601 | Filter by upload date (end)          |

**Response `200`:**

```json
{
  "files": [
    {
      "id": "string",
      "fileName": "string",
      "status": "ready",
      "uploadedAt": "ISO 8601",
      "segmentCount": 42
    }
  ],
  "total": 123,
  "page": 1
}
```

---

### `GET /api/files/{id}/status`

Server-Sent Events stream for real-time processing status.

**Response:** SSE stream with events:

```
event: status
data: {"stage": "parsing", "progress": 45}

event: status
data: {"stage": "indexing", "progress": 90}

event: status
data: {"stage": "ready"}
```

**Processing stages:** `upload` → `parsing` → `indexing` → `ready` or `error`

---

### `GET /api/files/{id}/segments`

Software Issue segments extracted and indexed from a ready file.

**Response `200`:**

```json
{
  "fileId": "string",
  "segments": [
    {
      "id": "string",
      "text": "...",
      "offset": 0,
      "embedding": null
    }
  ]
}
```

---

## Issue Trace Conversation API

Conversational chat endpoint with retrieval-augmented answers and optional streaming.

### `POST /api/chat`

Query the indexed knowledge base conversationally.

**Request:**

```json
{
  "query": "string",
  "messages": [
    { "role": "user|assistant", "content": "string" }
  ],
  "conversationId": "optional string"
}
```

**Response types:**

- `clarifying` — Targeted follow-up questions when problem context is incomplete
- `Software Issue Assistant` — Grounded Trace tree answer (may include `lowConfidence: true`)
- `no_results` — No owner-scoped indexed evidence matched

**Response `200`:**

```json
{
  "conversationId": "string",
  "type": "Software Issue Assistant",
  "content": "Based on the trace tree...",
  "citation": { "fileId": "...", "segmentId": "..." },
  "confidence": 0.85,
  "similarity": 0.92,
  "answerId": "optional string"
}
```

---

### `POST /api/chat?stream=true`

Streaming chat with Server-Sent Events.

**Response:** SSE event stream

```
event: status
data: {"stage": "searching"}

event: result
data: {"type": "Software Issue Assistant", "content": "..."}

event: done
data: {}
```

**SSE event types:** `status`, `result`, `error`, `cancelled`, `done`

---

### Guarantees

- Backend does not persist personal conversation history
- Every non-empty Trace claim includes citation, confidence, and similarity
- Supported answers include optional `answerId` for feedback/issue APIs
- Clarifying and `no_results` responses are **not** eligible for rating/assessment/issue creation

---

## Knowledge Feedback API

Rating, AI self-assessment, and structured issue creation for supported chat answers.

**Eligibility:** Only answers with type `Software Issue Assistant` and a provided `answerId`.

---

### Rating

`POST /api/answers/{answerId}/rating`

Submit user feedback and tags for an answer.

**Request:**

```json
{
  "rating": 8,
  "tags": ["incomplete", "missing_evidence"],
  "comment": "optional, max 500 chars",
  "idempotencyKey": "optional"
}
```

**Rules:**

- Rating integer **1–10** required
- Tags limited to: `incomplete`, `inaccurate`, `irrelevant`, `missing_evidence`, `unclear`, `other`
- One feedback row per `(owner, answer)`; idempotent retries reuse the same row
- Assessment enqueues only after feedback commit; enqueue failures do not roll back feedback

**Response `200`:**

```json
{
  "answerId": "string",
  "rating": 8,
  "tags": ["incomplete", "missing_evidence"],
  "comment": "optional",
  "createdAt": "ISO 8601",
  "assessmentStatus": "pending"
}
```

---

### `GET /api/answers/{answerId}/rating`

Retrieve saved feedback and nested assessment status/result.

**Response `200`:**

```json
{
  "rating": 8,
  "tags": ["incomplete"],
  "comment": "string",
  "assessment": {
    "status": "success",
    "scores": {
      "overall": 0.65,
      "relevance": 0.80,
      "accuracy": 0.60,
      "completeness": 0.50,
      "traceability": 0.75,
      "actionability": 0.70
    },
    "notes": "string"
  }
}
```

---

### Assessment

`GET /api/answers/{answerId}/assessment`

Retrieve AI self-assessment result.

**Assessment statuses:** `pending` → `running` → `success` | `failure`

**Scores (0.0–1.0):** `overall`, `relevance`, `accuracy`, `completeness`, `traceability`, `actionability`, plus short `notes`.

**Note:** Scores are audit signals only and never change retrieval. Failures never mutate user rating/tags/comment.

---

### `POST /api/answers/{answerId}/assessment/retry`

Requeue a failed assessment.

**Response `200`:**

```json
{
  "status": "pending"
}
```

---

### Structured Issues

`GET /api/answers/{answerId}/issue-preview`

Preview the metadata and fields that would be created as a new issue.

**Response `200`:**

```json
{
  "title": "string",
  "type": "bug|feature|task",
  "severity": "critical|high|medium|low",
  "fields": {
    "problem_description": "...",
    "solution": "...",
    "affected_component": "..."
  },
  "source": {
    "answerId": "string",
    "conversationId": "string",
    "query": "string"
  },
  "evidence": [
    {
      "fileId": "string",
      "segmentId": "string",
      "text": "..."
    }
  ]
}
```

---

### `POST /api/answers/{answerId}/issues`

Create a structured issue linked to this answer.

**Request:**

```json
{
  "title": "Login fails after upgrade",
  "type": "bug",
  "severity": "high",
  "status": "open",
  "fields": {
    "problem_description": "...",
    "solution": "..."
  },
  "idempotencyKey": "optional"
}
```

**Response `201`:**

```json
{
  "issueId": "ISS-#####",
  "title": "string",
  "type": "bug",
  "status": "open",
  "createdAt": "ISO 8601",
  "source": {
    "answerId": "string",
    "evidence": [...]
  }
}
```

**Guarantees:**

- Returns a stable public ID (`ISS-#####`)
- Source and evidence links taken from server-side answer snapshot; clients cannot forge ownership or evidence references
- Creating an issue does not modify the original answer, segments, or vector index
- Idempotent; retries with same key return the same issue

---

## Local Validation

### Backend

```bash
cd src/backend

# File Upload
pytest

# Conversation
python scripts/validate_conversation_local.py

# Knowledge Feedback (Feedback, Assessment, Issues)
pytest tests/integration/test_feedback_api.py \
       tests/integration/test_issue_api.py \
       tests/integration/test_knowledge_feedback_e2e.py \
       tests/unit/test_assessment_worker.py -q
```

### Frontend

```bash
cd src/frontend
npm test -- feedback rating NewIssue knowledge-feedback
npm run type-check
npm run build
```

---

## Changelog / Versioning Policy

Breaking changes will be announced in CHANGELOG.md once versioning policy is formally adopted.
