---
meta:
  id: "o02-t03-email-service"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Email Service & Registration Tokens"
  status: "draft"
  owner_role: "software-engineer"
  created: "2026-08-14"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t03-email-service.md"
  specifications:
    srs: ["docs/specs/srs.md"]
    cas: ["docs/specs/cas.md"]
    cis: ["docs/specs/cis.md"]
    css: ["docs/specs/css.md"]
  trace_ids:
    requirements: ["FR-REG-001", "FR-REG-002"]
    test: ["STS-TC-INT-003"]
---

# Task: Email Service & Registration Tokens (T03)

**Purpose**: Implement email service and registration token lifecycle  
**Effort**: 2-3 days | **Depends on**: T01, T02 | **Blocks**: T05

## Functional Scope

**In Scope**:
- RegistrationToken model with 7-day expiry
- Token generation (cryptographically secure 32+ char)
- Email service integration (mock/SMTP/SendGrid)
- Token invalidation on resend
- RegistrationTokenRepository with query methods

**Out of Scope**:
- Email template design beyond plain text
- Email delivery tracking
- Retry logic for email failures

## Acceptance Criteria

1. ✅ RegistrationToken model created with correct schema (token, user_id, expires_at)
2. ✅ Token generated with cryptographically secure random string (32+ chars)
3. ✅ 7-day expiry calculated and stored correctly
4. ✅ Email sent with registration link containing token
5. ✅ Old tokens invalidated when resend requested
6. ✅ Integration test STS-TC-INT-003 passes

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Source | `app/models/registration_token.py` | RegistrationToken SQLAlchemy model |
| Source | `app/repositories/registration_token_repository.py` | RegistrationTokenRepository CRUD |
| Source | `app/services/email_service.py` | EmailService (mock/SMTP/SendGrid) |
| Source | `app/utils/email_utils.py` | Email utility functions |
| Test | `tests/integration_test_email_service.py` | Integration test for email service |
| Evidence | `docs/workflow/evidence/o02-t03-email-service.md` | Test results |

## Dependencies

- T01 must be complete (auth framework)
- T02 must be complete (organization and user models)
- Email service decision made (mock/SMTP/SendGrid)

**Blocks**: T05, T06 depend on this

---

**Created**: 2026-08-14 | **Boundary**: docs/workflow/boundaries/o02-t03-email-service.md
