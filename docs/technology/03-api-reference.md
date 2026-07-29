# API Reference

> **Template status:** structural scaffold, not published content. See
> [README.md](README.md) for the rules on filling `{placeholder}` markers with verified,
> real information. If the project has no public API yet, leave the top-level status line
> below as "Not applicable yet" and do not invent endpoints.

**Status:** {"Not applicable yet — no public API exists" or a summary of what surface this documents}

---

## Authentication

> Only fill in once real authentication exists. Describe the actual mechanism (API key
> header, OAuth, session cookie, etc.) and how to obtain credentials.

{real auth mechanism, or "None — the API is unauthenticated" if that is genuinely true and intentional}

---

## Base URL & Versioning

| Environment | Base URL |
| ----------- | -------- |
| {e.g. Local} | `{real URL}` |
| {e.g. Production} | `{real URL}` |

**Versioning scheme:** {e.g. URL path prefix, header — only if one actually exists}

---

## Endpoints

> Repeat this block once per real, implemented endpoint. Do not document planned
> endpoints here — track those in the project's issue tracker instead.

### `{METHOD} {/path}`

{One line: what it does.}

**Request:**

```json
{real request shape, or "No body" }
```

**Response `200`:**

```json
{real response shape}
```

**Errors:**

| Status | Meaning |
| ------ | ------- |
| `{code}` | {real condition that triggers it} |

---

## Error Handling Conventions

{The real, consistent error response shape used across the API, if one exists. State
"Not yet standardized" if it doesn't.}

---

## Rate Limiting

{Real limits, if any exist. State "None currently enforced" if that's accurate.}

---

## Changelog / Versioning Policy

{Where breaking changes are announced — e.g. a CHANGELOG.md — once that process exists.}
