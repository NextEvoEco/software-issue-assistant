---
meta:
  id: "o02-t05-password-setup"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Password Setup Flow"
  status: "draft"
  owner_role: "software-engineer"
  created: "2026-08-14"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t05-password-setup.md"
  specifications:
    srs: ["docs/specs/srs.md"]
    cas: ["docs/specs/cas.md"]
    cis: ["docs/specs/cis.md"]
    css: ["docs/specs/css.md"]
  trace_ids:
    requirements: ["FR-REG-003", "FR-USR-002"]
    test: ["STS-TC-INT-003"]
---

# Task: Password Setup Flow (T05)

**Purpose**: Implement registration token validation and password setting  
**Effort**: 2 days | **Depends on**: T03, T04 | **Blocks**: T06

## Functional Scope

**In Scope**:
- POST /auth/password-setup endpoint
- Token validation (exists, not expired, not already used)
- Password hashing and verification
- User status transition: invited → active
- Error handling (expired token, already used)

**Out of Scope**:
- Password strength policy enforcement (defer to frontend validation)
- Re-sending tokens (defer to T06)

## Acceptance Criteria

1. ✅ Token verified (exists in database, not expired, not used)
2. ✅ Expired token returns 400 Bad Request with clear error
3. ✅ Already-used token returns 400 Bad Request
4. ✅ Password hashed and stored securely
5. ✅ User status changes from invited → active after setup
6. ✅ Integration test STS-TC-INT-003 passes

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Source | `app/services/registration_service.py` | Registration business logic |
| Source | `app/routes/auth.py` | POST /auth/password-setup endpoint |
| Source | `app/schemas/auth.py` | PasswordSetup request schema |
| Test | `tests/integration_test_password_setup.py` | Integration test for password setup flow |
| Evidence | `docs/workflow/evidence/o02-t05-password-setup.md` | Test results |

## Dependencies

- T03 must be complete (RegistrationToken model and service)
- T04 must be complete (User model and repository)
- Password hashing utilities available (from T01)

**Blocks**: T06 depends on this

---

**Created**: 2026-08-14 | **Boundary**: docs/workflow/boundaries/o02-t05-password-setup.md
