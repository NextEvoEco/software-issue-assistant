---
meta:
  type: boundary
  id: "o02-t05-password-setup"
  title: "Execution Task Boundary: Password Setup Flow (T05)"
  target: "task"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  owner_role: "software-engineer"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  task: "docs/workflow/tasks/o02/t05-password-setup.md"
  upstream: ["docs/specs/srs.md", "docs/specs/cas.md", "docs/specs/cis.md", "docs/specs/css.md"]
relations:
  depends_on: ["docs/workflow/boundaries/o02-t03-email-service.md", "docs/workflow/boundaries/o02-t04-member-invitation.md"]
  blocks: ["docs/workflow/tasks/o02/t06-member-operations.md"]
trace_ids:
  expected: ["FR-REG-003", "FR-USR-002", "STS-TC-INT-003"]
---

# Execution Task Boundary: T05 — Password Setup Flow

## Purpose

Control execution of registration token validation and password setting.

## Scope

**In Scope**:
- POST /auth/password-setup endpoint
- Token validation (exists, not expired, not used)
- Password hashing and verification
- User status transition: invited → active
- Error handling (expired token, already used)

**Out of Scope**:
- Password strength policy (frontend validation)
- Re-sending tokens (T06)

## Acceptance Criteria

| # | Criterion | Status |
| - | --------- | ------ |
| 1 | Token verified (exists, not expired, not used) | ☐ |
| 2 | Expired token returns 400 with clear error | ☐ |
| 3 | Already-used token returns 400 with error | ☐ |
| 4 | Password hashed and stored securely | ☐ |
| 5 | User status changes invited → active | ☐ |
| 6 | Integration test STS-TC-INT-003 passes | ☐ |

## Expected Outputs

| Type | Path | Description |
| ---- | ---- | ----------- |
| Source | `app/services/registration_service.py` | Registration business logic |
| Source | `app/routes/auth.py` | POST /auth/password-setup endpoint |
| Source | `app/schemas/auth.py` | PasswordSetup request schema |
| Test | `tests/integration_test_password_setup.py` | Integration test |
| Evidence | `docs/workflow/evidence/o02-t05-password-setup.md` | Test results |

## Constraints

**Musts**:
- Token must be marked as used after successful password setup
- Password hashing must use bcrypt
- Status transition must be atomic (both succeed or both fail)

**Must Nots**:
- Never allow reuse of token
- Never allow expired token to be used

## Confirmation Status

**Status**: Draft (awaiting human confirmation)

Before execution:
- ✅ T03, T04 complete (RegistrationToken and User models)
- ✅ Task description clear

---

**Boundary Created**: 2026-08-14
