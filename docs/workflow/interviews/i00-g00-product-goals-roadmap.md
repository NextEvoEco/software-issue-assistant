---
meta:
  type: interview
  id: "i00-g00-product-goals-roadmap"
  title: "Goal Clarification: Software Issue Assistant Product Goals"
  category: "interview-goal"
  target: "goal"
  requirements_baseline: "not_applicable"
  track: "requirement + technical"
  status: "clarified"
  source: "file-based (g00-product-goals-roadmap.md)"
  author: "human user"
  generate: "Claude Haiku 4.5"
  created: "2026-08-14"
  updated: "2026-08-14"
  owner_role: "requirements-facilitator"
refs:
  target: "docs/formulation/goals/g00-product-goals-roadmap.md"
  primary: "docs/formulation/goals/g00-product-goals-roadmap.md"
  related:
    - ".adc/skills/interview/goal.md"
relations:
  supersedes: []
  superseded_by: null
---

# Interview: Goal Clarification — Software Issue Assistant Product Goals

---

## 1. Goal Of This Interview

Remove uncertainty about g00's technology decisions, feature boundaries, and system design to establish a clear, confirmed baseline before proceeding with version roadmap planning.

Key uncertainties addressed:
- Technology stack decisions (JWT, Email, Session storage, Audit logging)
- RAG field completeness and enrichment strategy
- Feature boundaries (clarification depth, confidence scoring, new question handling)
- Architecture for OSS self-deployment scenario

---

## 2. Context

**Project Type:** Open-Source Software (OSS)  
**Deployment Model:** User self-hosted (download and install locally)  
**Architecture:** Python 3.12 + FastAPI backend, React + TypeScript frontend, SQLite + ChromaDB  
**Primary Purpose:** AI-assisted software support consultation system with problem-centered retrieval and evidence-backed answers  
**Core Capability:** Support problem diagnosis → clarification → structured answer generation → feedback loop for knowledge enrichment

**RAG Foundation:** System built around 15 structured fields:
1. problem_description
2. observed_symptoms
3. problem_determination_method
4. special_environment
5. dependencies
6. suspected_cause
7. confirmed_cause
8. solution
9. workaround
10. verification
11. affected_version
12. fixed_version
13. impact
14. decision
15. missing_information

**Key Insight:** Uploaded documents often contain incomplete field coverage (e.g., Doc A: 4 fields, Doc B: 6 fields). Clarification process can supplement missing fields, creating a self-improvement cycle through enrichment tickets.

---

## 3. Questions And Answers

### Q1: Token Format Decision — JWT vs Opaque?

**Question:** For session management, should the system use JWT (stateless, distributed-friendly, no revocation) or Opaque tokens (stateful, immediate revocation, simpler)?

**Reason:** This is an architectural decision affecting AUTH-003 implementation, session storage design, and future scalability.

**Answer:** **Use JWT**

**Answered by:** user

**Rationale:** OSS self-deployment scenario favors JWT for stateless operation. Aligns with distributed-friendly architecture even in single-server deployments.

**Status:** answered

---

### Q2: Email Service Implementation

**Question:** Should the system implement Email service, and if so, how?

**Reason:** Email impacts AUTH-005 (password reset), FEEDBACK notifications, and external integration complexity.

**Answer:** **System includes Email service. Users configure SMTP server connection parameters (self-configuration model).**

**Answered by:** user

**Details:** 
- Email service is built-in system capability
- Configuration: users provide SMTP server hostname, port, credentials
- No external service dependency (SendGrid, etc.)
- Aligns with OSS self-deployment principle

**Status:** answered

---

### Q3: Session Storage Technology

**Question:** Should session data (login attempts, user state, session lifecycle) be stored in SQLite or Redis?

**Reason:** Session storage choice affects deployment complexity and operational requirements.

**Answer:** **Use SQLite**

**Answered by:** user

**Rationale:** 
- Consistent with existing SQLite infrastructure for structured storage
- OSS self-deployment requires no additional components
- Supports "works out of the box" principle
- Suitable for single-server and small-scale deployments

**Status:** answered

---

### Q4: Audit Logging (AUTH-007) Scope

**Question:** What should be the scope of audit logging for logins, account changes, and permission modifications?

**Reason:** Audit logging affects security posture, compliance considerations, and storage requirements.

**Answer:** **Three-part decision:**
1. **Retention period:** 90 days (auto-delete older records)
2. **Access control:** Admin only
3. **Recorded information:** timestamp, user, operation type, result (no IP, User-Agent)

**Answered by:** user

**Status:** answered

---

### Q5: Clarification Question Depth (SEARCH-002)

**Question:** How many rounds of clarification should the system ask before beginning retrieval?

**Reason:** Clarification depth directly impacts search quality and RAG field completeness.

**Answer:** **No limit on clarification rounds. Continue until all relevant RAG fields are sufficiently clear.**

**Answered by:** user

**Key Insight:** 
- Purpose: Ensure 15 RAG fields have complete, accurate information before retrieval
- Quality over brevity (complete data → better search results)
- Termination: When system judges context sufficient for reliable retrieval
- User agency: Users can skip clarification and proceed directly if desired
- Design goal: Each clarification round supplements missing or ambiguous fields

**Status:** answered

---

### Q6: Confidence Scoring (SEARCH-006)

