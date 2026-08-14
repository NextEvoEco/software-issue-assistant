---
id: {{meta.id}}
document: {{meta.title}}
version: {{version.version}}
status: {{version.status}}
requirements_baseline: {{refs.requirements_baseline}}
author: human user
generate: AI Model
owner_role: test-analyst
refs:
  objective: {{refs.objective}}
  boundary: docs/workflow/boundaries/sts-b{NN}-{slug}.md
  requirements_baseline: {{refs.requirements_baseline}}
  interview: {{refs.interview}}
  impact_report: {{refs.impact_report}}
  upstream:
    - docs/specs/srs.md
    - docs/specs/sds.md
    - docs/specs/cas.md
    - docs/specs/cis.md
    - docs/specs/css.md
  primary: {{refs.primary}}
  related: []
created: {{version.date}}
updated: {{version.date}}
---

# Software Test Specification (STS)

> Generation Boundary: `{{refs.boundary}}`
> This document must remain within its target Boundary and preserve Objective and upstream refs.

> This document defines a **structural test specification**.
>
> It specifies **externally observable behaviors and acceptance conditions**
> without assuming any test framework, tooling, or implementation strategy.

---

## Change History

| Version             | Date             | Author             | Description     |
| ------------------- | ---------------- | ------------------ | --------------- |
| {{version.version}} | {{version.date}} | {{version.author}} | {{description}} |

---

## 1. Introduction

### 1.1 Purpose
{{purpose}}

### 1.2 Scope
{{scope}}

### 1.3 Definitions, Acronyms, Abbreviations

| Term     | Description     |
| -------- | --------------- |
| {{term}} | {{description}} |

### 1.4 References
{{references}}

### 1.5 Document Overview
{{document_overview}}

---

## 2. Overall Test Description

### 2.1 Test Perspective

Testing follows a multi-layer approach with distinct strategies for each test type:

**Unit Test Perspective**:
- Verify individual functions, methods, and classes in isolation
- Mock external dependencies (database, file system, network)
- Focus on code logic and edge cases
- Fast execution (milliseconds)

**Integration Test Perspective**:
- Verify interactions between components and data flow
- Use real dependencies within application boundary
- Test database operations, session management, API contracts
- Medium execution time (seconds)

**E2E Test Perspective**:
- Verify complete user workflows from UI to database
- Test through browser automation (Playwright, Selenium, etc.)
- Include session management, page navigation, form submission
- Slower execution (seconds to tens of seconds)

{{test_perspective}}

### 2.2 Test Scope and Coverage

**Unit Test Coverage**:
- Input validation functions (e.g., `Issue.validateStatus()`)
- Business logic functions (e.g., `Comment.formatTimestamp()`)
- Utility functions (e.g., password hashing, token generation)
- Data transformation functions (e.g., query builders, formatters)

**Integration Test Coverage**:
- Controller → Model → Database interactions
- Session management flows
- Authentication middleware
- Error handling and validation chains
- API endpoint contracts

**E2E Test Coverage**:
- Complete user workflows (login → create issue → logout)
- UI interactions and navigation
- Form submissions and error displays
- Session persistence across pages
- Multi-step operations

{{test_scope_and_coverage}}

### 2.3 Test Roles and Responsibilities
> Roles MUST be explicitly declared.
> No implicit or assumed actors are allowed.
{{test_roles}}

### 2.4 Test Environment Assumptions

**Unit Test Environment**:
- Node.js runtime
- No database required (in-memory mocks)
- No server required
- Test runner framework (Jest, Mocha, etc.)

**Integration Test Environment**:
- Node.js runtime
- Test database (SQLite in-memory or file)
- Express server running
- No browser required

**E2E Test Environment**:
- Running Express server
- Headless browser (Playwright, Selenium, etc.)
- Test database
- Network access for HTTP requests

{{test_environment_assumptions}}

### 2.5 Test Constraints
{{test_constraints}}

### 2.6 Assumptions and Dependencies
{{assumptions_dependencies}}

---

## 3. Test Specifications

> Each test specification MUST be uniquely identifiable,
> traceable, and objectively verifiable.

### 3.1 Unit Test Suite

> Unit tests verify individual functions and methods in isolation.
> Dependencies are mocked. Tests execute quickly (milliseconds).

#### {{test_case.id}}

**TITLE**
{{test_case.title}}

