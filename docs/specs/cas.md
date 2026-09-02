---
id: cas-software-issue-assistant-product-baseline
document: Coding Architecture Specification
version: 0.2.0
status: confirmed
requirements_baseline: srs
author: human user
generate: AI Model
owner_role: coding-architect
refs:
  objective: docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
  boundary: docs/workflow/boundaries/cas-b00-software-issue-assistant-product-baseline.md
  interview: docs/workflow/interviews/cas-i00-software-issue-assistant-product-baseline.md
  impact_report: null
  upstream: []
  primary: docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
  related:
    - docs/specs/srs.md
    - docs/specs/sds.md
    - docs/engineering/architecture.md
    - docs/engineering/stack.md
    - docs/engineering/api.md
    - docs/engineering/testing.md
    - docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
    - docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md
    - docs/workflow/interviews/cas-i01-llm-connection-model-configuration.md
    - docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md
    - docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md
trace_ids:
  - CAS-ARCH-001
  - CAS-ARCH-002
  - CAS-ARCH-003
  - CAS-MOD-001
  - CAS-MOD-002
  - CAS-MOD-003
  - CAS-MOD-004
  - CAS-MOD-005
  - CAS-MOD-006
  - CAS-MOD-007
  - CAS-MOD-008
  - CAS-CON-001
  - CAS-CON-002
  - CAS-CON-003
  - CAS-CON-004
  - CAS-CON-005
  - CAS-CON-006
  - CAS-CON-007
  - CAS-INT-001
  - CAS-INT-002
  - CAS-INT-003
  - CAS-INT-004
  - CAS-INT-005
  - CAS-ASSURE-001
created: 2026-08-27
updated: 2026-08-31
---

# Coding Architecture Specification（CAS）

> 產生邊界：`docs/workflow/boundaries/cas-b00-software-issue-assistant-product-baseline.md`
> 本文件必須維持在 target Boundary 內，並保留 Objective 與 related technical context refs。

> 本文件定義 Software Issue Assistant 的 programming architecture specification，焦點是 concrete implementation guardrails 與 technology-level architectural constraints。
>
> **CAS 主要範圍：**
> - Programming architecture constraints：technology-specific architectural boundaries
> - Concrete implementation patterns：framework-level implementation approach
> - Technology stack decisions：programming languages、frameworks、storage 與 external services
> - Integration architecture：language/runtime-level integration boundaries
> - Module organization：logical module responsibility 與 dependency direction
>
> **與其他 specification 的關係：**
> - SDS 提供 abstract design concepts；CAS 定義 coding architecture guardrails。
> - CIS 後續可定義 conceptual implementation decisions。
> - CSS 後續可定義 detailed code structure、file organization 與 syntax-level structure。
>
> 本 CAS 不定義 business requirements、abstract SDS design、CIS decision rationale 或 CSS file-level code structure。

---

## 變更紀錄

| 版本  | 日期       | 作者     | 說明                                                         |
| ----- | ---------- | -------- | ------------------------------------------------------------ |
| 0.1.0 | 2026-08-27 | AI Model | 依據 Objective 與 confirmed technical context 產生初版 CAS。 |
| 0.2.0 | 2026-08-31 | AI Model | 依據 `docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md` 與已 confirmed 的 Objective `o01-llm-connection-model-configuration`，新增 LLM Provider and Model Configuration 架構護欄：`CAS-MOD-008`、`CAS-CON-006`、`CAS-CON-007`、`CAS-INT-005`；並延伸既有 `CAS-ARCH-001`、`CAS-INT-002`、`CAS-ASSURE-001` 涵蓋多 provider family。既有 `cas-b00` 範圍內容與 Trace ID 保持不變。 |

---

## 1. 簡介

### 1.1 目的

本 CAS 定義 Software Issue Assistant 後續 implementation 必須遵循的 coding architecture constraints。它把 Objective 中已確認的 React + TypeScript SPA、Python 3.12 + FastAPI REST API、SQLite、ChromaDB、可設定的 AI provider（OpenAI、Claude、Ollama）、JWT 與 user-configured SMTP 轉換成 module boundary、dependency、integration、security 與 assurance guardrails。

