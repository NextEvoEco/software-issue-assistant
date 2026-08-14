---
title: Source Code Generation Rules
version: 1.0
extends: base.md
---

# Source Code Generation Rules

> This file extends base.md with source code-specific rules.
> All base rules (BD, CN, TR, AR) apply with CODE- prefix.

This rule file applies the base execution rules to source code generation.

## SRC: Source Integrity
> Source output and task-scope integrity

- CODE-SRC-C01: Source generation MUST modify only source, configuration, or migration paths
  explicitly declared by the active task and Execution Task Boundary.
- CODE-SRC-C02: Source generation MUST NOT modify specifications, test code, or task evidence;
  those outputs belong to separate stages.
- CODE-SRC-C03: Generated source MUST preserve confirmed interfaces, contracts, and engineering
  conventions unless the active task explicitly authorizes the change.
- CODE-SRC-P01: Missing or ambiguous engineering context MUST be reported as blocked; it MUST NOT
  be inferred from the generated implementation.
