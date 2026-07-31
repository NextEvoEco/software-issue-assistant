# Architecture

System overview, components, data flow, and design decisions for Software Issue Assistant.

---

## System Overview

Software Issue Assistant helps support engineers retrieve evidence-backed answers to software problems. When a user describes a problem (e.g., "dashboard timeout after upgrade"), the system searches through uploaded documents (tickets, logs, wiki pages), identifies relevant evidence, and returns a structured Problem Trace answer with diagnosis method, cause, solution, and citations. Every claim is traced back to its source document, and users provide feedback to improve future answers.

---

## Architecture Diagram

```mermaid
graph TB
    subgraph Client["Frontend (React SPA)"]
        UI["Chat UI<br/>Dashboard<br/>Upload UI"]
    end
    
    subgraph API["Backend API (FastAPI)"]
        Auth["Authentication<br/>(JWT)"]
        Chat["Chat Handler<br/>(Conversation)"]
        File["File Upload<br/>Processing"]
        Rating["Rating & Assessment<br/>Handler"]
        Issue["Issue Creation<br/>Handler"]
    end
    
    subgraph Processing["Processing & Retrieval"]
        Parser["Document Parser<br/>(PyPDF)"]
        Embed["Embedding Service<br/>(OpenAI/Anthropic)"]
        Retriever["Vector Retrieval<br/>(Chroma)"]
        LLM["LLM Provider<br/>(OpenAI/Anthropic)"]
    end
    
    subgraph Storage["Storage & Index"]
        DB["SQLite/PostgreSQL<br/>(User, Conversation, Feedback)"]
        VectorDB["Vector Index<br/>(Chroma)"]
        FileStore["File Store<br/>(uploads/)"]
    end
    
    UI -->|HTTP/HTTPS| Auth
    UI -->|HTTP/HTTPS| Chat
    UI -->|HTTP/HTTPS| File
    UI -->|HTTP/HTTPS| Rating
    UI -->|HTTP/HTTPS| Issue
    
    File --> Parser
    Parser --> Embed
    Embed --> VectorDB
    
    Chat --> Retriever
    Retriever --> VectorDB
    Chat --> LLM
    
    Auth --> DB
    Chat --> DB
    Rating --> DB
    Issue --> DB
    
    File --> FileStore
```

---

## Components

| Component             | Responsibility                                                                  | Key Technology                                      | Location                                          |
| --------------------- | ------------------------------------------------------------------------------- | --------------------------------------------------- | ------------------------------------------------- |
| **Frontend SPA**      | Chat UI, document upload, feedback rating, issue creation                       | React 18, TypeScript, Vite, TanStack Query, Zustand | `src/frontend/`                                   |
| **Backend API**       | Authentication, chat handling, file processing, rating/feedback, issue creation | FastAPI, SQLAlchemy, Pydantic, Alembic              | `src/backend/app/`                                |
| **Document Parser**   | Extract text from PDF files                                                     | PyPDF                                               | `src/backend/app/services/document_parser.py`     |
| **Embedding Service** | Generate vector embeddings for document segments                                | OpenAI or Anthropic APIs                            | `src/backend/app/services/embeddings.py`          |
| **Vector Retrieval**  | Search similar document segments by embedding                                   | ChromaDB                                            | `src/backend/app/services/retrieval.py`           |
| **LLM Service**       | Generate Problem Trace answers with citations                                   | OpenAI or Anthropic APIs                            | `src/backend/app/services/llm_provider.py`        |
| **Database**          | Store users, conversations, feedback, ratings, issues                           | SQLite (local) or PostgreSQL (production)           | `src/backend/app.db` or configured `DATABASE_URL` |
| **Vector Index**      | Persist embeddings and document segments                                        | ChromaDB                                            | `src/backend/chroma/`                             |

---

## Data Flow

### 1. Document Upload & Indexing

```
User: Upload PDF
  ↓
Frontend: POST /api/files (multipart)
  ↓
Backend: app/routes/files.py::upload_files()
  ↓
Parser: Extract text → app/services/document_parser.py
  ↓
Embedder: Generate vectors → OpenAI embeddings
  ↓
Vector Index: Store segments + embeddings → ChromaDB
  ↓
Database: Store file metadata → SQLAlchemy models
  ↓
User: File status = "ready" (polling GET /api/files/{id}/status via SSE)
```

### 2. Chat Consultation

```
User: "Why did dashboard timeout after upgrade?"
  ↓
Frontend: POST /api/chat (with message, conversationId)
  ↓
Backend: app/routes/chat.py::chat_endpoint()
  ↓
Retriever: Search vectors → ChromaDB.search() with similarity filter
  ↓
Assembler: Aggregate evidence from top-K segments
  ↓
LLM: Generate answer with citations → OpenAI/Anthropic completion
  ↓
Response: Return structured answer with answerId + citation list
  ↓
Database: Save conversation turn → SQLAlchemy
  ↓
User: Sees answer with evidence links; can rate
```

### 3. Feedback & Rating

```
User: Rate answer 8/10, tag "incomplete"
  ↓
Frontend: POST /api/answers/{answerId}/rating
  ↓
Backend: app/routes/feedback.py::submit_rating()
  ↓
Validator: Check idempotency (one rating per user per answer)
  ↓
Database: Save rating + tags + comment → feedback table
  ↓
Worker: Enqueue async assessment job → app/workers/assessment_worker.py
  ↓
Assessment: AI evaluates relevance, accuracy, completeness, etc.
  ↓
Result: Stored in assessment table; returned via GET /api/answers/{answerId}/assessment
  ↓
User: Sees assessment scores (audit signal only; does not change retrieval)
```