### 1.2 範圍

本 CAS 涵蓋 frontend application boundary、backend API/service boundary、identity/account、file ingestion、Problem Trace retrieval/answer、feedback/enrichment、LLM provider/model configuration、storage、external adapters 與 operational guardrails。它不定義 concrete endpoint paths、database schemas、vector collection schemas、package/class/function/file structure、algorithms、test cases 或 deployment scripts。

### 1.3 定義、縮寫與術語

| 術語        | 說明                                                                            |
| ----------- | ------------------------------------------------------------------------------- |
| CAS         | Coding Architecture Specification。                                             |
| SPA         | Single-page application。                                                       |
| API service | FastAPI runtime 中承載 backend capabilities 的抽象服務邊界。                    |
| Adapter     | 封裝 external service 或 infrastructure interaction 的 architectural boundary。 |
| Guardrail   | 後續 implementation 必須遵循的可檢查約束。                                      |
| CSS         | Code Structure Specification；後續負責 detailed code structure。                |

### 1.4 參考

* `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
* `docs/workflow/boundaries/cas-b00-software-issue-assistant-product-baseline.md`
* `docs/specs/srs.md`
* `docs/specs/sds.md`
* `docs/engineering/architecture.md`
* `docs/engineering/stack.md`
* `docs/engineering/api.md`
* `docs/engineering/testing.md`
* `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
* `docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md`

### 1.5 文件概覽

第 2 節定義 architectural context。第 3 節定義 logical module structure。第 4 節定義 architectural constraints。第 5 節定義 interface architecture。CAS items 以 `CAS-*` IDs 表示，並保留 source trace。

---

## 2. Architectural Context

> 本節只描述 architectural scope 與 boundaries，不描述 implementation logic、design pattern 細節或 source code。

### 2.1 Context Overview

#### CAS-ARCH-001

**描述**
系統 coding architecture 以 self-hosted local-first web application 為邊界。Frontend 是 React + TypeScript SPA；backend 是 Python 3.12 + FastAPI REST API；structured data 使用 SQLite；vector retrieval 使用 ChromaDB；AI/embedding 使用可設定的 AI provider adapter（OpenAI、Claude、Ollama 三個初始 provider families，由 admin 設定 active provider/model）；mail delivery 使用 user-configured SMTP adapter。

**TRACE**
- Objective: `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`, `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
- Related SRS: `CON-STACK-001`, `NFR-PORT-001`, `CON-LLM-001`
- Related SDS: `SDS-DES-002`, `SDS-OPS-001`

---

### 2.2 Architectural Principles

#### CAS-ARCH-002

**描述**
Implementation architecture 必須遵循 bounded modules、backend-enforced authorization、explicit adapters、traceable evidence references、stateless backend conversation handling、local-first persistence 與 observable long-running operations。Frontend 可以維護 conversation context；backend 不得把 user conversation history 當成一般 persistent domain state。

**TRACE**
- Objective: `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
- Related SRS: `FR-SEARCH-008`, `NFR-SEC-001`, `NFR-PERF-001`, `CON-DATA-001`
- Related SDS: `SDS-DES-001`, `SDS-XCUT-001`, `SDS-XCUT-002`

---

### 2.3 Architectural Layers

#### CAS-ARCH-003

**描述**
Coding architecture 應維持 UI layer、API/application service layer、domain workflow layer、persistence/retrieval layer 與 external adapter layer 的 dependency direction。上層可以依賴下層 contracts；下層不得直接依賴 UI behavior 或 screen-specific state。

