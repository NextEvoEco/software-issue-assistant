# Task Summary: SaaS Organization Onboarding (o02)

Complete task set for o02 implementation. For detailed task information, see individual task files (t01-t15) and `plan.md`.

---

## Quick Reference

| Task | Title                                     | Duration | Dependencies       | Status      |
| ---- | ----------------------------------------- | -------- | ------------------ | ----------- |
| T01  | Authentication Middleware & Token Service | 3-4d     | None               | ✅ Defined   |
| T02  | Organization Application (E2E)            | 3-4d     | T01                | 📋 To define |
| T03  | Email Service & Registration Tokens       | 2-3d     | T01, T02           | 📋 To define |
| T04  | Member Invitation & Repository Layer      | 3d       | T02                | 📋 To define |
| T05  | Password Setup Flow                       | 2d       | T03, T04           | 📋 To define |
| T06  | Member List & Admin Operations            | 3d       | T04, T05           | 📋 To define |
| T07  | Frontend Components (React)               | 4-5d     | T02, T04, T05, T06 | 📋 To define |
| T08  | Authorization Service & RBAC              | 2-3d     | T06                | 📋 To define |
| T09  | Organization Scope Enforcement            | 2d       | T08                | 📋 To define |
| T10  | Email Uniqueness (Global Scope)           | 1-2d     | T04, T09           | 📋 To define |
| T11  | Product Service & Creation                | 2d       | T08, T09           | 📋 To define |
| T12  | Unit Tests                                | 2-3d     | All                | 📋 To define |
| T13  | Integration Tests                         | 3d       | All                | 📋 To define |
| T14  | End-to-End Tests                          | 3d       | All                | 📋 To define |
| T15  | Bug Fixes & Optimization                  | 2-3d     | T12, T13, T14      | 📋 To define |

**Total Estimated Duration**: 4 weeks | **Parallel Opportunity**: Phase 1-4 sequential, within each phase tasks can run in parallel

---

## Task Descriptions (Brief)

### Phase 1: Authentication Foundation

**T01: Authentication Middleware & Token Service**
- Create FastAPI middleware for token extraction and validation
- Implement token creation (HS256), expiry (1 hour), and context
- Password hashing with bcrypt
- Files: middleware/auth_middleware.py, services/auth_service.py, utils/token_utils.py
- Tests: 5 unit tests validating token lifecycle
- **Blocks**: T02, T03

**T02: Organization Application (End-to-End)**
- POST /auth/organizations endpoint
- Create organization + first admin user in single transaction
- Email uniqueness check (global scope)
- Files: routes/auth.py, models/organization.py, models/user.py
- Tests: Integration test STS-TC-INT-001
- **Depends on**: T01 | **Blocks**: T04

**T03: Email Service & Registration Tokens**
- RegistrationToken model with 7-day expiry
- Token generation (cryptographically secure)
- Email sending (SendGrid/SMTP/mock)
- Token invalidation on resend
- Files: models/registration_token.py, repositories/registration_token_repository.py, utils/email_utils.py
- Tests: Integration test STS-TC-INT-003
- **Depends on**: T01, T02 | **Blocks**: T05

### Phase 2: Member Management

**T04: Member Invitation & Repository Layer**
- Invite member endpoint with quota check (3 active members max)
- Repository pattern for all data access
- User repository with organization scope filtering
- Files: repositories/user_repository.py, services/user_management_service.py
- Tests: Integration test STS-TC-INT-002
- **Depends on**: T02 | **Blocks**: T05, T06

**T05: Password Setup Flow**
- POST /auth/password-setup endpoint
- Token validation, expiry check, password hashing
- User status transition: invited → active
- Files: routes/auth.py, services/registration_service.py
- Tests: Integration test STS-TC-INT-003
- **Depends on**: T03, T04 | **Blocks**: T06

**T06: Member List & Admin Operations**
- GET /organizations/{org_id}/users (list members)
- PATCH edit email (invited users)
- DELETE delete invitation
- PATCH deactivate member (active users)
- Files: routes/users.py, services/user_management_service.py
- Tests: Integration tests STS-TC-INT-004/005
- **Depends on**: T04, T05 | **Blocks**: T07, T08

