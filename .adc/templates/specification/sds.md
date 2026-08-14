---
id: {{meta.id}}
document: {{meta.title}}
version: {{version.version}}
status: {{version.status}}
requirements_baseline: {{refs.requirements_baseline}}
author: human user
generate: AI Model
owner_role: system-designer
refs:
  objective: {{refs.objective}}
  boundary: docs/workflow/boundaries/sds-b{NN}-{slug}.md
  requirements_baseline: {{refs.requirements_baseline}}
  interview: {{refs.interview}}
  impact_report: {{refs.impact_report}}
  upstream:
    - docs/specs/srs.md
  primary: {{refs.primary}}
  related: []
created: {{version.date}}
updated: {{version.date}}
---

# Software Design Specification (SDS)

> Generation Boundary: `{{refs.boundary}}`
> This document must remain within its target Boundary and preserve Objective and upstream refs.

> This document serves as the **pure abstract design specification** for this project.
>
> **SDS Primary Focus:**
> - **System Architecture Concepts** - High-level architectural patterns and structural concepts
> - **Component Responsibility Descriptions** - Abstract component responsibilities and interactions
> - **Design Principles and Patterns** - Design principles, patterns, and architectural decisions
> - **Traceability Relationships** - Mapping between requirements, design, and implementation
> - **Abstract Interface Definitions** - Interface contracts at the conceptual level
>
> **Implementation Details Allocation:**
>
> Concrete programming language implementation details are **appropriately delegated** to:
> - **CAS.md** - Programming architecture constraints, language-specific patterns, and concrete implementations
> - **CIS.md** - Conceptual decision structures with programming language context and implementation choices
> - **CSS.md** - Code structure definitions, file organization, and programming-specific syntax
>
> **SDS Exclusion Scope:**
> This document intentionally avoids:
> - Programming language syntax and specific code patterns
> - Concrete algorithm implementations
> - Language-specific framework configurations
> - Physical deployment and packaging details
> - File-level code organization structures
>
> The purpose of this SDS is to describe **abstract design decisions** that can be implemented
> in any programming language, while concrete implementation details are properly delegated
> to CAS, CIS, and CSS specifications.

---

## Change History

| Version             | Date             | Author             | Description     |
| ------------------- | ---------------- | ------------------ | --------------- |
| {{version.version}} | {{version.date}} | {{version.author}} | {{description}} |

---

## 1. Purpose & Scope

### 1.1 Purpose
{{purpose}}

### 1.2 Scope
{{scope}}

---

## 2. Design Overview

#### {{design_overview.id}}

**TITLE**
{{design_overview.title}}

**DESCRIPTION**
{{description}}

**TRACE**
- SAS: {{trace.sas}}

---

## 3. Design Components

### 3.x {{module.title}}

#### {{component.id}}

**TITLE**
{{component.title}}

**DESCRIPTION**
{{description}}

**RESPONSIBILITIES**
{{responsibilities}}

**INTERACTIONS**
{{interactions}}

**TRACE**
- SRS: {{trace.srs}}
- FR: {{trace.fr}}
- NFR: {{trace.nfr}}
- BA: {{trace.ba}}
- SAS: {{trace.sas}}

---

## 4. Interaction & Data Flow

#### {{flow.id}}

**TITLE**
{{flow.title}}

**DESCRIPTION**
{{description}}

**TRACE**
- SRS: {{trace.srs}}
- FR: {{trace.fr}}
- NFR: {{trace.nfr}}
- BA: {{trace.ba}}
- SAS: {{trace.sas}}

---

## 5. Interfaces & Adapters

#### ID: SDS-INT-<ID>

**DESCRIPTION**
[[INTERFACE_DESCRIPTION]]

**TRACE**
- [[TRACE_SRS]]
- [[TRACE_FR]]
- [[TRACE_NFR]]
- [[TRACE_BA]]

---

## 6. Cross-Cutting Concerns

#### ID: SDS-XCUT-<ID>

**DESCRIPTION**
[[XCUT_DESCRIPTION]]

**TRACE**
- [[TRACE_NFR]]

---

## 7. Error Handling Strategy

#### ID: SDS-ERR-<ID>

**DESCRIPTION**
[[ERROR_HANDLING_DESCRIPTION]]

**TRACE**
- [[TRACE_SRS]]
- [[TRACE_FR]]
- [[TRACE_NFR]]
- [[TRACE_BA]]

---

## 8. Deployment & Operational Design

#### ID: SDS-OPS-<ID>

**DESCRIPTION**
[[OPERATIONAL_DESCRIPTION]]

**TRACE**
- [[TRACE_NFR]]

---

## Appendix A. Traceability Policy (Informative)

> This appendix declares how this SDS participates in traceability
> and verification processes. It does not define design content.

[[TRACEABILITY_POLICY]]

---

## Appendix B. Authoring and Structural Constraints (Informative)

- Section hierarchy and numbering are fixed.
- All design items MUST declare an ID.
- Free-form narrative outside defined fields is not allowed.

---

## Appendix C. Notes
