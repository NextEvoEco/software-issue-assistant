---
meta:
  id: "o02-t14-e2e-tests"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "End-to-End Tests"
  status: "draft"
  owner_role: "qa-engineer"
  created: "2026-08-14"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t14-e2e-tests.md"
  specifications:
    sts: ["docs/specs/sts.md"]
  trace_ids:
    test: ["STS-TC-E2E-001", "STS-TC-E2E-002", "STS-TC-E2E-003", "STS-TC-E2E-004", "STS-TC-E2E-005"]
---

# Task: End-to-End Tests (T14)

**Purpose**: Write E2E tests with browser automation  
**Effort**: 3 days | **Depends on**: All frontend and backend tasks (T01-T11, T07) | **Blocks**: T15

## Functional Scope

**In Scope**:
- 5 E2E tests covering:
  - Full organization application flow (form → submit → success)
  - Member invitation + registration workflow
  - Password setup from email link
  - Member deactivation workflow
  - Multi-tenant isolation verification
  - Email uniqueness error handling
- Browser automation (Playwright or Cypress)
- Full user journeys

**Out of Scope**:
- Performance load testing
- Mobile-specific testing (desktop only)

## Acceptance Criteria

1. ✅ 5 E2E tests pass (full flow, invitation, password, deactivation, isolation)
2. ✅ Browser automation framework set up (Playwright/Cypress)
3. ✅ Full user journeys tested end-to-end
4. ✅ Multi-tenant isolation verified at browser level
5. ✅ Email uniqueness error displayed correctly
6. ✅ All STS-TC-E2E-* tests implemented and passing

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Test | `tests/e2e_test_org_application_flow.py` | Full org application E2E test |
| Test | `tests/e2e_test_member_invitation_flow.py` | Member invitation + registration E2E test |
| Test | `tests/e2e_test_password_setup_flow.py` | Password setup from email E2E test |
| Test | `tests/e2e_test_member_deactivation_flow.py` | Deactivation workflow E2E test |
| Test | `tests/e2e_test_multi_tenant_isolation.py` | Multi-tenant isolation + email uniqueness E2E test |
| Evidence | `docs/workflow/evidence/o02-t14-e2e-tests.md` | Test results, screenshots, logs |

## Dependencies

- All frontend tasks complete (T07)
- All backend tasks complete (T01-T11)
- Browser automation framework configured
- Dev server running for E2E tests

**Blocks**: T15 (optimization depends on test results)

---

**Created**: 2026-08-14 | **Boundary**: docs/workflow/boundaries/o02-t14-e2e-tests.md
