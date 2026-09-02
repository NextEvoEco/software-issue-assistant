# API Reference

> **Language:** en
> **Status:** Target API contract (pre-implementation). No endpoints are implemented yet. This
> document defines the **shared** contract that `t01` establishes — authentication scheme, response
> envelope, and error format — plus the planned endpoint groups each feature task fills in. Concrete
> paths, request/response schemas, and examples are `Pending implementation` and are recorded here
> as each feature task lands. Grounded in `FR-API-001`, `CAS-INT-001`, `SDS-INT-001`, `SDS-ERR-001`.

---

## Status

Implemented API surface: **none yet**. Shared contract (auth binding, response envelope, error
model) is established by `t01-backend-app-skeleton`; feature endpoints are added by tasks
`t04`–`t20`.

---

## Authentication

JWT bearer sessions (`FR-AUTH-003`). Clients obtain a token from the login endpoint (`t04`) and
send it as `Authorization: Bearer <token>` on protected requests. Tokens carry an explicit
expiration; expired or missing tokens yield `401`. Authorization (single role `admin`/`user`) is
enforced server-side on every protected operation (`NFR-SEC-001`, `CAS-CON-003`); insufficient role
yields `403`. No Redis session store — sessions are stateless.

---

## Base URLs

### local (self-hosted)

- **Base URL:** `http://localhost:8000` (default; configurable) — `Pending implementation` (`t01`)
- **Source:** backend settings / `.env` (`t01`)

---

## Versioning

Planned: a single unversioned local API for the baseline, optionally under an `/api` prefix.
Concrete prefix and any versioning scheme are a `t01` decision (`Pending implementation`). Breaking
changes will be noted in the backend changelog once the API exists.

---

## Endpoints

> No endpoint is implemented yet. The groups below are the planned surface; each feature task
> defines concrete paths, parameters, and schemas within the shared envelope and records them here.

| Group                     | Owning task | Purpose                                         |
| ------------------------- | ----------- | ----------------------------------------------- |
| Auth / session            | `t04`       | login, logout, session validation               |
| Authorization / forbidden | `t05`       | protected-route checks, 403 semantics           |
| Audit                     | `t06`       | admin-only audit log read                       |
| SMTP settings             | `t07`       | configure + test SMTP                           |
| Accounts                  | `t08`       | list/search/create/manage/status/unlock/reset   |
| LLM configuration         | `t09`       | admin provider/model config, model lists        |
| LLM connection            | `t10`       | test connection, runtime state, blocking status |
| Personal settings         | `t11`       | current-user profile + preferences              |
| Files                     | `t12`–`t14` | upload, queue, list/detail, soft delete         |
| Search                    | `t15`–`t17` | consultation, clarification, retrieval, answer  |
| Feedback                  | `t18`–`t20` | rating, self-evaluation, history, New Issue     |

### Template for each implemented endpoint (fill on landing)

#### `{METHOD} {path}`

{One-sentence purpose.}

**Authentication:** {required | optional | none}

**Request Parameters / Body:** `Pending implementation`

**Success Response:** shared envelope (see Error Format section) with `data` populated.

**Error Responses:** `401` auth, `403` authorization, `422` validation, plus feature-specific
states (unsupported file, no results, low confidence, mail failure, LLM invalid/blocked).

---

## Error Format

The API returns a consistent response envelope (established in `t01`; final field names may be
adjusted at implementation and re-recorded here). Requests, responses, and error states never
include secret plaintext (`NFR-LLM-001`, `NFR-SEC-002`).

```json
{
  "ok": false,
  "error": {
    "code": "authorization_failed",
    "message": "Human-readable, localizable reason.",
    "details": null
  },
  "data": null
}
```

Planned error `code` values (aligned with `CAS-INT-001` / `SDS-ERR-001` / `NFR-REL-001`):

| `code`                     | Typical HTTP | Meaning                                          |
| -------------------------- | ------------ | ------------------------------------------------ |
| `authentication_failed`    | 401          | missing/invalid/expired session                  |
| `authorization_failed`     | 403          | role/ownership check failed                      |
| `validation_failed`        | 422          | request body/parameters invalid                  |
| `unsupported_file`         | 422          | format/size not accepted                         |
| `processing_failed`        | 500          | parsing/indexing/answer generation failed        |
| `no_results`               | 200          | retrieval found nothing (answer state)           |
| `low_confidence`           | 200          | answer below confidence threshold (answer state) |
| `mail_failed`              | 200          | SMTP delivery failed (logged, non-blocking)      |
| `llm_unconfigured_blocked` | 409          | no valid LLM configuration; workflow blocked     |

`no_results` and `low_confidence` are answer states surfaced with `200` and an `ok: true` envelope
whose `data` carries the state, not hard errors.

---

## Rate Limits

None currently planned for the self-hosted baseline. If added, retry/limit headers will be
documented here.

---

## Examples

> Real examples are added once endpoints exist. Illustrative shape (`Pending implementation`):

```bash
# Login (planned, t04) — obtain a JWT
curl -s -X POST http://localhost:8000/api/auth/login \
  -H 'Content-Type: application/json' \
  -d '{"email":"admin@example.com","password":"<password>"}'

# Authenticated request (planned) — send the token
curl -s http://localhost:8000/api/files \
  -H 'Authorization: Bearer <token>'
```
