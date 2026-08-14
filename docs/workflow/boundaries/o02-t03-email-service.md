---
meta:
  type: boundary
  id: "o02-t03-email-service"
  title: "Execution Task Boundary: Email Service & Registration Tokens (T03)"
  target: "task"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  owner_role: "software-engineer"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  task: "docs/workflow/tasks/o02/t03-email-service.md"
  upstream: ["docs/specs/srs.md", "docs/specs/cas.md", "docs/specs/cis.md", "docs/specs/css.md"]
relations:
  depends_on: ["docs/workflow/boundaries/o02-t01-authentication-middleware.md", "docs/workflow/boundaries/o02-t02-organization-application.md"]
  blocks: ["docs/workflow/tasks/o02/t05-password-setup.md"]
trace_ids:
  expected: ["FR-REG-001", "FR-REG-002", "STS-TC-INT-003"]
---

# Execution Task Boundary: T03 — Email Service & Registration Tokens

## Purpose

Control execution of email service and registration token lifecycle implementation.

## Scope

**In Scope**:
- RegistrationToken model and database table
- Token generation (cryptographically secure 32+ char)
- 7-day expiry calculation and enforcement
- Email service integration (mock/SMTP/SendGrid)
- Token invalidation on resend

**Out of Scope**:
- Email template design
- Email delivery tracking
- Retry logic for email failures

## Acceptance Criteria

| # | Criterion | Status |
| - | --------- | ------ |
| 1 | RegistrationToken model created with correct schema | ☐ |
| 2 | Token generated cryptographically secure (32+ chars) | ☐ |
| 3 | 7-day expiry calculated and validated | ☐ |
| 4 | Email sent with registration link containing token | ☐ |
| 5 | Old tokens invalidated on resend | ☐ |
| 6 | Integration test STS-TC-INT-003 passes | ☐ |

## Expected Outputs

| Type | Path | Description |
| ---- | ---- | ----------- |
| Source | `app/models/registration_token.py` | SQLAlchemy RegistrationToken model |
| Source | `app/repositories/registration_token_repository.py` | RegistrationTokenRepository CRUD |
| Source | `app/services/email_service.py` | Email service (mock/SMTP/SendGrid) |
| Source | `app/utils/email_utils.py` | Email utility functions |
| Test | `tests/integration_test_email_service.py` | Integration test |
| Evidence | `docs/workflow/evidence/o02-t03-email-service.md` | Test results |

## Constraints

**Musts**:
- Token generation uses secure random (not predictable)
- Expiry set to exactly 7 days from creation
- Old tokens invalidated on resend (no duplicate active tokens per user)

**Must Nots**:
- Never store password in RegistrationToken
- Never send plaintext token via logging

## Confirmation Status

**Status**: Draft (awaiting human confirmation)

Before execution:
- ✅ T01, T02 complete (dependencies met)
- ✅ Task description clear
- ✅ Email service decision made (mock/SMTP/SendGrid)

---

**Boundary Created**: 2026-08-14
