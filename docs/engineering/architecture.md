# Architecture

> **Language:** en
> **Status:** template scaffold, not completed documentation.

---

## Writing Method

- Describe the implemented architecture, not an intended design.
- Source claims from repository structure, runtime entry points, configuration, and tests.
- Keep diagrams synchronized with real module and deployment boundaries.
- Record unknown or undecided areas as `Pending implementation`.
- Avoid tool-specific workflow references.

---

## System Overview

{One paragraph describing what the system does and the high-level runtime shape.}

---

## Context Diagram

```mermaid
flowchart LR
  User["{user or external actor}"] --> System["{system name}"]
  System --> External["{external system or service}"]
```

---

## Runtime Components

### {component-name}

- **Responsibility:** {responsibility}
- **Runtime / Technology:** {runtime-or-framework}
- **Location:** `{path}`
- **Notes:** {important behavior, ownership, lifecycle, or operational detail}

---

## Module Boundaries

### {module-name}

- **Owns:** {owned behavior or data}
- **Depends on:** {dependencies}
- **Location:** `{path}`
- **Boundary notes:** {what should or should not cross this boundary}

---

## Data Flow

{Step-by-step description of the main implemented request, job, or user flow.}

```mermaid
sequenceDiagram
  participant A as {actor}
  participant B as {component}
  participant C as {component}
  A->>B: {request}
  B->>C: {operation}
  C-->>B: {result}
  B-->>A: {response}
```

---

## Data Model And Storage

### {entity-name}

- **Stored in:** {database, collection, file, or service}
- **Defined in:** `{path}`
- **Notes:** {fields, lifecycle, ownership, retention, or consistency details}

---

## External Integrations

### {integration-name}

- **Used for:** {purpose}
- **Configuration source:** `{path or env var}`
- **Failure behavior:** {behavior when unavailable, slow, or partially degraded}
- **Operational notes:** {timeouts, retries, rate limits, ownership, or support details}

---

## Key Decisions

### {decision}

- **Status:** {implemented | pending | deprecated}
- **Evidence:** `{source path}`
- **Rationale:** {why this decision exists}
- **Tradeoffs:** {important alternatives, constraints, or caveats}

---

## Constraints And Non-Goals

- {Implemented architectural constraint or non-goal.}
