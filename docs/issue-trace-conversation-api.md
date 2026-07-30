# Issue Trace Conversation API

## Endpoint

`POST /api/chat`

Request:

```json
{
  "query": "string",
  "messages": [{ "role": "user|assistant", "content": "string" }],
  "conversationId": "optional client session id"
}
```

Response types:

- `clarifying` — targeted follow-up questions when problem context is incomplete
- `Software Issue Assistant` — grounded Trace tree answer (`lowConfidence` may be true)
- `no_results` — no owner-scoped indexed evidence matched

Streaming:

`POST /api/chat?stream=true` returns SSE events: `status`, `result`, `error`, `cancelled`, `done`.

## Guarantees

- Backend does not persist personal conversation history
- Every non-empty Trace claim includes citation, confidence, and similarity
- Supported answers may include `answerId` for g05 feedback/issue APIs
- Rating, AI self-assessment, and New Issue payloads remain on dedicated
  `/api/answers/...` endpoints (see `docs/knowledge-feedback-api.md`)

## Local validation

```bash
cd src/backend
pytest
python scripts/validate_conversation_local.py

cd src/frontend
npm test
npm run build
```
