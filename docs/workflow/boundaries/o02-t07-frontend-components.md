---
meta:
  type: boundary
  id: "o02-t07-frontend-components"
  title: "Execution Task Boundary: Frontend Components (React) (T07)"
  target: "task"
  phase: "implementation"
  status: "draft"
  creation_method: "plan"
  owner_role: "frontend-engineer"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  task: "docs/workflow/tasks/o02/t07-frontend-components.md"
  design_spec: "docs/design/u02-saas-organization-onboarding.md"
  upstream: ["docs/specs/srs.md", "docs/specs/cas.md", "docs/specs/cis.md", "docs/specs/css.md"]
relations:
  depends_on: ["docs/workflow/boundaries/o02-t02-organization-application.md", "docs/workflow/boundaries/o02-t04-member-invitation.md", "docs/workflow/boundaries/o02-t05-password-setup.md", "docs/workflow/boundaries/o02-t06-member-operations.md"]
  blocks: ["docs/workflow/tasks/o02/t12-unit-tests.md"]
trace_ids:
  expected: ["FR-UI-001", "FR-UI-002", "FR-UI-003", "STS-TC-E2E-001", "STS-TC-E2E-002", "STS-TC-E2E-003"]
---

# Execution Task Boundary: T07 — Frontend Components (React)

## Purpose

Control execution of React component implementation for organization onboarding UI.

## Scope

**In Scope**:
- Organization application form (name, email, password)
- Member management dashboard (list, invite, edit, delete, deactivate)
- Password setup page (from email link)
- Product creation form
- Form validations and error handling
- API client integration with auth tokens

**Out of Scope**:
- Dark mode toggle
- Internationalization (i18n)
- Advanced charting

## Acceptance Criteria

| # | Criterion | Status |
| - | --------- | ------ |
| 1 | Organization form submits to correct endpoint | ☐ |
| 2 | Member dashboard displays all functions | ☐ |
| 3 | Password setup validates token and submits | ☐ |
| 4 | Product form submits to correct endpoint | ☐ |
| 5 | All forms validate input (email, password) | ☐ |
| 6 | E2E tests STS-TC-E2E-001/002/003 pass | ☐ |

## Expected Outputs

| Type | Path | Description |
| ---- | ---- | ----------- |
| Source | `src/pages/OrgApplicationPage.tsx` | Org application page |
| Source | `src/pages/DashboardPage.tsx` | Member dashboard page |
| Source | `src/pages/PasswordSetupPage.tsx` | Password setup page |
| Source | `src/pages/ProductManagementPage.tsx` | Product management page |
| Source | `src/components/*.tsx` | 4 form components |
| Source | `src/services/api.ts` | API client with auth |
| Source | `src/hooks/useAuth.ts` | Auth state hook |
| Test | `tests/e2e_test_frontend_*.py` | 3 E2E tests |
| Evidence | `docs/workflow/evidence/o02-t07-frontend-components.md` | Test results |

## Constraints

**Musts**:
- Follow design spec: docs/design/u02-saas-organization-onboarding.md
- All API calls must include auth token
- Form validation must match backend requirements

**Must Nots**:
- Never hardcode API URLs (use config)
- Never store auth token in localStorage (use httpOnly cookies)

## Confirmation Status

**Status**: Draft (awaiting human confirmation)

Before execution:
- ✅ T02, T04, T05, T06 complete (backend endpoints)
- ✅ Design spec available: docs/design/u02-saas-organization-onboarding.md
- ✅ Task description clear

---

**Boundary Created**: 2026-08-14
