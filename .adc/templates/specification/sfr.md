---
id: {{meta.id}}
document: {{meta.title}}
version: {{version.version}}
status: {{version.status}}
requirements_baseline: role-split
author: human user
generate: AI Model
owner_role: requirements-facilitator
refs:
  objective: {{refs.objective}}
  boundary: docs/workflow/boundaries/sfr-b{NN}-{slug}.md
  interview: {{refs.interview}}
  impact_report: {{refs.impact_report}}
  source_srs: {{refs.source_srs}}
  transform: {{refs.transform}}
  upstream: []
  primary: {{refs.primary}}
  related:
    - docs/specs/snfr.md
    - docs/specs/sba.md
trace_ids: []
created: {{version.date}}
updated: {{version.date}}
---

# Functional Requirements

> Generation Boundary: `{{refs.boundary}}`
> This document must remain within its target Boundary and preserve Objective and interview refs.

---

## 1. Purpose And Scope

### 1.1 Purpose

{{purpose}}

### 1.2 In Scope

{{scope.in_scope}}

### 1.3 Out Of Scope

{{scope.out_of_scope}}

---

## 2. Actors And Context

| Actor / System | Responsibility or interaction |
| -------------- | ----------------------------- |
| {{actor}}      | {{responsibility}}            |

**Assumptions and dependencies**

{{assumptions_dependencies}}

---

## 3. Functional Requirements

> Every requirement MUST have exactly one stable `FR-{COMPONENT}-{SEQUENCE}` Trace ID,
> a source interview reference, and testable acceptance criteria.

### 3.x {{module.title}}

#### FR-{COMPONENT}-{SEQUENCE}: {{requirement.title}}

- **Trace ID:** `FR-{COMPONENT}-{SEQUENCE}`
- **Source interview:** `{{requirement.source_interview}}`
- **Objective reference:** `{{requirement.objective}}`
- **Related business analysis:** `{{requirement.related_sba}}`
- **Related NFR:** `{{requirement.related_nfr}}`

**Description**

{{requirement.description}}

**Preconditions**

{{requirement.preconditions}}

**Expected behavior**

{{requirement.expected_behavior}}

**Alternative and exception behavior**

{{requirement.exception_behavior}}

**Acceptance criteria**

- [ ] {{requirement.acceptance_criteria}}

---

## 4. Open Questions And Deferred Decisions

| Question / decision | Owner     | Status          | Related Trace ID |
| ------------------- | --------- | --------------- | ---------------- |
| {{open_question}}   | {{owner}} | open / deferred | `{{trace_id}}`   |

---

## 5. Traceability Index

| Trace ID                    | Requirement title     | Source interview   | Objective          | Acceptance status |
| --------------------------- | --------------------- | ------------------ | ------------------ | ----------------- |
| `FR-{COMPONENT}-{SEQUENCE}` | {{requirement.title}} | {{refs.interview}} | {{refs.objective}} | {{status}}        |

**Trace ID set:**

{{trace_ids}}
