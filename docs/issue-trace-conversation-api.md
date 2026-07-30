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
- Rating, AI self-assessment, feedback, and New Issue fields are out of scope (g05)

## Local validation

```bash
cd src/backend
pytest
python scripts/validate_conversation_local.py

cd src/frontend
npm test
npm run build
```
