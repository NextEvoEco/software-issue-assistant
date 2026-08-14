---
meta:
  id: "o02-t01-authentication-middleware"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Authentication Middleware & Token Service"
  status: "draft"
  owner_role: "software-engineer"
  created: "2026-08-13"
  updated: "2026-08-13"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t01-authentication-middleware.md"
  specifications:
    srs:
      - "docs/specs/srs.md"
    cas:
      - "docs/specs/cas.md"
    cis:
      - "docs/specs/cis.md"
    css:
      - "docs/specs/css.md"
    sts:
      - "docs/specs/sts.md"
  trace_ids:
    requirements:
      - "FR-AUTH-001"
      - "NFR-SEC-002"
    architecture:
      - "CAS-MODULE-BE-001"
      - "CAS-CONSTRAINT-007"
    implementation:
      - "CIS-DECISION-AUTH-001"
      - "CIS-DECISION-AUTH-002"
    test:
      - "STS-TC-UNIT-003"
---

# Task: Authentication Middleware & Token Service (T01)

> **Purpose**: Establish core authentication infrastructure for all subsequent flows
> **Complexity**: Medium | **Effort**: 3-4 days
> **Blocks**: T02, T03, T07

---

## 1. Task Description

Build FastAPI authentication middleware and token service to manage user authentication, token creation/validation, and authenticated context for all API requests.

### 1.1 Functional Scope

**In Scope**:
- Token creation with expiry time (1 hour access token)
- Token validation and signature verification
- Authentication middleware to extract and verify tokens
- Authenticated user context (user_id, organization_id, role)
- Password hashing with bcrypt
- Token signing with HS256 or RS256

**Out of Scope**:
- Session storage (decide in T01, implement in T02+)
- OAuth/external authentication
- Multi-factor authentication
- Token refresh implementation (defer to v2)

### 1.2 Non-Functional Requirements

| NFR                  | Implementation                                           |
| -------------------- | -------------------------------------------------------- |
| NFR-SEC-002 (Auth)   | Use bcrypt password hashing, min 8 chars with complexity |
| NFR-SEC-003 (RBAC)   | Context includes role (admin/member)                     |
| NFR-USA-001 (Errors) | Clear error messages (invalid token, expired token)      |

---

## 2. Inputs

| Source | Reference                                 | Usage                               |
| ------ | ----------------------------------------- | ----------------------------------- |
| CAS    | CAS-MODULE-BE-001 (FastAPI Route Layer)   | Route handler integration pattern   |
| CAS    | CAS-MODULE-BE-003 (AuthenticationService) | Service interface                   |
| CAS    | CAS-CONSTRAINT-007 (Server-side context)  | Context structure                   |
| CIS    | CIS-DECISION-AUTH-001                     | Token format choice (JWT vs opaque) |
| CIS    | CIS-DECISION-AUTH-002                     | Middleware pattern                  |
| CSS    | `middleware/auth_middleware.py`           | File organization                   |
| CSS    | `services/auth_service.py`                | Auth service module                 |
| CSS    | `utils/password_utils.py`                 | Password hashing utilities          |
| CSS    | `utils/token_utils.py`                    | Token generation/validation         |

---

## 3. Outputs

| Artifact | Path                                                          | Acceptance                                              |
| -------- | ------------------------------------------------------------- | ------------------------------------------------------- |
| Source   | `app/middleware/auth_middleware.py`                           | Middleware extracts token, validates, creates context   |
| Source   | `app/services/auth_service.py`                                | AuthenticationService class with login/validate methods |
| Source   | `app/utils/password_utils.py`                                 | PasswordService with hash/verify methods                |
| Source   | `app/utils/token_utils.py`                                    | Token generation and validation functions               |
| Source   | `app/models/auth.py`                                          | AuthToken, AuthenticatedUserContext models              |
| Test     | Unit tests in `tests/test_auth_middleware.py`                 | Token validation, expiry, missing token                 |
| Evidence | `docs/workflow/evidence/o02-t01-authentication-middleware.md` | Test results, coverage report                           |

---

## 4. Acceptance Criteria

### Primary Acceptance

1. ✅ **Token Creation**: `AuthService.login(email, password)` returns valid token with user_id, organization_id, role
2. ✅ **Token Validation**: `AuthService.validate_token(token)` verifies signature and expiry, returns AuthenticatedUserContext or raises exception
3. ✅ **Middleware Integration**: Middleware extracts token from Authorization header, validates, attaches context to request
4. ✅ **Error Handling**: Missing token returns 401, invalid/expired token returns 401, with clear error message
5. ✅ **Password Hashing**: `PasswordService.hash_password()` uses bcrypt, `verify_password()` correctly verifies

