# Testing Strategy

> **Template status:** structural scaffold, not published content. See
> [README.md](README.md) for the rules on filling `{placeholder}` markers with verified,
> real information. Describe the tests that actually exist and actually run in CI — not
> an aspirational test pyramid.

---

## Test Levels

| Level | Scope | Location | Tooling |
| ----- | ----- | -------- | ------- |
| {e.g. Unit} | {what it covers} | `{real path}` | `{real framework}` |
| {e.g. Integration} | {what it covers} | `{real path}` | `{real framework}` |
| {e.g. End-to-End} | {what it covers} | `{real path}` | `{real framework}` |

> Only include the levels that actually have tests today. Add a row when a new level is
> introduced rather than pre-declaring an empty one.

---

## Running Tests Locally

```bash
{the real command(s) a contributor runs, per test level above}
```

---

## Coverage Expectations

{Real, enforced coverage threshold if one exists (and where it's configured), or "Not
currently enforced."}

---

## CI Testing Gates

{What actually blocks a merge in CI today — pulled from the real CI config file, not from
intent.}

---

## Known Gaps / Future Work

* {A real, current gap in test coverage — omit rather than inventing one if none are known.}
