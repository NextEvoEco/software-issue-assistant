---
meta:
  id: "o02-t12-unit-tests"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Unit Tests"
  status: "draft"
  owner_role: "qa-engineer"
  created: "2026-08-14"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t12-unit-tests.md"
  specifications:
    sts: ["docs/specs/sts.md"]
  trace_ids:
    test: ["STS-TC-UNIT-001", "STS-TC-UNIT-002", "STS-TC-UNIT-003", "STS-TC-UNIT-004", "STS-TC-UNIT-005"]
---

# Task: Unit Tests (T12)

**Purpose**: Write unit tests for isolated business logic  
**Effort**: 2-3 days | **Depends on**: All backend tasks (T01-T11) | **Blocks**: T15

## Functional Scope

**In Scope**:
- 5 unit tests covering:
  - Email validation and format checking
  - Password strength validation
  - User status transitions (invited → active → deactivated)
  - Quota calculation (3 active members)
  - Registration token expiry checks
- Mock all external dependencies (email, database, HTTP)
- Coverage ≥95% on service modules

**Out of Scope**:
- Database layer testing (defer to integration tests)
- API endpoint testing (defer to integration tests)

## Acceptance Criteria

1. ✅ 5 unit tests pass (email, password, state transitions, quota, token expiry)
2. ✅ Code coverage ≥95% on all service modules (services/*.py)
3. ✅ All external dependencies mocked (email, database)
4. ✅ Tests execute in < 1 second total
5. ✅ All STS-TC-UNIT-* tests implemented
6. ✅ CI/CD pipeline reports coverage ≥95%

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Test | `tests/test_email_validation.py` | Email validation unit tests |
| Test | `tests/test_password_utils.py` | Password strength unit tests |
| Test | `tests/test_user_state_transitions.py` | User status transition unit tests |
| Test | `tests/test_quota_calculation.py` | Quota enforcement unit tests |
| Test | `tests/test_token_expiry.py` | Registration token expiry unit tests |
| Evidence | `docs/workflow/evidence/o02-t12-unit-tests.md` | Coverage report, test results |

## Dependencies

- All backend tasks complete (T01-T11)
- Mock libraries available (pytest, unittest.mock)
- Service modules available for testing

**Blocks**: T15 (optimization depends on test results)

---

**Created**: 2026-08-14 | **Boundary**: docs/workflow/boundaries/o02-t12-unit-tests.md