### Test Coverage

- ✅ Unit test: Valid token creation and verification (STS-TC-UNIT-003)
- ✅ Unit test: Token expiry detection
- ✅ Unit test: Invalid token rejection
- ✅ Unit test: Missing token rejection
- ✅ Unit test: Password hash/verify correct and incorrect

---

## 5. Test Plan

### Unit Tests (5 tests)

```python
# tests/test_auth_middleware.py

test_token_creation():
  # Arrange: user credentials
  # Act: login(email, password)
  # Assert: token created, not empty, contains user_id

test_token_validation():
  # Arrange: valid token
  # Act: validate_token(token)
  # Assert: context.user_id and context.organization_id returned

test_token_expiry():
  # Arrange: token expired past expiry_at
  # Act: validate_token(token)
  # Assert: raises TokenExpiredException

test_invalid_token():
  # Arrange: tampered token (modified signature)
  # Act: validate_token(token)
  # Assert: raises InvalidTokenException

test_password_hash():
  # Arrange: plain password
  # Act: hash_password() and verify_password()
  # Assert: hash returns hash, verify returns True for correct password, False for wrong
```

---

## 6. Constraints

**Musts**:
- Token must expire in 1 hour (3600 seconds)
- Password must be hashed with bcrypt (cost factor ≥ 10)
- Token signature key must be stored securely (environment variable, not hardcoded)
- Middleware must execute before all route handlers
- Authenticated context must be available to all handlers

**Must Nots**:
- Never log or expose password hashes
- Never store plain-text passwords
- Never return token in error messages
- Never trust client-provided user_id or organization_id
- Never implement stateful sessions in this task (defer to T02+)

---

## 7. Dependency Checklist

- ✅ Python FastAPI framework available
- ✅ PyJWT or python-jose library for token signing
- ✅ bcrypt library for password hashing
- ✅ SQLite database configured
- ✅ Environment variables accessible

---

## 8. Definitions & Glossary

| Term                  | Definition                                                    |
| --------------------- | ------------------------------------------------------------- |
| Access Token          | JWT or opaque string representing authenticated user          |
| Expiry                | Token becomes invalid after this Unix timestamp               |
| Signature             | HMAC-SHA256 or RSA signature proving token authenticity       |
| Authenticated Context | Object containing user_id, organization_id, role for request  |
| bcrypt                | Password hashing algorithm with built-in salt and cost factor |

---

## 9. Implementation Guidance

### Step 1: Token Utilities (Day 1)

- Create `app/utils/token_utils.py` with `generate_token()` and `validate_token()`
- Use PyJWT with HS256, set expiry to current time + 3600s
- Read JWT_SECRET from environment variable

### Step 2: Password Utilities (Day 1)

- Create `app/utils/password_utils.py` with bcrypt-based `hash_password()` and `verify_password()`

### Step 3: Auth Service (Day 2)

- Create `app/services/auth_service.py` class
- `login(email, password)` queries user, verifies password, creates token
- `validate_token(token)` calls token_utils and returns AuthenticatedUserContext

### Step 4: Middleware (Day 2-3)

- Create `app/middleware/auth_middleware.py`
- Extract token from `Authorization: Bearer <token>` header
- Call `auth_service.validate_token()`
- Attach context to request object (e.g., `request.user`)
- Return 401 for missing/invalid tokens

### Step 5: Test & Verify (Day 3-4)

- Write 5 unit tests in `tests/test_auth_middleware.py`
- Verify middleware executes before handlers
- Record evidence in `docs/workflow/evidence/o02-t01-authentication-middleware.md`

---

## 10. Handoff Criteria

Before marking complete:
- ✅ All 5 unit tests pass
- ✅ Code coverage ≥90% for auth modules
- ✅ Middleware integration tested (mock handler)
- ✅ Error cases documented and tested
- ✅ Evidence file populated with test results

**Next Task Dependency**: T02 (Organization Application) can start once T01 complete

---

## 11. Notes

- Token format choice (JWT vs opaque): Decide based on CIS-DECISION-AUTH-001 clarification
- Session storage: T01 does not implement; T02+ will use database if opaque tokens chosen
- Refresh tokens: Defer to v2 (single access token per login for MVP)

---

**Task Created**: 2026-08-13  
**Estimated Duration**: 3-4 days  
**Execution Boundary**: docs/workflow/boundaries/o02-t01-authentication-middleware.md
