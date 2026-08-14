---
meta:
  id: "o02-t07-frontend-components"
  type: task
  objective: "o02-saas-organization-onboarding"
  title: "Frontend Components (React)"
  status: "draft"
  owner_role: "frontend-engineer"
  created: "2026-08-14"
refs:
  objective: "docs/formulation/objectives/o02-saas-organization-onboarding.md"
  plan: "docs/workflow/tasks/o02/plan.md"
  boundary: "docs/workflow/boundaries/o02-t07-frontend-components.md"
  design_spec: "docs/design/u02-saas-organization-onboarding.md"
  specifications:
    srs: ["docs/specs/srs.md"]
    cas: ["docs/specs/cas.md"]
    cis: ["docs/specs/cis.md"]
    css: ["docs/specs/css.md"]
  trace_ids:
    requirements: ["FR-UI-001", "FR-UI-002", "FR-UI-003"]
    test: ["STS-TC-E2E-001", "STS-TC-E2E-002", "STS-TC-E2E-003"]
---

# Task: Frontend Components (React) (T07)

**Purpose**: Implement React components for organization onboarding UI  
**Effort**: 4-5 days | **Depends on**: T02, T04, T05, T06 | **Blocks**: T12

## Functional Scope

**In Scope**:
- Organization application form (name, email, password)
- Member management dashboard (list, invite, edit, delete, deactivate)
- Password setup page (from email link)
- Product creation form
- Form validations and error handling
- API client integration with auth tokens

**Out of Scope**:
- Advanced charting or analytics
- Dark mode toggle
- Internationalization (i18n)

## Acceptance Criteria

1. ✅ Organization form submits to POST /auth/organizations endpoint
2. ✅ Member dashboard displays list, invite, edit, delete, deactivate functions
3. ✅ Password setup page validates token from URL and submits to password-setup endpoint
4. ✅ Product form submits to POST /organizations/{org_id}/products endpoint
5. ✅ All forms validate input (email format, password strength)
6. ✅ E2E tests STS-TC-E2E-001/002/003 pass

## Outputs

| Type | Path | Acceptance |
| ---- | ---- | ---------- |
| Source | `src/pages/OrgApplicationPage.tsx` | Organization application page |
| Source | `src/pages/DashboardPage.tsx` | Member management dashboard page |
| Source | `src/pages/PasswordSetupPage.tsx` | Password setup from email link page |
| Source | `src/pages/ProductManagementPage.tsx` | Product creation and management page |
| Source | `src/components/OrgApplicationForm.tsx` | Organization form component |
| Source | `src/components/MemberManagementPanel.tsx` | Member management panel component |
| Source | `src/components/PasswordSetupForm.tsx` | Password setup form component |
| Source | `src/components/ProductCreationForm.tsx` | Product creation form component |
| Source | `src/services/api.ts` | API client with auth integration |
| Source | `src/hooks/useAuth.ts` | Auth state and token management hook |
| Test | `tests/e2e_test_frontend_org_flow.py` | E2E test for organization application flow |
| Test | `tests/e2e_test_frontend_member_flow.py` | E2E test for member management flow |
| Test | `tests/e2e_test_frontend_product_flow.py` | E2E test for product creation flow |
| Evidence | `docs/workflow/evidence/o02-t07-frontend-components.md` | Test results |

## Dependencies

- T02 complete (Organization and User creation endpoints)
- T04 complete (Member invitation endpoint)
- T05 complete (Password setup endpoint)
- T06 complete (Member operations endpoints)
- UI Design spec: docs/design/u02-saas-organization-onboarding.md

**Blocks**: T12 (unit tests need frontend code)

---

**Created**: 2026-08-14 | **Boundary**: docs/workflow/boundaries/o02-t07-frontend-components.md
