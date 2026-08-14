---
id: {{meta.id}}
document: {{meta.title}}
version: {{version.version}}
status: {{version.status}}
requirements_baseline: {{refs.requirements_baseline}}
author: human user
generate: AI Model
owner_role: coding-architect
refs:
  objective: {{refs.objective}}
  boundary: docs/workflow/boundaries/cas-b{NN}-{slug}.md
  interview: {{refs.interview}}
  impact_report: {{refs.impact_report}}
  upstream: []
  primary: {{refs.primary}}
  related: []
created: {{version.date}}
updated: {{version.date}}
---

# Coding Architecture Specification (CAS)

> Generation Boundary: `{{refs.boundary}}`
> This document must remain within its target Boundary and preserve Objective and upstream refs.

> This document defines the **programming architecture specification** focusing on
> **concrete implementation patterns** and **language-specific architectural decisions**.
>
> **CAS Primary Scope:**
> - **Programming Architecture Constraints** - Language-specific architectural boundaries
> - **Concrete Implementation Patterns** - Framework-specific implementation approaches
> - **Technology Stack Decisions** - Programming languages, frameworks, libraries
> - **Integration Architecture** - Language-level integration patterns and APIs
> - **Module Organization** - Programming-level module structure and dependencies
>
> **Relationship to Other Specifications:**
> - **SDS** provides abstract design concepts → CAS implements them concretely
> - **CIS** provides conceptual reasoning → CAS applies it to specific technologies
> - **CSS** provides detailed code structure → CAS defines the architectural framework
>
> This document **does not define abstract design concepts (SDS), conceptual decisions without
> language context (CIS), or detailed code structure (CSS)**.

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

## 2. Architectural Context

> This section describes **architectural scope and boundaries only**.
> It MUST NOT describe implementation logic, design patterns, or solutions.

### 2.1 Context Overview
{{architecture.context}}

### 2.2 Architectural Principles
{{architecture.principles}}

### 2.3 Architectural Layers
{{architecture.layers}}

---

## 3. Module Structure

> This section defines **logical module boundaries** and their
> **responsibility scope** at the architectural level.
>
> It MUST NOT imply implementation structure, programming language,
> deployment model, or physical packaging.

### 3.x {{module.title}}

#### {{module.id}}

**DESCRIPTION**
{{module.description}}

**DEPENDENCIES**
{{module.dependencies}}

**TRACE**
- SRS: {{trace.srs}}
- NFR: {{trace.nfr}}
- SDS: {{trace.sds}}
- CIS: {{trace.cis}}

---

## 4. Architectural Constraints

> Each architectural constraint MUST be uniquely identifiable,
> declarative, and enforceable at the structural level.

#### {{constraint.id}}

**TYPE**
{{constraint.type}}

**DESCRIPTION**
{{constraint.description}}

**CONSTRAINT**
{{constraint.constraint}}

**TRACE**
- SRS: {{trace.srs}}
- NFR: {{trace.nfr}}
- SDS: {{trace.sds}}
- CIS: {{trace.cis}}

---

## 5. Interface Architecture

> This section defines **boundary-level interaction rules only**.

#### {{interface.id}}

**TYPE**
{{interface.type}}

**DESCRIPTION**
{{interface.description}}

**CONTRACT**
{{interface.contract}}

**TRACE**
- SRS: {{trace.srs}}
- NFR: {{trace.nfr}}
- SDS: {{trace.sds}}
- CIS: {{trace.cis}}

---
