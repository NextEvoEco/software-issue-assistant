---
id: {{meta.id}}
document: {{meta.title}}
version: {{version.version}}
status: {{version.status}}
requirements_baseline: role-split
author: human user
generate: AI Model
owner_role: product-manager
refs:
  objective: {{refs.objective}}
  boundary: docs/workflow/boundaries/sba-b{NN}-{slug}.md
  interview: {{refs.interview}}
  impact_report: {{refs.impact_report}}
  source_srs: {{refs.source_srs}}
  transform: {{refs.transform}}
  upstream: []
  primary: {{refs.primary}}
  related:
    - docs/specs/sfr.md
    - docs/specs/snfr.md
trace_ids: []
created: {{version.date}}
updated: {{version.date}}
---

# Business Analysis

> Generation Boundary: `{{refs.boundary}}`
> This document must remain within its target Boundary and preserve Objective and interview refs.

---

## 1. Purpose And Domain Scope

### 1.1 Purpose

{{purpose}}

### 1.2 Domain scope

{{scope.domain}}

### 1.3 Out Of Scope

{{scope.out_of_scope}}

---

## 2. Actors, Policies, And Business Context

| Actor / stakeholder | Authority or interest     | Source     |
| ------------------- | ------------------------- | ---------- |
| {{actor}}           | {{authority_or_interest}} | {{source}} |

{{business_context}}

---

## 3. Business Rules And Decisions

> Every rule MUST have exactly one stable `BA-{COMPONENT}-{SEQUENCE}` Trace ID,
> an owning business authority, explicit conditions, an outcome, and exception handling.

### 3.x {{domain.title}}

#### BA-{COMPONENT}-{SEQUENCE}: {{rule.title}}

- **Trace ID:** `BA-{COMPONENT}-{SEQUENCE}`
- **Source interview:** `{{rule.source_interview}}`
- **Objective reference:** `{{rule.objective}}`
- **Owner / authority:** `{{rule.owner}}`
- **Related functional requirements:** `{{rule.related_sfr}}`

**Policy or decision statement**

{{rule.statement}}

**Applicability and eligibility**

{{rule.applicability}}

**Conditions, thresholds, and calculations**

{{rule.conditions_and_calculations}}

**Expected outcome**

{{rule.outcome}}

**Exceptions and escalation**

{{rule.exceptions}}

**Audit, communication, and acceptance**

{{rule.audit_and_communication}}

---

## 4. Open Questions And Deferred Decisions

| Question / decision | Owner     | Status          | Related Trace ID |
| ------------------- | --------- | --------------- | ---------------- |
| {{open_question}}   | {{owner}} | open / deferred | `{{trace_id}}`   |

---

## 5. Traceability Index

| Trace ID                    | Rule title     | Source interview   | Owner          | Related FR           |
| --------------------------- | -------------- | ------------------ | -------------- | -------------------- |
| `BA-{COMPONENT}-{SEQUENCE}` | {{rule.title}} | {{refs.interview}} | {{rule.owner}} | {{rule.related_sfr}} |

**Trace ID set:**

{{trace_ids}}
