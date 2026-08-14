# API Reference

> **Language:** en
> **Status:** template scaffold, not completed documentation.

---

## Writing Method

- Document only implemented API surfaces.
- Source endpoint details from route definitions, schemas, tests, and observed runtime behavior.
- Do not include planned endpoints.
- Use concrete request and response examples from real behavior.
- Mark sections as `Not applicable: {reason}` when the project has no API surface.

---

## Status

{Not applicable: no public API exists yet | Implemented API surface summary}

---

## Authentication

{Authentication mechanism, credential format, token/session behavior, and how callers obtain credentials.}

---

## Base URLs

### {environment-name}

- **Base URL:** `{base-url}`
- **Source:** `{source file, config, or deployment reference}`

---

## Versioning

{Versioning scheme, compatibility policy, and where breaking changes are announced.}

---

## Endpoints

> Repeat this section for each implemented endpoint.

### `{METHOD} {path}`

{One-sentence purpose.}

**Authentication:** {required | optional | none}

**Request Parameters:**

#### `{parameter-name}`

- **Location:** `{path | query | header | body}`
- **Type:** `{type}`
- **Required:** `{yes | no}`
- **Description:** {description}

**Request Body:**

```json
{request-body-example-or-null}
```

**Success Response:**

```json
{success-response-example}
```

**Error Responses:**

#### `{status}` `{error-code}`

{Condition that triggers the error and how callers should respond.}

---

## Error Format

```json
{shared-error-response-shape}
```

---

## Rate Limits

{Rate limits, throttling behavior, retry headers, or `None currently enforced`.}

---

## Examples

```bash
{real curl or client command}
```