**T07: Frontend Components (React)**
- Organization application form
- Member management dashboard
- Password setup page
- Product creation form
- Files: src/pages/*.tsx, src/components/*.tsx, src/services/*.ts
- Tests: E2E tests STS-TC-E2E-001/002/003
- **Depends on**: T02, T04, T05, T06 | **Blocks**: T12

**T08: Authorization Service & RBAC**
- AuthorizationService class
- Role-based access control (admin vs member)
- Permission checks for operations
- Files: services/authorization_service.py, middleware/auth_middleware.py
- Tests: Integration test STS-TC-INT-005, E2E test STS-TC-E2E-004
- **Depends on**: T06 | **Blocks**: T09, T11

### Phase 3: Isolation & Constraints

**T09: Organization Scope Enforcement**
- Repository query filtering by organization_id
- Middleware passes scope context to all handlers
- Verify cross-organization data access prevented
- Files: repositories/*.py (all), middleware/auth_middleware.py
- Tests: E2E test STS-TC-E2E-005 (multi-tenant isolation)
- **Depends on**: T08 | **Blocks**: T10

**T10: Email Uniqueness (Global Scope)**
- Database unique constraint on users.email
- Repository.email_exists() method
- Conflict handling (409 Conflict on duplicate)
- Files: models/user.py, repositories/user_repository.py
- Tests: E2E test STS-TC-E2E-005 (email uniqueness error)
- **Depends on**: T04, T09 | **Blocks**: None

**T11: Product Service & Creation**
- POST /organizations/{org_id}/products endpoint
- Product model (name, description)
- Admin-only authorization
- Files: routes/products.py, services/product_service.py, models/product.py
- Tests: Integration test STS-TC-INT-005
- **Depends on**: T08, T09 | **Blocks**: T12

### Phase 4: Testing & Verification

**T12: Unit Tests**
- 5 unit tests covering:
  - Email validation, password strength, state transitions, quota calculation, token expiry
- Mock external dependencies (email, database)
- Target: ≥95% code coverage on services
- Files: tests/test_*.py
- Reference: STS-TC-UNIT-* (5 test cases)
- **Depends on**: All | **Blocks**: T15

**T13: Integration Tests**
- 5 integration tests covering:
  - Organization application, member invitation, password setup, deactivation, product creation
- Use real SQLite database
- Files: tests/integration_test_*.py
- Reference: STS-TC-INT-* (5 test cases)
- **Depends on**: All | **Blocks**: T15

**T14: End-to-End Tests**
- 5 E2E tests covering:
  - Full org flow, member invitation + registration, deactivation, multi-tenant isolation, email uniqueness error
- Use Playwright or Cypress with browser
- Files: tests/e2e_test_*.py
- Reference: STS-TC-E2E-* (5 test cases)
- **Depends on**: All | **Blocks**: T15

**T15: Bug Fixes & Performance Optimization**
- Address defects found during T12-T14
- Optimize queries (< 500ms response times for lists)
- Verify all tests passing, no critical bugs
- Performance benchmarks documented
- **Depends on**: T12, T13, T14 | **Blocks**: None

---

## Execution Phases

### Week 1 (Foundation)
- T01: Authentication Middleware (Days 1-4)
- T02: Organization Application (Days 3-6)
- T03: Email Service (Days 5-7)

### Weeks 2-3 (Capabilities)
- T04: Member Invitation (Days 8-10)
- T05: Password Setup (Days 11-12)
- T06: Member Ops (Days 13-15)
- T07: Frontend (Days 12-17, parallel with backend)
- T08: Authorization (Days 16-18)

### Week 3 (Constraints)
- T09: Scope Enforcement (Days 19-20)
- T10: Email Uniqueness (Days 21-22)
- T11: Product Service (Days 23-24)

### Week 4 (Quality)
- T12: Unit Tests (Days 25-27)
- T13: Integration Tests (Days 28-30)
- T14: E2E Tests (Days 31-33)
- T15: Optimization (Days 34-36)

---

## Files to Create

### Backend
```
app/
├── middleware/auth_middleware.py
├── services/
│   ├── auth_service.py
│   ├── authorization_service.py
│   ├── organization_service.py
│   ├── user_management_service.py
│   ├── registration_service.py
│   └── product_service.py
├── repositories/
│   ├── base_repository.py
│   ├── organization_repository.py
│   ├── user_repository.py
│   ├── product_repository.py
│   └── registration_token_repository.py
├── models/
│   ├── auth.py
│   ├── organization.py
│   ├── user.py
│   ├── product.py
│   └── registration_token.py
├── routes/
│   ├── auth.py
│   ├── organizations.py
│   ├── users.py
│   └── products.py
├── schemas/
│   ├── auth.py
│   ├── organization.py
│   ├── user.py
│   └── product.py
├── utils/
│   ├── password_utils.py
│   ├── token_utils.py
│   └── email_utils.py
└── exceptions/
    └── app_exceptions.py
```

### Frontend
```
src/
├── pages/
│   ├── OrgApplicationPage.tsx
│   ├── DashboardPage.tsx
│   ├── PasswordSetupPage.tsx
│   └── ProductManagementPage.tsx
├── components/
│   ├── OrgApplicationForm.tsx
│   ├── MemberManagementPanel.tsx
│   ├── PasswordSetupForm.tsx
│   └── ProductCreationForm.tsx
├── hooks/
│   ├── useAuth.ts
│   ├── useOrganization.ts
│   └── useMemberList.ts
└── services/
    ├── api.ts
    ├── authService.ts
    ├── organizationService.ts
    ├── userService.ts
    └── productService.ts
```

### Tests
```
tests/
├── test_auth_middleware.py (5 unit tests)
├── test_password_utils.py (unit tests)
├── integration_test_org_application.py
├── integration_test_member_invitation.py
├── e2e_test_full_flow.py
└── e2e_test_multi_tenant_isolation.py
```

---

## Acceptance Coverage

All 16 FR + 9 NFR + 4 BA covered by tasks and test cases:

| Type | Count | T01 | T02 | T03 | T04 | T05 | T06 | T08 | T09 | T11 | T12-14 |
| ---- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ |
| FR   | 16    | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅      |
| NFR  | 9     | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅      |
| BA   | 4     | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅   | ✅      |

---

## Plan Status

✅ **Task Planning Complete**: 15 tasks defined, 4 phases identified, dependencies mapped

**Next Step**: Human confirmation of plan → T01 execution begins

**Created**: 2026-08-13  
**Plan Document**: docs/workflow/tasks/o02/plan.md
