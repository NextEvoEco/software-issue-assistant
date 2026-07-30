# Architecture

> **Template status:** structural scaffold, not published content. See
> [README.md](README.md) for the rules on filling `{placeholder}` markers with verified,
> real information. Diagram the actual code, not the intended design.

---

## System Overview

{One paragraph: what problem the system solves and the shape of the solution — enough
for a new contributor to orient before reading a single file.}

> Add an architecture diagram once there is a real system to diagram. Prefer a Mermaid
> diagram (renders directly in Markdown) over a static image so it stays easy to update:
>
> ```mermaid
> flowchart LR
>   Client --> API --> Store[(Data Store)]
> ```
>
> Replace the placeholder nodes above with the real components once they exist.

---

## Components

> One row per real, independently-deployable or independently-testable unit (a service,
> an app, a package). Pull this from the actual repository layout, not an intended one.

| Component | Responsibility | Key Technology | Location |
| --------- | --------------- | --------------- | -------- |
| {name} | {one line} | {e.g. framework/runtime} | `{path}` |

---

## Data Flow

{Narrative walkthrough of how a real request/operation moves through the components
listed above, end to end. Reference actual function/module names where it helps.}

---

## Data Model / Storage

> Only fill this in once real persistence exists. Describe actual entities/tables/schemas
> and where they're defined in code, not a hoped-for schema.

| Entity | Stored In | Defined In |
| ------ | --------- | ---------- |
| {name} | {e.g. table/collection/file} | `{path}` |

---

## Key Design Decisions

> Link to ADRs (Architecture Decision Records) if the project keeps them, or summarize
> the decision, the alternatives considered, and why here. Only record decisions that
> have actually been made and implemented.

* **{Decision}** — {why, in one or two sentences}. {Link to ADR if one exists.}

---

## External Dependencies & Integrations

> Third-party services or systems the architecture depends on at runtime (not build-time
> libraries — those belong in [02-tech-stack.md](02-tech-stack.md)).

| Dependency | Used For | Failure Behavior |
| ---------- | -------- | ------------------ |
| {service} | {one line} | {what happens if it's unavailable} |

---

## Known Constraints / Non-Goals

* {A real, current limitation of the architecture — not a hedge. Omit if none are known
  yet rather than inventing one.}