**LAYER**
UNIT - Tests isolated function behavior with mocked dependencies

**DESCRIPTION**
{{description}}

**GIVEN / PREREQUISITES**
{{test_prerequisites}}
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
{{test_steps}}
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
{{expected_result}}
> Defines objectively observable outcomes.

**TRACE**
- SRS: {{trace.srs}}
- FR: {{trace.fr}}
- NFR: {{trace.nfr}}
- BA: {{trace.ba}}
- SDS: {{trace.sds}}
- CAS: {{trace.cas}}
- CIS: {{trace.cis}}
- CSS: {{trace.css}}

---

### 3.2 Integration Test Suite

> Integration tests verify component interactions and data flow.
> Real dependencies are used within application boundary.
> Tests execute at medium speed (seconds).

#### {{test_case.id}}

**TITLE**
{{test_case.title}}

**LAYER**
INTEGRATION - Tests component interactions with real dependencies

**DESCRIPTION**
{{description}}

**GIVEN / PREREQUISITES**
{{test_prerequisites}}
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
{{test_steps}}
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
{{expected_result}}
> Defines objectively observable outcomes.

**TRACE**
- SRS: {{trace.srs}}
- FR: {{trace.fr}}
- NFR: {{trace.nfr}}
- BA: {{trace.ba}}
- SDS: {{trace.sds}}
- CAS: {{trace.cas}}
- CIS: {{trace.cis}}
- CSS: {{trace.css}}

---

### 3.3 End-to-End Test Suite

> E2E tests verify complete user workflows through the UI.
> Real browser, server, and database are used.
> Tests execute slowly (seconds to tens of seconds).

#### {{test_case.id}}

**TITLE**
{{test_case.title}}

**LAYER**
E2E - Tests complete user workflows through UI

**DESCRIPTION**
{{description}}

**GIVEN / PREREQUISITES**
{{test_prerequisites}}
> Represents the initial system state or context.
> Compatible with *Given* in BDD / TDD workflows.

**WHEN / TEST_STEPS**
{{test_steps}}
> Describes the stimulus or action applied to the system.
> MUST remain implementation-agnostic.

**THEN / EXPECTED_RESULT**
{{expected_result}}
> Defines objectively observable outcomes.

**TRACE**
- SRS: {{trace.srs}}
- FR: {{trace.fr}}
- NFR: {{trace.nfr}}
- BA: {{trace.ba}}
- SDS: {{trace.sds}}
- CAS: {{trace.cas}}
- CIS: {{trace.cis}}
- CSS: {{trace.css}}

---

## Appendix A. Traceability Policy (Informative)

> This appendix defines how this STS participates in
> traceability, verification, and reporting pipelines.
>
> It does not define test content.

### A.1 Trace Enablement
[[TRACE_ENABLEMENT]]

### A.2 Trace Scope
[[TRACE_SCOPE]]

### A.3 Partial Trace and Exceptions
[[TRACE_EXCEPTIONS]]

---

## Appendix B. Authoring and Structural Constraints (Informative)

### B.1 Heading Hierarchy
- Section levels are fixed.
- No additional heading levels are allowed.

### B.2 Mandatory Fields
- All test items MUST declare an ID.
- All test items MUST include:
  - DESCRIPTION
  - GIVEN / PREREQUISITES
  - TEST_STEPS / WHEN
  - EXPECTED_RESULT / THEN
- Free-form narrative outside defined placeholders is not allowed.

### B.3 Test Item Identification Rules

**Test Layer Prefixes**:
- Unit Test IDs: `STS-TC-UNIT-<ID>`
- Integration Test IDs: `STS-TC-INT-<ID>`
- E2E Test IDs: `STS-TC-E2E-<ID>`

**Uniqueness**:
- `<ID>` MUST be unique within the same layer
- Same ID number may exist across layers (e.g., STS-TC-UNIT-001, STS-TC-INT-001)

**Examples**:
- STS-TC-UNIT-001: Test `Issue.validateStatus()` function
- STS-TC-INT-001: Test Issue Controller → Model → Database flow
- STS-TC-E2E-001: Test login → create issue → logout workflow

---

## Appendix C. Methodology Compatibility Notes (Informative)

- This STS structure is compatible with TDD, BDD, and ATDD workflows.
- Given / When / Then semantics are supported through structured fields.
- Methodology usage does not alter document authority or governance.

---

## Appendix D. Notes
