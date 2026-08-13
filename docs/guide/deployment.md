# Deployment

> **Language:** en
> **Status:** template scaffold, not completed documentation.

---

## Writing Method

- Document only deployment paths that exist or have explicit repository support.
- Use real commands, config paths, service files, and expected outputs.
- Keep deployment options as sections, not tables, because each option usually has
  different prerequisites, tradeoffs, and verification steps.
- Mark unsupported deployment paths as `Not applicable: {reason}`.
- Separate local, container, and production deployment only when those paths exist.

---

## Deployment Status

{Summary of supported deployment modes and unsupported modes.}

---

## Deployment Option: {option-name}

### Use When

{When this deployment option is appropriate.}

### Prerequisites

- {required tool, account, host capability, or config}

### Build

```bash
{build-command}
```

Expected result: {artifact, directory, image, or log output}

### Configure

{Configuration required for this deployment mode. Link to [configuration.md](configuration.md)
when appropriate.}

### Start

```bash
{startup-command}
```

Expected result: {process state, URL, log output, or service status}

### Verify

```bash
{health-check-command}
```

Expected result: {verified healthy output}

### Stop Or Roll Back

```bash
{stop-or-rollback-command}
```

Expected result: {safe shutdown or rollback confirmation}

---

## Process Management

### {process-name}

- **Manager:** {systemd | supervisor | container runtime | process manager}
- **Config path:** `{path}`
- **Start command:** `{command}`
- **Restart behavior:** {policy}
- **Logs:** `{path or command}`

---

## Health Checks And Monitoring

### {check-name}

- **Command / URL:** `{command or URL}`
- **Expected result:** {healthy output}
- **Failure action:** {operator response}

---

## Backup And Recovery

### {data-category}

- **What to back up:** `{path or service}`
- **Backup command:** `{command}`
- **Restore command:** `{command}`
- **Verification:** {how to prove restore succeeded}

---

## Troubleshooting

### {symptom}

- **Likely cause:** {cause}
- **Fix:** {steps or command}
- **Verify:** {expected healthy result}

---

## Deployment Checklist

### Before Deployment

- [ ] {verified pre-deployment check}

### After Deployment

- [ ] {verified post-deployment check}

---

## Next Steps

- Learn how to use the deployed system: [user-guide.md](user-guide.md)
