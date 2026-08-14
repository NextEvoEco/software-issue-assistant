---
id: {{meta.id}}
document: {{meta.title}}
version: {{version.version}}
status: {{version.status}}
requirements_baseline: role-split
author: human user
generate: AI Model
owner_role: technical-architect
refs:
  objective: {{refs.objective}}
  technical_objective: {{refs.technical_objective}}
  boundary: docs/workflow/boundaries/snfr-b{NN}-{slug}.md
  interview: {{refs.interview}}
  impact_report: {{refs.impact_report}}
  source_srs: {{refs.source_srs}}
  transform: {{refs.transform}}
  upstream: []
  primary: {{refs.primary}}
  related:
    - docs/specs/sfr.md
    - docs/specs/sba.md
trace_ids: []
created: {{version.date}}
updated: {{version.date}}
---

# Non-Functional Requirements

> Generation Boundary: `{{refs.boundary}}`
> This document must remain within its target Boundary and preserve Objective and interview refs.

---

## 1. Purpose And Quality Scope

### 1.1 Purpose

{{purpose}}

### 1.2 Quality scope

{{scope.quality_scope}}

### 1.3 Out Of Scope

{{scope.out_of_scope}}

---

## 2. Quality Categories

| Category     | Applicable target | Measurement method | Release gate            |
| ------------ | ----------------- | ------------------ | ----------------------- |
| {{category}} | {{target}}        | {{measurement}}    | required / aspirational |

---

## 3. Non-Functional Requirements

> Every requirement MUST have exactly one stable `NFR-{COMPONENT}-{SEQUENCE}` Trace ID,
> a source technical interview reference, a measurable target where applicable, and a
> verification method.

### 3.x {{category.title}}

#### NFR-{COMPONENT}-{SEQUENCE}: {{requirement.title}}

- **Trace ID:** `NFR-{COMPONENT}-{SEQUENCE}`
- **Source interview:** `{{requirement.source_interview}}`
- **Objective reference:** `{{requirement.objective}}`
- **Related functional requirements:** `{{requirement.related_sfr}}`

**Quality statement**

{{requirement.statement}}

**Target and threshold**

{{requirement.target}}

**Conditions and scope**

{{requirement.conditions}}

**Verification method**

{{requirement.verification_method}}

**Failure or degraded-service behavior**

{{requirement.failure_behavior}}

---

## 4. Open Questions And Deferred Decisions

| Question / decision | Owner     | Status          | Related Trace ID |
| ------------------- | --------- | --------------- | ---------------- |
| {{open_question}}   | {{owner}} | open / deferred | `{{trace_id}}`   |

---

## 5. Traceability Index

| Trace ID                     | Requirement title     | Source interview   | Objective          | Verification                        |
| ---------------------------- | --------------------- | ------------------ | ------------------ | ----------------------------------- |
| `NFR-{COMPONENT}-{SEQUENCE}` | {{requirement.title}} | {{refs.interview}} | {{refs.objective}} | {{requirement.verification_method}} |

**Trace ID set:**

{{trace_ids}}