**Question:** How should the system calculate and display answer confidence levels?

**Reason:** Confidence affects user trust in answers and search result quality perception.

**Answer:** **Three-part approach:**
1. **Calculation:** Average similarity score of retrieved fragments + result quantity weighting
   - Similarity > 0.8 → High confidence
   - Similarity 0.6-0.8 → Medium confidence
   - Similarity < 0.6 → Low confidence
2. **Display:** Percentage (0-100%) + visual indicator (color/icon)
3. **Warning threshold:** Display "low confidence" warning when average similarity < 0.6

**Answered by:** user

**Status:** answered

---

### Q7: New Question/Enrichment Ticket Flow (FEEDBACK-006)

**Question:** When clarification process reveals new RAG fields missing from original documents, how should they be incorporated?

**Reason:** This determines whether the system can self-improve through user interactions.

**Answer:** **Automatic enrichment ticket creation:**

When clarification reveals new field data:
1. System automatically creates enrichment ticket
2. Ticket records: supplemented fields + source document reference
3. Status: "pending verification" (Admin can review)
4. Result: Original document updated from (e.g., 8 fields) → (e.g., 12 fields)
5. Benefit: Next similar query retrieves richer document with more complete information

**Example:**
```
Original: Doc covers [problem_description, symptoms, environment, dependencies] = 4 fields
Clarification reveals: [affected_version, fixed_version, impact, decision] = 4 new fields
→ Enrichment ticket created
→ Doc updated: 4 + 4 = 8 fields
→ Self-improvement cycle activated
```

**Answered by:** user

**Purpose:** Create continuous knowledge enrichment loop without explicit new-problem creation

**Status:** answered

---

## 4. Confirmed Facts

✅ **Architecture & Deployment:**
- OSS self-hosted deployment model
- SQLite for session storage and structured data
- JWT tokens for stateless authentication
- Self-configurable SMTP for email (no external dependency)

✅ **RAG System Design:**
- Built around 15 structured fields (problem_description through missing_information)
- Documents often incomplete; clarification supplements missing fields
- Auto-enrichment tickets created when new fields identified during clarification
- Self-improvement cycle: clarification → enrichment → richer future searches

✅ **Authentication & Security:**
- JWT-based session management
- Audit logging: 90-day retention, Admin-only access, basic info only (no IP/UA)
- Password security: bcrypt hashing, verification without plaintext

✅ **Search Quality:**
- Clarification depth: no limit, quality-focused (complete fields vs. brief conversation)
- Confidence scoring: average similarity (0.6 threshold) + visual indicators
- User can skip clarification if needed

✅ **Feedback & Learning:**
- New questions → enrichment tickets (not standalone new problems)
- Enrichment tickets: pending verification, then merged into RAG documents
- Creates sustainable knowledge growth mechanism

---

## 5. Remaining Unknowns

- **Q8.1:** Trace Tree visualization — are there specific expand/collapse interaction requirements?
- **Q8.2:** File deletion — soft-delete recovery window and retention policy?
- **Q8.3:** AI self-assessment scoring — scale for 5 quality dimensions (1-5? Percentage? Other)?
- **Version roadmap specifics** — to be determined in separate planning session after g00 confirmed

---

## 6. Outcome

**Result:** ready_for_intent

**Path Forward:**

1. ✅ **Update g00-product-goals-roadmap.md** with confirmed decisions (this session)
2. ✅ **Publish this interview record** to freeze clarifications
3. ⏳ **Create V1-V5 version roadmap** based on confirmed g00 scope
4. ⏳ **Create intent artifact** (i00 or later) once version roadmap is settled
5. ⏳ **Create objective artifacts** (o00-o04 or similar) per version

**Why ready for intent:**
- Core architectural decisions confirmed
- Feature boundaries clarified
- Technology stack decisions locked
- RAG design (15-field model + self-enrichment) confirmed
- No blocking unknowns remain for intent/objective creation

---

## 7. Notes

**Decision Rationale Summary:**

1. **OSS Self-Deployment** is the unifying design principle: all decisions favor "works locally, no external dependencies, user-friendly setup"
   - SQLite (not Redis) ✓
   - Self-configurable SMTP (not SaaS email) ✓
   - JWT stateless (no session server needed) ✓

2. **RAG Quality Over Brevity:** Clarification process prioritizes complete field coverage. This is a deliberate shift from "quick Q&A" to "thorough problem analysis" — reflects the system's purpose as a diagnostic tool, not a chatbot.

3. **Self-Improvement Through Enrichment:** New questions create enrichment tickets, not new problems. This prevents duplicate tracking while enabling knowledge growth. Aligns with OSS community-driven improvement model.

4. **Confidence is Transparent:** Users see confidence scores (similarity-based) with clear visual cues. Honest about search quality helps users calibrate trust appropriately.

---

**Deferred Decisions (Q8.1-Q8.3):**
These are valid but not blocking g00 clarification. Can be addressed in later interview sessions focused on specific feature areas (UI, Trace visualization, Feedback scoring rubric).

---

**Interview Metadata:**
- Duration: 7 questions across 1 session
- Interviewer approach: Requirement-first with impact analysis per question
- Confirmation method: User-provided answers; no deferred decisions
- Status: All critical g00 questions answered; ready to formalize with intent/objective

