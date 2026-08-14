---
id: {{meta.id}}
document: {{meta.title}}
version: {{version.version}}
status: {{version.status}}
requirements_baseline: {{refs.requirements_baseline}}
author: human user
generate: AI Model
owner_role: structure-designer
refs:
  objective: {{refs.objective}}
  boundary: docs/workflow/boundaries/css-b{NN}-{slug}.md
  interview: {{refs.interview}}
  impact_report: {{refs.impact_report}}
  upstream:
    - docs/specs/cas.md
    - docs/specs/cis.md
  primary: {{refs.primary}}
  related: []
created: {{version.date}}
updated: {{version.date}}
---

# Coding Structure Specification (CSS)

> Generation Boundary: `{{refs.boundary}}`
> This document must remain within its target Boundary and preserve Objective and upstream refs.

> This document defines **code structure definitions** that implement the
> **programming architecture (CAS)** based on **conceptual decisions (CIS)**
> derived from **abstract design (SDS)**.
>
> **CSS Primary Scope:**
> - **File Organization Structure** - Physical code organization and file hierarchies
> - **Package and Module Structure** - Language-specific package organization
> - **Class and Function Signatures** - Structural element definitions and interfaces
> - **Structural Responsibilities** - WHAT structural elements exist, not HOW they work
> - **Implementation Blueprint** - Concrete code structure implementing higher-level decisions
>
> **Relationship to Other Specifications:**
> - **SDS** provides abstract design → CSS provides the concrete structural implementation
> - **CAS** provides programming architecture → CSS defines the detailed structure
> - **CIS** provides conceptual decisions → CSS implements the decision outcomes
>
> This document defines **structural responsibilities (WHAT structures exist)** and contains
> **no implied behavior, logic, algorithm, or implementation detail (HOW they work)**.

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

### 1.3 Definitions

| Term     | Description     |
| -------- | --------------- |
| {{term}} | {{description}} |

### 1.4 References
{{references}}

### 1.5 Document Overview
{{document_overview}}

---

## 2. Structure Overview

> This section describes **structural context and hierarchy only**.
> It MUST NOT describe behavioral specifications or implementation details.

### 2.1 Structural Context
{{structure.context}}

### 2.2 Structural Responsibilities
{{structure.responsibilities}}

### 2.3 Structural Hierarchy
{{structure.hierarchy}}

---

## 3. Structural Elements

> Each structural element defines **one and only one responsibility**.

### 3.1 Packages

#### {{package.id}}

**TITLE**
{{package.title}}

**DESCRIPTION**
{{package.description}}

**TRACE**
- SRS: {{trace.srs}}
- FR: {{trace.fr}}
- NFR: {{trace.nfr}}
- BA: {{trace.ba}}
- SDS: {{trace.sds}}
- CAS: {{trace.cas}}
- CIS: {{trace.cis}}

---

### 3.2 Classes

#### {{class.id}}

**TITLE**
{{class.title}}

**DESCRIPTION**
{{class.description}}

**RESPONSIBILITIES**
{{class.responsibilities}}

**TRACE**
- SRS: {{trace.srs}}
- FR: {{trace.fr}}
- NFR: {{trace.nfr}}
- BA: {{trace.ba}}
- SDS: {{trace.sds}}
- CAS: {{trace.cas}}
- CIS: {{trace.cis}}

---

### 3.3 Functions

#### {{function.id}}

**TITLE**
{{function.title}}

**DESCRIPTION**
{{function.description}}

**SIGNATURE**
{{function.signature}}

**TRACE**
- SRS: {{trace.srs}}
- FR: {{trace.fr}}
- NFR: {{trace.nfr}}
- BA: {{trace.ba}}
- SDS: {{trace.sds}}
- CAS: {{trace.cas}}
- CIS: {{trace.cis}}

---

### 3.4 Files

#### {{file.id}}

**PATH**
{{file.path}}

**DESCRIPTION**
{{file.description}}

**TRACE**
- SRS: {{trace.srs}}
- FR: {{trace.fr}}
- NFR: {{trace.nfr}}
- BA: {{trace.ba}}
- SDS: {{trace.sds}}
- CAS: {{trace.cas}}
- CIS: {{trace.cis}}

---
