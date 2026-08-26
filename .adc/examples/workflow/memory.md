---
meta:
  type: memory
  id: "memory"
  title: "Execution Memory"
  status: "active"
  created: "2026-08-01"
  updated: "2026-08-01"
refs:
  primary: ".adc/memory.md"
  related: []
relations:
  supersedes: []
  superseded_by: null
---

# Execution Memory

---

## When To Write Here

- durable constraints
- non-obvious repository facts
- recurring caveats
- useful cross-session handoff notes
- durable UI design decisions or approved deviations not obvious from `docs/design/`

---

## Entry Format

```text
## YYYY-MM-DD - Short Title

- Type: constraint | caveat | handoff | decision | other
- Scope: {what this affects}
- Detail: {durable fact}
- Source: {how it was learned}
```

---

## Entries

## 2026-08-01 - Authentication Is Required For Core Features

- Type: constraint
- Scope: protected routes and protected APIs
- Detail: Core issue search and answer workflows require an authenticated user context.
- Source: `docs/formulation/objectives/o01-authentication-baseline.md`
