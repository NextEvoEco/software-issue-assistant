# User Guide

> **Audience:** end users and operators of the built application — not necessarily developers.
> **Purpose:** teach someone how to install, configure, deploy, and use the product.

---

## Template Status

Every file in this directory is a **structural scaffold**, not published content. Headings and
`{placeholder}` markers define what a complete public user guide should cover. They must be filled
in only once there is a real, working system to describe.

### Rules For Filling These Templates

* Source every fact from the actual repository: real package manifests, real config code, real
  commands you have actually run, real screenshots of the actual UI. Never invent a command,
  path, flag, endpoint, or version number.
* If a section does not apply to this project (e.g., there is no container deployment path),
  say so explicitly rather than deleting the section silently — write `Not applicable: {why}`.
* If something the section asks for does not exist yet, leave the placeholder and note
  `Pending implementation` rather than fabricating it.
* Keep instructional `>` guidance blockquotes until the section is actually filled in; remove a
  guidance blockquote only once real content has replaced it.
* Verify every command and code sample actually runs against the current repository before
  publishing.

---

## Reading Order

| #   | File                                       | Covers                                                 |
| --- | ------------------------------------------ | ------------------------------------------------------ |
| 1   | [01-installation.md](01-installation.md)   | Getting the project running locally for the first time |
| 2   | [02-configuration.md](02-configuration.md) | Environment variables, config files, external services |
| 3   | [03-deployment.md](03-deployment.md)       | Running the system beyond a local dev machine          |
| 4   | [04-user-guide.md](04-user-guide.md)       | Using the finished product's features                  |

Add new numbered files here as the product grows (e.g., a dedicated troubleshooting or FAQ
guide) and update this table to match.
