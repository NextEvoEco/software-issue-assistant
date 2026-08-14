---
meta:
  type: boundary
  id: "o02-t10-email-uniqueness"
  title: "Execution Task Boundary: Email Uniqueness (Global Scope) (T10)"
  target: "task"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  owner_role: "software-engineer"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  task: "docs/workflow/tasks/o02/t10-email-uniqueness.md"
  upstream: ["docs/specs/srs.md", "docs/specs/cas.md", "docs/specs/cis.md", "docs/specs/css.md"]
relations:
  depends_on: ["docs/workflow/boundaries/o02-t04-member-invitation.md", "docs/workflow/boundaries/o02-t09-scope-enforcement.md"]
  blocks: []
trace_ids:
  expected: ["BA-EMAIL-001", "STS-TC-E2E-005"]
---

# Execution Task Boundary: T10 — Email Uniqueness (Global Scope)

## Purpose

Control execution of global email uniqueness with database constraint.

## Scope

**In Scope**:
- Database unique constraint on users.email
- Repository.email_exists() method
- 409 Conflict error on duplicate email
- Global uniqueness (not organization-scoped)

**Out of Scope**:
- Email case-normalization
- Email alias handling

## Acceptance Criteria

| # | Criterion | Status |
| - | --------- | ------ |
| 1 | UNIQUE constraint on users.email in database | ☐ |
| 2 | Repository.email_exists() identifies duplicates | ☐ |
| 3 | 409 Conflict returned on duplicate invite | ☐ |
| 4 | Error message indicates email already in use | ☐ |
| 5 | Constraint enforced at database level | ☐ |
| 6 | E2E test STS-TC-E2E-005 email uniqueness error passes | ☐ |

## Expected Outputs

| Type | Path | Description |
| ---- | ---- | ----------- |
| Source | `app/models/user.py` | UNIQUE constraint on email |
| Source | `app/repositories/user_repository.py` | email_exists() method |
| Test | `tests/integration_test_email_uniqueness.py` | Integration test |
| Evidence | `docs/workflow/evidence/o02-t10-email-uniqueness.md` | Test results |

## Constraints

**Musts**:
- Unique constraint at database level (not application level)
- Global uniqueness across all organizations
- 409 Conflict response on duplicate

**Must Nots**:
- Never silently allow duplicate emails
- Never rely on application-level uniqueness

## Confirmation Status

**Status**: Draft (awaiting human confirmation)

Before execution:
- ✅ T04 complete (User model exists)
- ✅ T09 complete (scope enforcement in place)

---

**Boundary Created**: 2026-08-14
