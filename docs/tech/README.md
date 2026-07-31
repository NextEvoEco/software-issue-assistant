# Technical Documentation

> **Audience:** developers, contributors, and integrators — people reading or building on
> the source code, not end users of the finished product (see [../guide](../guide/) for
> that).
> **Purpose:** explain how the system is built, why it's built that way, and how to
> contribute to it.

---

## Template Status

Every file in this directory is a **structural scaffold**, not published content.
Headings and `{placeholder}` markers define what complete open-source technical
documentation should cover. Fill them in only once the real architecture, stack, and
processes they describe actually exist.

### Rules For Filling These Templates

* Source every claim from the actual source code, actual dependency manifests, and
  actual CI configuration — never from what the architecture "should" look like.
* If a described capability (e.g. a public API) does not exist yet, mark the section
  `Not applicable yet` rather than describing a planned design as if it ships today.
* Diagrams should reflect the real module boundaries in the repository. Regenerate them
  when the real structure changes — a stale diagram is worse than no diagram.
* Keep instructional `>` guidance blockquotes until a section is actually filled in.

---

## Reading Order

| #   | File                                             | Covers                                          |
| --- | ------------------------------------------------ | ----------------------------------------------- |
| 1   | [01-architecture.md](01-architecture.md)         | System overview, components, data flow          |
| 2   | [02-tech-stack.md](02-tech-stack.md)             | Languages, frameworks, and why they were chosen |
| 3   | [03-api-reference.md](03-api-reference.md)       | Public API / interface contract                 |
| 4   | [04-contributing.md](04-contributing.md)         | How to set up, branch, and submit changes       |
| 5   | [05-testing-strategy.md](05-testing-strategy.md) | How the project is tested and verified          |

Add new numbered files here as the project grows and update this table to match.
