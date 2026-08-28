# Engineering Documentation

> **Language:** en
> **Status:** template scaffold, not completed documentation.

---

## Purpose

Use this directory for public engineering documentation that describes the implemented
system. Keep these files factual, source-backed, and suitable for human readers.

---

## Writing Rules

- Fill placeholders only with verified information from source code, configuration,
  dependency manifests, runtime behavior, or CI configuration.
- Do not document planned behavior as implemented behavior.
- If a section does not apply, write `Not applicable: {reason}`.
- If a section is not known yet, leave the placeholder and write `Pending implementation`.
- Keep examples, commands, endpoint shapes, and diagrams aligned with the current repository.
- Remove instructional blockquotes only after replacing them with real content.

---

## Files

| File                                   | Purpose                                                            |
| -------------------------------------- | ------------------------------------------------------------------ |
| [architecture.md](architecture.md)     | System structure, runtime boundaries, components, and data flow.   |
| [stack.md](stack.md)                   | Languages, frameworks, dependencies, tools, storage, and services. |
| [api.md](api.md)                       | Implemented API or public interface contract.                      |
| [testing.md](testing.md)               | Test levels, commands, coverage expectations, and CI gates.        |
| [dependencies.md](dependencies.md)     | Manifests, version pinning strategy, and prohibited dependencies.  |
| [conventions.md](conventions.md)       | Lint, format, type-check, layering, naming, and secret handling.   |
| [repo-structure.md](repo-structure.md) | Repository layout and directory ownership.                         |

---

## Completion Checklist

- [ ] Every placeholder is replaced or explicitly marked as pending.
- [ ] Every claim is backed by current repository evidence.
- [ ] Diagrams match implemented boundaries.
- [ ] Commands have been run successfully against the current repository.
- [ ] Links point to existing files or intentionally external references.
