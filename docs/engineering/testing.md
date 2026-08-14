# Testing Strategy

> **Language:** en
> **Status:** template scaffold, not completed documentation.

---

## Writing Method

- Describe tests that exist and can be run.
- Source commands from package scripts, task runners, CI files, or documented tooling.
- Do not describe aspirational test levels as implemented.
- Keep coverage thresholds aligned with enforced configuration.
- Mark unavailable test layers as `Not applicable: {reason}` or `Pending implementation`.

---

## Test Levels

### {test-level}

- **Scope:** {what this test level covers}
- **Location:** `{path}`
- **Tooling:** {tooling}
- **Status:** {implemented | pending | not applicable}
- **Notes:** {fixtures, boundaries, reliability concerns, or when to add new coverage}

---

## Running Tests Locally

```bash
{real command}
```

---

## Test Data And Fixtures

{Where fixtures live, how test data is created, and cleanup rules.}

---

## Coverage Expectations

### {metric-name}

- **Threshold:** `{threshold}`
- **Enforced by:** {tool or CI gate}
- **Source:** `{config path}`
- **Notes:** {scope, exclusions, or reason for the threshold}

---

## CI Gates

### {check-name}

- **Command / Workflow:** `{command or workflow}`
- **Blocks merge:** {yes | no}
- **Source:** `{path}`
- **Notes:** {trigger, required environment, artifact output, or failure handling}

---

## Manual Verification

### {area}

- **Procedure:** {steps or checklist reference}
- **Required when:** {condition}
- **Evidence:** {screenshot, log, report, or reviewer note}

---

## Known Gaps

- {Current, verified test gap and expected follow-up.}
