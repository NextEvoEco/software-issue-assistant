# User Guide

How to use the Software Issue Assistant to find answers to software support problems.

---

## Overview

The Software Issue Assistant helps support engineers turn scattered issue documents (tickets, logs, meeting notes, wiki pages) into diagnosed, evidence-backed solutions. You describe a problem; the system retrieves relevant evidence from your uploaded documents and returns a structured answer with diagnosis method, cause, workaround, solution, and supporting citations.

**Target Users:** Field Application Engineers, Customer Technical Support, Solution Engineers, Product Support Engineers

---

## Getting Started

### Access The Application

**URL:** `http://localhost:5173` (local development) or your deployed URL

### Main Pages

| Page      | Route                       | Purpose                                          |
| --------- | --------------------------- | ------------------------------------------------ |
| Login     | `/`                         | Authenticate with email and password             |
| Dashboard | `/dashboard`                | Upload documents and manage your knowledge base  |
| Chat      | `/chat`                     | Ask problems and receive evidence-backed answers |
| History   | `/chat?id={conversationId}` | Review past consultations                        |

---

## Core Features

### 1. Sign Up & Login

**What it does:** Create an account and authenticate to access your personal knowledge base.

**Steps:**

1. Navigate to [http://localhost:5173](http://localhost:5173)
2. Click "Sign Up" and enter email and password (min 12 characters)
3. Verify email (or use "Sign In" if you already have an account)
4. Enter credentials to log in

**Security note:** Each user's data is isolated. You only see your own documents and consultations.

---

### 2. Upload Documents

**What it does:** Add evidence sources (tickets, logs, wiki pages, meeting notes) to your knowledge base.

**Steps:**

1. From dashboard, click "Upload Documents"
2. Select up to 5 files (PDF or text), max 20 MB each
3. Watch the progress bar: `upload` → `parsing` → `indexing` → `ready`
4. Once ready, files are searchable

**Example:** Upload a PDF of a customer ticket, changelog, and meeting notes about a "dashboard slowness" issue.

---

### 3. Ask Questions (Chat)

**What it does:** Describe a problem in natural language; get a structured Problem Trace answer.

**Steps:**

1. Click "New Conversation" (or continue an existing one)
2. Type your problem question, e.g., "Why did the dashboard get slower after the upgrade?"
3. Press Enter or click Send
4. The system searches your documents and returns an answer

**Response types you might see:**

- **Problem Trace Answer** — Structured result with symptoms, diagnosis method, cause, solution, verification, and supporting citations. Citation shows which document and line it came from.
- **Clarifying Question** — If context is incomplete, the system asks for details first instead of guessing.
- **No Results** — Your uploaded documents don't contain relevant evidence. Upload more documents and try again.

**Example response:**

```
Problem Trace Answer

Observed Symptoms:
  Dashboard performance degraded after upgrade to v3.2

Problem Determination Method:
  Analyzed query logs; found N+1 queries in user list view

Confirmed Cause:
  New analytics module iterates users without prefetch join

Solution:
  Apply hotfix PR #4521: add `.join(Profile).options(joinedload(...))` 
  or downgrade to v3.1.5

Verification:
  Page load time dropped from 3.2s to 0.8s

Supporting Evidence:
  - src/app/models.py line 142 (missing join)
  - performance-test-results.csv (timing before/after)
```

---

### 4. Rate Answers (Feedback)

**What it does:** Tell the system which answers were helpful and which need improvement.

**Steps:**

1. After receiving an answer, rate it on a scale of 1–10
2. Select up to 6 tags to categorize the issue: `incomplete`, `inaccurate`, `irrelevant`, `missing_evidence`, `unclear`, `other`
3. (Optional) Write a comment (max 500 chars) explaining your rating
4. Click Submit

**Why rate?** Your feedback helps the system improve and captures what guidance actually solved the problem.

---

### 5. Create Issues (Optional)

**What it does:** Turn unsatisfying answers into structured issues for your bug tracker.

**Steps:**

1. From a rated answer, click "Create Issue"
2. Edit the title, type, severity, and custom fields
3. The issue auto-prefills with:
   - Problem description (from your question)
   - Supporting evidence (citations from the answer)
   - Original query and chat link
4. Click Create

**Example:** If an answer says "likely cause is X" but you're unsure, create an issue to investigate further. Your feedback becomes traceable.

---

## Example Workflow

Typical support consultation:

```
1. Support engineer logs in and enters Chat
2. Customer calls: "Dashboard is timing out after latest patch"
3. Engineer types: "Dashboard times out 30 seconds after v2.5 upgrade, users report 504 gateway"
4. System returns answer from tickets + wiki:
   - Symptom: timeout
   - Diagnosis: found v2.5 release notes mention unsafe query in new dashboard module
   - Cause: confirmed — Query lacks index on user_id; N users = N queries
   - Solution: add index or downgrade to 2.4.9
   - Evidence: cited wiki page + performance test results
5. Engineer rates 9/10: "accurate and included workaround"
6. Engineer sends solution to customer (no more searching 5 different places)
```

---

## Tips and Best Practices

* **Upload comprehensive evidence** — The system can only answer from documents you upload. Include tickets, changelogs, wiki pages, and meeting notes.
* **Use specific problem descriptions** — "Login fails after upgrade" is better than "Something is broken." Include error messages, affected versions, and reproduction steps.
* **Tag feedback accurately** — Your ratings teach the system what kinds of answers are useful. Tag `incomplete` if the answer lacked evidence, not just because you disliked the tone.
* **Review citations** — Every claim in an answer includes a source. If the source doesn't actually say that, rate it `inaccurate`.
* **Create issues for gaps** — If the answer couldn't be found despite relevant documents, create an issue. This helps grow the knowledge base for similar future problems.

---

## Troubleshooting

| Problem                  | Likely Cause                           | Solution                                                                               |
| ------------------------ | -------------------------------------- | -------------------------------------------------------------------------------------- |
| Can't log in             | Email or password incorrect            | Use "Forgot Password" to reset, or sign up for a new account                           |
| Upload fails             | File too large or wrong format         | Check file is < 20 MB and is PDF or TXT format                                         |
| File stuck on "indexing" | System still processing                | Wait a few minutes; refresh the page. Check backend logs if it stays stuck.            |
| Answer says "No Results" | No relevant documents uploaded         | Upload related tickets, logs, or wiki pages and try again                              |
| Answer seems wrong       | System confused or missing context     | Rate it accurately (`inaccurate`, `incomplete`); create an issue; upload more evidence |
| Chat says "CORS error"   | Frontend and backend on different URLs | Check backend `.env`: `CORS_ORIGINS` must include your frontend URL                    |
| Can't submit rating      | Rate error                             | Reload the page and try again, or contact support                                      |

---

## Getting Help

* **Deployment issues** → [Deployment Guide](03-deployment.md)
* **Setup problems** → [Installation Guide](01-installation.md)
* **Configuration questions** → [Configuration Guide](02-configuration.md)
* **Technical details** → [Architecture](../tech/01-architecture.md) or [API Reference](../tech/03-api-reference.md)
* **Found a bug?** → Create an issue in the [GitHub repository](https://github.com/spark-tsai/software-issue-assistant/issues)