**TRACE**
- Objective: `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
- Related SRS: `FR-UI-001`, `FR-API-001`, `FR-DATA-001`
- Related SDS: `SDS-INT-001`, `SDS-INT-002`, `SDS-INT-003`, `SDS-INT-004`

---

## 3. Module Structure

> 本節定義 logical module boundaries 與 responsibility scope。它不得暗示 physical file layout；詳細檔案結構由 CSS 負責。

### 3.1 Frontend Modules

#### CAS-MOD-001

**描述**
Frontend application shell module owns navigation、authenticated route state、language/theme application、screen composition、conversation context ownership 與 design-system alignment。它不得繞過 backend authorization，只能把 role-derived availability 作為 UI affordance。

**DEPENDENCIES**
* 依賴 API client contracts。
* 依賴 design assets/specs。
* 不依賴 backend persistence internals。

**TRACE**
- Objective: UI design contract、conversation context constraints
- Related SRS: `FR-UI-001`, `FR-SETTINGS-004`, `FR-SETTINGS-005`, `FR-SEARCH-008`, `CON-UI-001`
- Related SDS: `SDS-CMP-004`, `SDS-INT-001`, `SDS-XCUT-004`

---

#### CAS-MOD-002

**描述**
Frontend feature modules should be grouped by product capability at logical level: Auth, Settings, Files, Search, Feedback, Admin. Shared controls and state indicators should remain reusable and design-contract aligned. Feature modules may share UI primitives but must not share hidden mutable domain state.

**DEPENDENCIES**
* Feature modules depend on shared UI primitives and API client abstractions.
* Feature modules do not directly access storage, vector index, SMTP, or OpenAI API.

**TRACE**
- Objective: Auth、Settings、Files、Search、Feedback scope
- Related SRS: `FR-AUTH-001`, `FR-SETTINGS-001`, `FR-FILES-007`, `FR-SEARCH-001`, `FR-FEEDBACK-008`
- Related SDS: `SDS-CMP-001`, `SDS-CMP-004`, `SDS-CMP-005`, `SDS-CMP-007`, `SDS-CMP-009`

---

### 3.2 Backend Modules

#### CAS-MOD-003

**描述**
Backend API module owns request validation、authentication binding、authorization dispatch、error response shaping 與 application service invocation. It must not contain UI state logic or direct external service calls except through adapters.

**DEPENDENCIES**
* 依賴 identity/authorization services。
* 依賴 application service contracts。
* 依賴 error model contracts。

**TRACE**
- Objective: FastAPI REST API、backend-enforced permission
- Related SRS: `FR-API-001`, `FR-AUTH-004`, `NFR-SEC-001`
- Related SDS: `SDS-INT-001`, `SDS-ERR-001`

---

#### CAS-MOD-004

**描述**
Identity, account, and audit module owns user records、password verification boundary、JWT session behavior、role checks、account status transitions、audit event capture 與 SMTP-triggered account notifications. Password and secret handling must stay inside this boundary or explicit secret-aware adapters.

**DEPENDENCIES**
* 依賴 SQLite-backed structured persistence abstraction。
* 依賴 SMTP adapter for notification delivery。
* 不依賴 file ingestion、retrieval 或 feedback internals。

**TRACE**
- Objective: JWT、single role、audit、SMTP constraints
- Related SRS: `FR-AUTH-001`, `FR-AUTH-003`, `FR-AUTH-006`, `FR-AUTH-007`, `FR-AUTH-008`, `FR-AUTH-010`, `NFR-SEC-002`
- Related SDS: `SDS-CMP-001`, `SDS-CMP-002`, `SDS-CMP-003`, `SDS-INT-004`

---

#### CAS-MOD-005

**描述**
File ingestion and evidence module owns upload lifecycle、document type validation、file metadata、stored file references、Problem Trace extraction orchestration、field coverage status 與 deletion lifecycle markers. It coordinates vector indexing through retrieval adapter boundaries.

**DEPENDENCIES**
* 依賴 structured persistence、file storage 與 vector adapter abstractions。
* 可依賴 AI adapter for extraction when needed。
* 不依賴 search UI state。

**TRACE**
- Objective: file upload、RAG 15 fields、soft delete policy
- Related SRS: `FR-FILES-001`, `FR-FILES-003`, `FR-FILES-004`, `FR-FILES-006`, `FR-FILES-008`, `NFR-USE-001`
- Related SDS: `SDS-CMP-005`, `SDS-CMP-006`, `SDS-FLOW-002`

---

#### CAS-MOD-006

**描述**
Consultation and answer module owns clarification decision boundary、retrieval orchestration、structured answer assembly、confidence mapping、inline trace data shaping 與 stateless request handling. It must accept conversation context from frontend requests and avoid persisting ordinary conversation transcripts.

**DEPENDENCIES**
* 依賴 vector retrieval adapter。
* 依賴 AI adapter for clarification and answer generation。
* 依賴 evidence references from persistence abstractions。

**TRACE**
- Objective: search clarification、confidence、stateless backend
- Related SRS: `FR-SEARCH-002`, `FR-SEARCH-003`, `FR-SEARCH-004`, `FR-SEARCH-006`, `FR-SEARCH-007`, `FR-SEARCH-008`
- Related SDS: `SDS-CMP-007`, `SDS-CMP-008`, `SDS-FLOW-003`

---

#### CAS-MOD-007

**描述**
Feedback and enrichment module owns rating conversion、feedback persistence、AI self-evaluation orchestration、Chat History summary、Feedback History query state、New Issue capture 與 enrichment-to-evidence handoff. It is the explicit exception where answer/query context can become persistent records.

**DEPENDENCIES**
* 依賴 structured persistence。
* 依賴 AI adapter for self-evaluation。
* 可 hand off validated Issue records to file/evidence module.

**TRACE**
- Objective: feedback、New Issue、10-point scoring
- Related SRS: `FR-FEEDBACK-001`, `FR-FEEDBACK-004`, `FR-FEEDBACK-005`, `FR-FEEDBACK-006`, `FR-FEEDBACK-008`, `BA-FEEDBACK-001`
- Related SDS: `SDS-CMP-009`, `SDS-FLOW-004`

---

### 3.3 LLM Configuration Modules

#### CAS-MOD-008

**描述**
LLM provider and model configuration module owns admin-only global LLM provider/model configuration: provider family selection (OpenAI, Claude, Ollama), generation model and embedding model separation, per-provider model list / allowlist management, and `.env` secret configuration read access. It is a distinct logical module from identity/account/audit (`CAS-MOD-004`) because its data shape (provider/model selection, model lists) differs from account/session/audit records, and from the runtime AI adapter (`CAS-INT-002`) because it governs admin-time configuration rather than runtime invocation.

**DEPENDENCIES**
* 依賴 identity/authorization services（`CAS-MOD-004` 提供的 admin role 驗證）to enforce admin-only access。
* 依賴 LLM admin configuration adapter（`CAS-INT-005`）進行設定的讀取與保存。
* 不直接依賴 consultation UI state 或 file ingestion internals。

**TRACE**
- Objective: admin-only LLM configuration, provider family expansion
- Related SRS: `FR-LLM-001`, `FR-LLM-002`, `FR-LLM-003`, `FR-LLM-009`, `CON-LLM-001`
- Related SDS: `SDS-CMP-010`, `SDS-INT-005`

---

## 4. Architectural Constraints

> 每個 architectural constraint 必須可唯一識別、declarative，且能在 structural level 檢查。

#### CAS-CON-001

**TYPE**
Technology stack constraint

**描述**
Implementation must preserve React + TypeScript SPA for frontend and Python 3.12 + FastAPI REST API for backend unless explicit architecture approval changes the stack.

**CONSTRAINT**
不得在未核准情況下引入 SSR-first frontend、非 FastAPI backend runtime，或改變 primary application language boundary。

**TRACE**
- Objective: confirmed stack
- Related SRS: `CON-STACK-001`
- Related SDS: `SDS-DES-002`

---

#### CAS-CON-002

**TYPE**
Storage and retrieval constraint

**描述**
Structured application data must use SQLite-backed persistence boundaries, while vector retrieval data must use ChromaDB-backed adapter boundaries.

**CONSTRAINT**
Structured records、file metadata、audit、feedback、New Issue lifecycle 與 vector references 必須透過 persistence/retrieval abstractions 存取；feature modules 不得直接耦合到 physical schemas。

**TRACE**
- Objective: SQLite、ChromaDB constraints
- Related SRS: `FR-DATA-001`, `CON-DATA-001`, `CON-STACK-001`
- Related SDS: `SDS-INT-002`

---

#### CAS-CON-003

**TYPE**
Security constraint

**描述**
Backend authorization must be enforced at API/application service boundary. Frontend role-based visibility is only a user experience affordance.

**CONSTRAINT**
Every protected backend operation must pass identity and authorization checks before invoking domain workflow behavior.

**TRACE**
- Objective: backend-enforced permission
- Related SRS: `FR-AUTH-004`, `FR-AUTH-006`, `NFR-SEC-001`, `NFR-SEC-002`
- Related SDS: `SDS-XCUT-001`

---

#### CAS-CON-004

**TYPE**
State ownership constraint

**描述**
Frontend owns ordinary conversation context; backend owns persisted domain records. Feedback and New Issue records are explicit persistence exceptions for answer/query context.

**CONSTRAINT**
Backend modules must not introduce hidden persisted chat transcript storage outside feedback or New Issue flows.

**TRACE**
- Objective: stateless backend conversation
- Related SRS: `FR-SEARCH-008`, `CON-DATA-001`
- Related SDS: `SDS-FLOW-003`, `SDS-FLOW-005`

---

#### CAS-CON-005

**TYPE**
Retention constraint

**描述**
Audit retention、soft deletion、recovery window 與 purge eligibility must be represented as domain lifecycle state, not as ad hoc cleanup logic embedded in unrelated feature modules.

**CONSTRAINT**
Audit log retention is 90 days; deleted files have 30-day recovery window; deleted file content and indexed content purge after 90 days.

**TRACE**
- Objective: retention policy
- Related SRS: `FR-AUTH-007`, `FR-FILES-008`, `CON-DATA-001`
- Related SDS: `SDS-FLOW-005`, `SDS-OPS-002`

---

#### CAS-CON-006

**TYPE**
Multi-provider LLM adapter constraint

**描述**
AI/embedding provider architecture must support OpenAI, Claude, and Ollama as admin-configurable initial provider families, with provider secret configuration stored in `.env`.

**CONSTRAINT**
任何讀取路徑（admin UI、API response、log）都不得回傳或記錄 LLM provider secret 明文。新增
provider family 之外的其他 provider 需要明確架構核准，比照本約束的擴充方式處理。

**TRACE**
- Objective: multi-provider LLM configuration
- Related SRS: `CON-LLM-001`, `NFR-LLM-001`, `FR-LLM-004`
- Related SDS: `SDS-INT-005`, `SDS-XCUT-001`

---

#### CAS-CON-007

**TYPE**
LLM-dependent workflow blocking constraint

**描述**
LLM-dependent workflow 的 blocked/unblocked 判定基礎（active provider/model 是否已設定、
`.env` provider secret 是否可讀取、最近一次 runtime connection state 是否成功）必須在架構
層級集中定義，供 file ingestion module（`CAS-MOD-005`）與 consultation module
（`CAS-MOD-006`）共用，不得各自重複實作判定邏輯。

**CONSTRAINT**
File ingestion 與 consultation module 不得各自維護獨立的 blocking 判定邏輯；兩者必須依賴
同一個架構級判定來源。判定邏輯不得只依賴 test connection 的歷史結果。

**TRACE**
- Objective: LLM-dependent workflow blocking
- Related SRS: `FR-LLM-008`, `BA-LLM-001`
- Related SDS: `SDS-FLOW-007`

---

## 5. Interface Architecture

> 本節只定義 boundary-level interaction rules。

#### CAS-INT-001

**TYPE**
Frontend/API contract

**描述**
Frontend modules interact with backend only through explicit API client contracts that carry session identity, request data, conversation context, and expected UI state outcomes.

**CONTRACT**
API responses must distinguish success、validation failure、authentication failure、authorization failure、processing failure、no results、low confidence、mail failure and AI unavailable states as applicable.

**TRACE**
- Objective: FastAPI REST API、UI contract
- Related SRS: `FR-API-001`, `FR-UI-001`, `NFR-REL-001`
- Related SDS: `SDS-INT-001`, `SDS-ERR-001`

---

#### CAS-INT-002

**TYPE**
AI adapter contract

**描述**
AI interaction must be isolated behind an adapter boundary for extraction、clarification、answer generation、embedding-related operations and self-evaluation. This contract governs runtime invocation only; admin-time provider/model configuration is governed separately by `CAS-INT-005`.

**CONTRACT**
Domain modules receive structured outcomes and explicit failure/low-confidence/missing-information states rather than raw provider-specific behavior.

**TRACE**
- Objective: OpenAI API, multi-provider LLM configuration
- Related SRS: `FR-SEARCH-002`, `FR-SEARCH-004`, `FR-FEEDBACK-004`, `CON-STACK-001`, `CON-LLM-001`
- Related SDS: `SDS-INT-003`

---

#### CAS-INT-003

**TYPE**
SMTP adapter contract

**描述**
SMTP interaction must be isolated behind an adapter boundary for configuration test, password reset, account notification and delivery failure reporting.

**CONTRACT**
Feature modules may request mail delivery outcomes but must not depend on provider-specific SMTP implementation details or expose SMTP secrets.

**TRACE**
- Objective: user-configured SMTP
- Related SRS: `FR-AUTH-005`, `FR-AUTH-008`, `FR-AUTH-010`, `NFR-SEC-002`
- Related SDS: `SDS-INT-004`

---

#### CAS-INT-004

**TYPE**
Persistence and retrieval contract

**描述**
Persistence and retrieval interfaces must separate structured records, stored file content, Problem Trace fragments and vector retrieval representations while preserving source references.

**CONTRACT**
Domain modules interact with persistence through logical repositories/adapters; vector search results must retain source file, chunk and field references for traceability.

**TRACE**
- Objective: SQLite、ChromaDB、Problem Trace traceability
- Related SRS: `FR-DATA-001`, `FR-FILES-004`, `FR-FILES-006`, `BA-TRACE-001`
- Related SDS: `SDS-INT-002`, `SDS-XCUT-002`

---

#### CAS-INT-005

**TYPE**
LLM admin configuration adapter contract

**描述**
LLM admin configuration interaction must be isolated behind an adapter boundary distinct from
`CAS-INT-002`（runtime AI adapter contract）：provider family selection、generation/embedding
model 分離設定、per-provider model list 管理、`.env` secret 讀取（不回傳明文）、save
configuration 與 test connection 分離操作。兩者共用同一組底層 provider client，但介面契約與
呼叫時機不同：`CAS-INT-005` 處理 admin 設定時機的讀寫，`CAS-INT-002` 處理 runtime AI 呼叫
時機的服務互動。

**CONTRACT**
Feature modules request configuration read/write outcomes and explicit
save-succeeded/test-connection-result/secret-unreadable states rather than raw provider
client behavior. Save configuration must succeed independently of test connection result.

**TRACE**
- Objective: admin-only LLM configuration, save/test connection separation
- Related SRS: `FR-LLM-001`, `FR-LLM-004`, `FR-LLM-005`, `FR-LLM-006`, `CON-LLM-001`
- Related SDS: `SDS-INT-005`

---

## 6. Assurance Criteria

#### CAS-ASSURE-001

**TYPE**
Architecture verification criteria

**描述**
後續 implementation 或 CSS review 應能檢查 CAS guardrails 是否被遵守，包括 dependency direction、adapter isolation、backend authorization enforcement、conversation state ownership、retention lifecycle representation 與 traceable evidence references。此驗證範圍也涵蓋 LLM admin configuration adapter（`CAS-INT-005`）與 runtime AI adapter（`CAS-INT-002`）之間的隔離是否維持，以及 LLM-dependent workflow blocking 邏輯（`CAS-CON-007`）是否確實由 file ingestion 與 consultation module 共用而非各自重複實作。

**CONSTRAINT**
若 repository source layout、dependency manifests、API routes 或 schemas 尚未存在，verification result 必須標記為 `Pending implementation`，不得把 planned architecture 當成 implemented evidence。

**TRACE**
- Objective: implementation guardrails、engineering docs pending、LLM configuration guardrails
- Related SRS: `NFR-MAINT-001`, `CON-UI-001`, `CON-DATA-001`, `NFR-LLM-001`
- Related SDS: `SDS-XCUT-002`, `SDS-OPS-002`, `SDS-OPS-003`
