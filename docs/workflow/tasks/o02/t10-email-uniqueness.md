---
meta:
  id: "o02-t10-email-uniqueness"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Email Uniqueness (Global Scope)"
  status: "draft"
  owner_role: "software-engineer"
  created: "2026-08-14"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t10-email-uniqueness.md"
  specifications:
    srs: ["docs/specs/srs.md"]
    cas: ["docs/specs/cas.md"]
    cis: ["docs/specs/cis.md"]
    css: ["docs/specs/css.md"]
  trace_ids:
    requirements: ["BA-EMAIL-001"]
    test: ["STS-TC-E2E-005"]
---

# Task: Email Uniqueness (Global Scope) (T10)

**Purpose**: Enforce global email uniqueness with database constraint  
**Effort**: 1-2 days | **Depends on**: T04, T09 | **Blocks**: None

## Functional Scope

**In Scope**:
- Database unique constraint on users.email
- Repository.email_exists() method implementation
- 409 Conflict error on duplicate email
- Global uniqueness enforced (not organization-scoped)

**Out of Scope**:
- Email case-normalization (defer to application)

## Acceptance Criteria

1. ✅ UNIQUE constraint added to users.email in database schema
2. ✅ Repository.email_exists() correctly identifies duplicates
3. ✅ 409 Conflict returned on duplicate invite attempt
4. ✅ Error message clearly indicates email already in use
5. ✅ Constraint enforced at database level (not just application)
6. ✅ E2E test STS-TC-E2E-005 email uniqueness error passing

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Source | `app/models/user.py` | Updated with UNIQUE constraint on email |
| Source | `app/repositories/user_repository.py` | email_exists() method added |
| Test | `tests/integration_test_email_uniqueness.py` | Integration test for email uniqueness |
| Evidence | `docs/workflow/evidence/o02-t10-email-uniqueness.md` | Test results |

## Dependencies

- T04 must be complete (User model)
- T09 must be complete (scope enforcement in place)
- Database migration tool available

**Blocks**: None (final constraint task)

---

**Created**: 2026-08-14 | **Boundary**: docs/workflow/boundaries/o02-t10-email-uniqueness.md
