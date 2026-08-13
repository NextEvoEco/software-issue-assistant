# User And Operator Guide

> **Language:** en
> **Status:** template scaffold, not completed documentation.

---

## Purpose

Use this directory for public user and operator documentation. These files should explain
how to install, configure, deploy, navigate, and use the implemented product.

---

## Writing Rules

- Fill placeholders only with verified information from source code, configuration,
  package manifests, runtime behavior, screenshots, or actual commands.
- Do not document planned behavior as shipped behavior.
- If a section does not apply, write `Not applicable: {reason}`.
- If a section is not known yet, leave the placeholder and write `Pending implementation`.
- Prefer repeatable sections and short lists over tables when content may become long,
  conditional, or multi-option.
- Remove instructional blockquotes only after replacing them with real content.

---

## Files

| File                                   | Purpose                                                             |
| -------------------------------------- | ------------------------------------------------------------------- |
| [installation.md](installation.md)     | Local installation and first-run setup.                             |
| [configuration.md](configuration.md)   | Configuration files, environment variables, and service setup.      |
| [deployment.md](deployment.md)         | Deployment options, runtime processes, health checks, and recovery. |
| [user-guide.md](user-guide.md)         | Product usage, workflows, troubleshooting, and help.                |
| [repo-structure.md](repo-structure.md) | Repository layout and navigation.                                   |

---

## Completion Checklist

- [ ] Commands have been run successfully against the current repository.
- [ ] Links point to existing files or intentionally external references.
- [ ] Screenshots or UI descriptions match the current product.
- [ ] Placeholders are replaced or explicitly marked as pending.
- [ ] Long instructions are written as sections or steps, not dense tables.