### 4. Issue Creation

```
User: Click "Create Issue" from an answer
  ↓
Frontend: GET /api/answers/{answerId}/issue-preview (auto-filled form)
  ↓
User: Edit title, type (bug/feature), severity; submit
  ↓
Frontend: POST /api/answers/{answerId}/issues
  ↓
Backend: app/routes/issues.py::create_issue()
  ↓
Generator: Create stable issue ID (ISS-#####) → UUIDv4 + sequential
  ↓
Snapshot: Capture answer snapshot + evidence links (immutable reference)
  ↓
Database: Save issue record with owner, answerId, source fields
  ↓
Response: Return ISS-##### + issue details
  ↓
User: Toast confirmation; issue created without modifying original answer
```

---

## Data Model / Storage

### Database Schema

| Entity               | Stored In                  | Defined In               | Key Fields                                                                            |
| -------------------- | -------------------------- | ------------------------ | ------------------------------------------------------------------------------------- |
| **User**             | `users` table              | `app/domain/user.py`     | id, email, password_hash, created_at                                                  |
| **File**             | `files` table              | `app/domain/document.py` | id, owner_id, filename, status, upload_path, created_at                               |
| **FileSegment**      | `file_segments` table      | `app/domain/document.py` | id, file_id, text, offset, embedding_id                                               |
| **Conversation**     | `conversations` table      | `app/domain/chat.py`     | id, owner_id, title, created_at                                                       |
| **ConversationTurn** | `conversation_turns` table | `app/domain/chat.py`     | id, conversation_id, role (user/assistant), content, answer_id                        |
| **Answer**           | `answers` table            | `app/domain/chat.py`     | id, turn_id, answer_snapshot (JSON: content, confidence, citations)                   |
| **Feedback**         | `feedback` table           | `app/domain/feedback.py` | id, answer_id, owner_id, rating, tags, comment, created_at                            |
| **Assessment**       | `assessments` table        | `app/domain/feedback.py` | id, feedback_id, status, scores (overall, relevance, accuracy, etc.), notes           |
| **Issue**            | `issues` table             | `app/domain/issue.py`    | id (ISS-#####), answer_id, owner_id, title, type, severity, fields (JSON), created_at |

### Vector Index (ChromaDB)

- **Collection:** `documents` — stores file segments with metadata
- **Fields:** `document` (text), `embedding` (vector), `metadata` (file_id, segment_id, owner_id)
- **Index type:** Cosine similarity for semantic search

---

## Key Design Decisions

* **Owner-Scoped Isolation** — All data (files, conversations, issues) is scoped to the logged-in user. No cross-user visibility. This ensures multi-tenant safety without complex permission models.

* **Immutable Answer Snapshots** — When a user rates an answer or creates an issue, the system captures a snapshot of the answer (content, citations, confidence) at that moment. This preserves traceability and prevents later LLM changes from invalidating feedback or issues. ([Evidence](../../.devflow/evidence/o05/e01-feedback-domain-and-audit.md))

* **Separating Assessment from Retrieval** — AI assessment scores (relevance, accuracy, completeness) are audit signals only and never change retrieval ranking or vector search. This prevents feedback loops and keeps the system's reasoning transparent.

* **Async Assessment** — After a user submits a rating, an async worker evaluates the answer against the original query. If the worker fails, the user's rating is preserved; the user is not blocked. This ensures user feedback capture even if AI scoring has issues.

* **Idempotent Feedback** — Users can re-rate the same answer multiple times; the system returns the same feedback row. This prevents accidental duplicate feedback rows and allows users to correct their rating.

* **Multi-Provider LLM Support** — The system can swap between OpenAI and Anthropic via environment variable. Both are tested; either can serve as fallback if one has issues. ([Evidence](../../.devflow/evidence/o04/e01-conversation-system-design.md))

---

## External Dependencies & Integrations

| Dependency        | Used For                                        | Failure Behavior                                                                                                         |
| ----------------- | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| **OpenAI API**    | Embeddings, chat completion, assessment scoring | Chat returns `no_results`; new files cannot be indexed. Existing cached answers still work.                              |
| **Anthropic API** | (Optional) Alternative chat completion          | Falls back to OpenAI or returns LLM unavailable error                                                                    |
| **PostgreSQL**    | (Optional, Production) Persistent data storage  | Defaults to SQLite; in production, DB unavailability blocks login and chat.                                              |
| **ChromaDB**      | (Optional) Vector storage and semantic search   | Without ChromaDB, system cannot retrieve evidence; chat returns no results. Falls back to exact keyword match if needed. |

---

## Known Constraints

* **No Real-Time Collaboration** — Conversations are single-user; multiple users editing the same conversation concurrently will see stale data.
* **File Size Limit** — Max 20 MB per file (set in config). Large knowledge bases require multiple uploads.
* **Vector DB Cold Start** — First index build is slow; subsequent queries are fast.
* **Python 3.13 + ChromaDB** — Native build dependency issue on Windows; recommend Python 3.12 or skip ChromaDB for now.
* **No GraphQL** — API is REST only; no federation or query optimization layers.
