---
id: cas-software-issue-assistant-product-baseline
document: Coding Architecture Specification
version: 0.3.0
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
    - docs/formulation/objectives/o01-frontend-style-conformance.md
    - docs/workflow/boundaries/cas-b02-frontend-style-conformance.md
    - docs/workflow/interviews/i05-i01-frontend-style-conformance.md
    - docs/workflow/interviews/i06-o01-frontend-style-conformance.md
    - docs/design/dark/_dark.css
    - docs/design/components.html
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
  - CAS-FE-MOD-001
  - CAS-FE-MOD-002
  - CAS-FE-MOD-003
  - CAS-FE-MOD-004
  - CAS-FE-CON-001
  - CAS-FE-CON-002
  - CAS-FE-CON-003
  - CAS-FE-CON-004
  - CAS-FE-CON-005
  - CAS-FE-CON-006
  - CAS-FE-CON-007
  - CAS-FE-INT-001
  - CAS-FE-INT-002
  - CAS-FE-INT-003
  - CAS-FE-INT-004
  - CAS-FE-ASSURE-001
created: 2026-08-27
updated: 2026-09-09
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
| 0.3.0 | 2026-09-09 | AI Model | 依據 `docs/workflow/boundaries/cas-b02-frontend-style-conformance.md` 與已 confirmed 的 Objective `o01-frontend-style-conformance`，新增 Frontend Style Architecture 架構護欄（§7）：`CAS-FE-MOD-001～004`、`CAS-FE-CON-001～007`、`CAS-FE-INT-001～004`、`CAS-FE-ASSURE-001`（共 16 個新 Trace ID）。涵蓋 CSS token 實作合約、ThemeManager localStorage 合約、data-theme attribute 機制、LocaleManager dir 控制、FontLoader woff2 bundle + Google Fonts CDN 策略、CSP font-src allowlist，以及靜態掃描驗證準則。既有 `cas-b00`、`cas-b01` 範圍內容與 Trace ID 保持不變。 |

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
* `docs/formulation/objectives/o01-frontend-style-conformance.md`
* `docs/workflow/boundaries/cas-b02-frontend-style-conformance.md`
* `docs/workflow/interviews/i05-i01-frontend-style-conformance.md`
* `docs/workflow/interviews/i06-o01-frontend-style-conformance.md`
* `docs/design/dark/_dark.css`（Dark token 值來源）
* `docs/design/components.html`（Light token 值來源）

### 1.5 文件概覽

第 2 節定義 architectural context。第 3 節定義 logical module structure。第 4 節定義 architectural constraints。第 5 節定義 interface architecture。第 6 節定義 assurance criteria。第 7 節為 o01 Frontend Style Conformance 架構護欄（CAS-FE-* IDs）。CAS items 以 `CAS-*` IDs 表示，並保留 source trace。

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

---

## 7. Frontend Style Architecture（o01 Amendment）

> 本節依據 `docs/workflow/boundaries/cas-b02-frontend-style-conformance.md` 新增，涵蓋 o01 Frontend Style Conformance 的 concrete implementation guardrails。
> SDS（`docs/specs/sds.md`）列為 related context，不作為 CAS 的強制 upstream dependency。
> 既有 §1–§6 的 Trace ID 保持不變。

### 7.1 Frontend Style Modules

#### CAS-FE-MOD-001

**TITLE**
Token Repository — CSS Custom Properties Layer

**描述**
Token Repository 實作為一個全域 CSS 檔案（在 React TypeScript SPA 的 Vite 建置環境中作為靜態 import），在文件根作用域（`:root`）宣告所有 light theme CSS Custom Property token，並在 `:root[data-theme="dark"]` 及 `:root:not([data-theme="light"])` 搭配 `@media (prefers-color-scheme: dark)` 宣告 dark theme 覆寫組。所有元件 CSS 透過 `var(--token-name)` 引用 token，不得包含字面色彩值。Token 清單見 CAS-FE-INT-001。

**DEPENDENCIES**
- 無 JavaScript runtime 依賴；由瀏覽器 CSS cascade 機制管理
- 被 ThemeManager（CAS-FE-MOD-002）間接控制：ThemeManager 設定文件根元素 `data-theme` attribute，觸發 dark token 覆寫生效

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.1, §4
- Related SDS: SDS-COMP-001, SDS-INT-001, SDS-DES-001, SDS-DES-002

---

#### CAS-FE-MOD-002

**TITLE**
ThemeManager — localStorage + document.documentElement Controller

**描述**
ThemeManager 實作為 React 模組（custom hook + optional context provider），在應用程式首次渲染前（React root mount 前）同步讀取 `localStorage.getItem("theme")`（try-catch 包覆），並以結果決定 `document.documentElement.setAttribute("data-theme", value)` 的初始值。Three-state 主題機器：`"light"` → 設定 `data-theme="light"`；`"dark"` → 設定 `data-theme="dark"`；`"system"` → 移除 `data-theme`（CSS `prefers-color-scheme` media query 接管）。在 system mode 下，ThemeManager 註冊 `window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", ...)` 以即時回應 OS 主題變更（UI indicator 更新用途）。

**DEPENDENCIES**
- `window.localStorage`（try-catch 包覆；讀寫失敗靜默忽略）
- `window.matchMedia`（system mode 監聽；可選，用於 UI indicator）
- `document.documentElement`（attribute 設定）
- 不依賴任何第三方 state management library

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.4, §4
- Related SDS: SDS-COMP-002, SDS-FLOW-001, SDS-FLOW-002, SDS-FLOW-003

---

#### CAS-FE-MOD-003

**TITLE**
LocaleManager — document.documentElement Direction Controller

**描述**
LocaleManager 實作為 React 模組，依語系設定 `document.documentElement.setAttribute("dir", value)`。語系 `ar` 對應 `"rtl"`；所有其他語系（en、zh-tw、zh-cn、ja、ko、es、fr、ru）對應 `"ltr"`。方向對應關係以靜態設定表（TypeScript literal map）實作，不依賴外部 locale library 進行方向解析。LocaleManager 亦在語系切換時通知 FontLoader 當前語系所需的 CJK 字型集合。

**DEPENDENCIES**
- `document.documentElement`（dir attribute 設定）
- FontLoader（CAS-FE-MOD-004）通知介面
- 靜態 locale-to-direction 設定表（TypeScript object literal 定義）

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.5, §3.6
- Related SDS: SDS-COMP-003, SDS-FLOW-004

---

#### CAS-FE-MOD-004

**TITLE**
FontLoader — Build Bundle + CDN Runtime Loader

**描述**
FontLoader 採用雙重策略：

**Build-time（DM Sans）**：DM Sans 字型以 woff2 格式作為 Vite 靜態資產，在 build 時納入前端輸出目錄，透過 `@font-face { src: url("./assets/dm-sans.woff2") }` 於同源提供服務，不依賴 CDN。

**Runtime CDN（Noto Sans CJK）**：FontLoader 在 LocaleManager 通知有 CJK 語系需求時，動態插入 `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=...&display=swap">` 到 `<head>`。CDN 請求失敗時靜默降級（`<link>` 仍在 DOM 中，瀏覽器字型 stack 自動 fallback 至系統字型）。

**系統 fallback（阿拉伯文、西里爾）**：透過 `--font-sans` token 字型 stack 末端的系統通用字型處理，FontLoader 不為這些語系發起任何請求。

**DEPENDENCIES**
- Vite asset pipeline（DM Sans woff2 bundle）
- Google Fonts CDN（Noto Sans CJK；可選，非強制可達）
- LocaleManager（CAS-FE-MOD-003）語系通知

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.9
- Related SDS: SDS-COMP-004, SDS-OPS-001, SDS-INT-004

---

### 7.2 Frontend Style Constraints

#### CAS-FE-CON-001

**TYPE**
Token compliance constraint

**描述**
元件 CSS 中的所有色彩值必須透過 CSS Custom Property 引用（`var(--color-*)`）。前端原始碼的 CSS 區域中禁止出現 hex 字面值（`#rrggbb`、`#rgb`）、`rgb()`、`rgba()`、`hsl()`、`hsla()` 形式的具體色彩。此約束適用於所有 `frontend/src/` 下的 CSS 宣告（CSS Modules、全域 CSS、styled-components 等，無論 CSS 組織方式）。

**CONSTRAINT**
在 `frontend/src/` 執行靜態掃描，CSS context 中的回傳結果應為零 match：`grep -rE "#[0-9a-fA-F]{3,8}|rgba?\(|hsla?\(" frontend/src/`。TypeScript 字串字面值中出現的 hex 值（如日誌或常數定義）不在掃描範圍。

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §4 CON-CSS-001
- Related SDS: SDS-XCUT-001
- Related SRS: CON-CSS-001, NFR-MAINT-001

---

#### CAS-FE-CON-002

**TYPE**
Bidirectional layout constraint

**描述**
元件 CSS 中的所有水平方向 margin、padding、border 屬性必須使用 CSS 邏輯屬性變體（`*-inline-start`、`*-inline-end`、`*-inline`）。物理方向屬性（`padding-left`、`padding-right`、`margin-left`、`margin-right`、`border-left`、`border-right`）在元件 CSS 中禁止出現。

**CONSTRAINT**
在 `frontend/src/` 執行靜態掃描，CSS context 中的回傳結果應為零 match：`grep -rE "padding-(left|right)|margin-(left|right)|border-(left|right)" frontend/src/`。

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.6, §4 CON-LOGIC-001
- Related SDS: SDS-XCUT-003
- Related SRS: CON-LOGIC-001, NFR-MAINT-002

---

#### CAS-FE-CON-003

**TYPE**
Theme persistence implementation constraint

**描述**
主題偏好必須使用 `window.localStorage` 持久化，key 為字串字面值 `"theme"`，值為 TypeScript union type `"light" | "dark" | "system"`。所有 `localStorage.getItem("theme")` 與 `localStorage.setItem("theme", value)` 呼叫必須包覆於 try-catch 區塊；catch 分支必須靜默忽略例外（不拋出、不記錄 error-level log）。讀取缺失或無效值時，系統必須 default 為 `"system"`。

**CONSTRAINT**
ThemeManager 實作中不得有未被 try-catch 包覆的 localStorage 存取。非同步（`async/await`、`Promise`、`useEffect`）初始化讀取路徑不符合此合約：初始化讀取必須為同步，見 CAS-FE-INT-002。

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.4
- Related SDS: SDS-INT-002, SDS-ERR-001
- Related SRS: FR-STORE-001, FR-STORE-002

---

#### CAS-FE-CON-004

**TYPE**
Theme application mechanism constraint

**描述**
主題狀態必須且只能透過設定或移除 `document.documentElement` 的 `data-theme` attribute 來表達。禁止使用 CSS class name（如 `.dark`、`.theme-dark`）、React state-driven inline style 或 body element attribute 作為主題切換機制。Dark token 覆寫的 CSS 選擇器必須使用 `:root[data-theme="dark"]`；system mode dark token 覆寫必須使用 `@media (prefers-color-scheme: dark)` 包含 `:root:not([data-theme="light"])` 選擇器。

**CONSTRAINT**
DOM 檢查時，主題切換後唯一可見的 DOM 變化為 `<html>` 元素的 `data-theme` attribute 變更；無任何 class 或 style 變更應發生。

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.3, §3.4
- Related SDS: SDS-DES-002, SDS-COMP-002
- Related SRS: FR-DARK-002, FR-TOGGLE-002, FR-TOGGLE-003

---

#### CAS-FE-CON-005

**TYPE**
DM Sans font bundling constraint

**描述**
DM Sans 字型必須以 woff2 格式作為 Vite 靜態資產打包，在前端 build 輸出中以同源 URL 提供，不依賴 Google Fonts CDN 或任何第三方字型服務。`@font-face` 宣告的 `src` 必須指向同源路徑（如 `/assets/dm-sans.woff2` 或 Vite hash 路徑），不得出現 `fonts.googleapis.com` 或 `fonts.gstatic.com` 中的 DM Sans URL。

**CONSTRAINT**
Production build 中，DM Sans 字型的 `@font-face src:` 必須解析為同源 asset URL；不得出現 CDN URL 或外部 font service 相依。

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.9
- Related SDS: SDS-OPS-001, SDS-COMP-004
- Related SRS: FR-FONT-001, NFR-PERF-001

---

#### CAS-FE-CON-006

**TYPE**
System theme CSS media query constraint

**描述**
System 主題模式（`data-theme` 缺席或未設定）下的 dark token 激活必須透過 CSS `@media (prefers-color-scheme: dark)` 媒體查詢實現，不得依賴 JavaScript 輪詢或 JS-based 系統偏好偵測來修改 CSS token。ThemeManager 可選擇性地監聽 `MediaQueryList` change event 以更新 UI 指示器，但 token 切換本身必須為純 CSS 驅動。

**CONSTRAINT**
Token Repository CSS 必須包含同時滿足以下條件的規則：選擇器含 `:root:not([data-theme="light"])` 且在 `@media (prefers-color-scheme: dark)` 媒體查詢內，覆寫所有 `--color-*` token；此覆寫的生效不依賴任何 JavaScript 執行。

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.3
- Related SDS: SDS-DES-002, SDS-FLOW-003
- Related SRS: FR-TOGGLE-003, FR-TOKEN-003

---

#### CAS-FE-CON-007

**TYPE**
Accessibility focus ring constraint

**描述**
所有互動元素（`<button>`、`<a>`、`<input>`、`<select>`、`<textarea>`、自定義互動元件）在鍵盤焦點時，必須呈現可見的 `:focus-visible` 焦點指示。`docs/design/` 設計契約（CON-DESIGN-001）採用 `box-shadow: var(--focus-ring)` 形式（全域 `outline: none` 搭配 `--focus-ring` token），而 o01 Objective §4 約束描述為 `outline: 2px solid var(--color-primary); outline-offset: 2px`；兩者皆為可見焦點指示，以 `docs/design/` 設計頁面為準，具體機制在 CSS 規格中明確（gap analysis 後確定）。任何方案中，全域 `outline: none` reset 若存在，必須在同等或更高優先選擇器中提供等效視覺焦點替代（`box-shadow` 或 `outline`），不得完全移除 `:focus-visible` 的焦點可見性。

**CONSTRAINT**
任何互動元素不得在 `:focus-visible` 選擇器下出現 `outline: none` 或 `outline: 0` 而未提供等效視覺焦點指示器（`box-shadow: var(--focus-ring)` 或 `outline: solid var(--color-primary)`）。

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.7, §4
- Related SDS: SDS-XCUT-002, SDS-COMP-006
- Related SRS: NFR-A11Y-001

---

### 7.3 Frontend Style Interface Contracts

#### CAS-FE-INT-001

**TYPE**
CSS Token Interface — complete token catalogue

**描述**
Token Repository（CAS-FE-MOD-001）對外暴露的完整 CSS Custom Property token 集合。Light token 值以 `docs/design/components.html` `:root` 宣告為準；dark token 值（Nocturne DS）以 `docs/design/dark/_dark.css` `:root` 宣告為準。

| Token 類別 | Token 名稱 | Dark 值（Nocturne DS） |
|---|---|---|
| 色彩 — 底色 | `--color-bg` | `#161826` |
| 色彩 — 側欄 | `--color-nav` | `#1d2035` |
| 色彩 — 表面 | `--color-surface` | `#232532` |
| 色彩 — 卡片 | `--color-card` | `#232532` |
| 色彩 — 邊框 | `--color-border` | `#3f424d` |
| 色彩 — 邊框強 | `--color-border-strong` | `#3a3d48` |
| 色彩 — 文字 | `--color-text` | `#e9e9ed` |
| 色彩 — 標題 | `--color-heading` | `#f3f5fe` |
| 色彩 — 靜音 | `--color-muted` | `#9397ab` |
| 色彩 — 靜音 2 | `--color-muted-2` | `#75798c` |
| 色彩 — 主色 | `--color-primary` | `#9184d9` |
| 色彩 — 主色強 | `--color-primary-strong` | `#b5abfc` |
| 色彩 — 主色柔 | `--color-primary-soft` | `#2b2741` |
| 色彩 — 成功 | `--color-success` | `#4ade80` |
| 色彩 — 成功柔 | `--color-success-soft` | `#0f2018` |
| 色彩 — 危險 | `--color-danger` | `#f87171` |
| 色彩 — 危險柔 | `--color-danger-soft` | `#2d1010` |
| 色彩 — 警告 | `--color-warning` | `#fbbf24` |
| 色彩 — 警告柔 | `--color-warning-soft` | `#2d2010` |
| 間距 | `--space-1` ～ `--space-8` | 4 / 8 / 12 / 16 / 20 / 24 / 32 px（不覆寫） |
| 圓角 | `--radius-sm / md / lg` | 6 / 8 / 12 px（不覆寫） |
| 字型 | `--font-sans` | DM Sans, Noto Sans TC/SC/JP/KR, system（不覆寫） |
| 焦點環 | `--focus-ring` | `0 0 0 3px rgba(145,132,217,.30)`（dark 覆寫） |

**CONTRACT**
Token Repository CSS 必須包含且僅包含上表所有 token 的 light 定義，以及 dark 覆寫組（所有 `--color-*` 和 `--focus-ring` 覆寫；`--space-*`、`--radius-*`、`--font-sans` 不覆寫）。

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.1, §4
- Related SDS: SDS-INT-001, SDS-COMP-001
- Related SRS: FR-TOKEN-001, FR-TOKEN-002, FR-TOKEN-003, CON-CSS-001

---

#### CAS-FE-INT-002

**TYPE**
Theme persistence API contract

**描述**
主題偏好持久化的 TypeScript-level 介面合約：

| 欄位 | 規格 |
|---|---|
| Storage mechanism | `window.localStorage` |
| Key | `"theme"`（字串字面值，不得更改） |
| TypeScript type | `"light" \| "dark" \| "system"` |
| Read timing | 在 React root mount 前同步執行（index.html inline script 或 Vite entry 模組頂層） |
| Missing / invalid value | default `"system"` |
| Read exception | try-catch 包覆；catch 分支 default `"system"` |
| Write timing | 使用者選擇新主題後同步執行 |
| Write exception | try-catch 包覆；catch 分支靜默忽略 |

**CONTRACT**
ThemeManager 初始化讀取必須在 React 的 render phase 前以同步方式執行；非同步初始化（`async/await`、`useEffect`）會導致 FOUC（主題閃爍），不符合此合約。

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.4
- Related SDS: SDS-INT-002, SDS-ERR-001
- Related SRS: FR-STORE-001, FR-STORE-002, FR-TOGGLE-003

---

#### CAS-FE-INT-003

**TYPE**
Google Fonts CDN endpoint contract

**描述**
Noto Sans CJK 字型透過 Google Fonts API 按需載入：

| 欄位 | 規格 |
|---|---|
| Stylesheet endpoint | `https://fonts.googleapis.com/css2?family=Noto+Sans+{TC\|SC\|JP\|KR}:wght@400;500;700&display=swap` |
| Font binary endpoint | `https://fonts.gstatic.com/...`（由 stylesheet 自動引用，無需 FontLoader 直接請求） |
| Request strategy | 按語系按需插入 `<link rel="stylesheet" href="...">` 至 `<head>` |
| Non-CJK locales | 不插入 Noto Sans CDN link（en / es / fr / ru / ar 不請求 Noto Sans） |
| CDN failure | 瀏覽器字型 stack 自動 fallback 至系統字型；不顯示錯誤 UI |

**CONTRACT**
FontLoader 不得為非 CJK 語系插入 Noto Sans CDN link。CDN endpoint URL 必須集中於 locale configuration map，不得以字串字面值散佈於元件邏輯中。

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §3.9
- Related SDS: SDS-INT-004, SDS-COMP-004
- Related SRS: FR-FONT-002, FR-FONT-003, NFR-CSP-001

---

#### CAS-FE-INT-004

**TYPE**
Content Security Policy font-src contract

**描述**
應用程式部署時的 HTTP response header 或 HTML template 的 `<meta http-equiv="Content-Security-Policy">` 必須在 `font-src` 指令中包含以下三個來源：

| 來源 | 目的 |
|---|---|
| `'self'` | DM Sans woff2 同源 bundle |
| `https://fonts.googleapis.com` | Noto Sans CJK stylesheet 請求 |
| `https://fonts.gstatic.com` | Noto Sans CJK font binary 請求 |

禁止使用 `font-src *`（wildcard）。CSP 設定由部署環境（Vite dev server config、production web server response header、或 HTML template `<meta>` tag）負責；FontLoader 負責 CDN 請求，不負責 CSP 設定。

**CONTRACT**
未包含上述三個來源的 CSP `font-src` 設定將導致 Noto Sans CDN 字型靜默被阻擋，觸發 system font fallback。CSP 設定必須在 acceptance testing 前驗證（CAS-FE-ASSURE-001）。

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §4
- Related SDS: SDS-OPS-002
- Related SRS: NFR-CSP-001

---

### 7.4 Frontend Style Assurance

#### CAS-FE-ASSURE-001

**TYPE**
Frontend style compliance verification

**描述**
o01 frontend style 實作合規性透過以下靜態掃描與人工驗證確認：

| 驗證項目 | 方法 | 合規條件 |
|---|---|---|
| Token compliance（CAS-FE-CON-001） | `grep -rE "#[0-9a-fA-F]{3,8}\|rgba?\(\|hsla?\(" frontend/src/`（限 CSS context） | 零 CSS match |
| 邏輯屬性（CAS-FE-CON-002） | `grep -rE "padding-(left\|right)\|margin-(left\|right)\|border-(left\|right)" frontend/src/`（限 CSS） | 零 CSS match |
| DM Sans bundle（CAS-FE-CON-005） | 檢查 Vite build output 的 `@font-face src:` URL | 同源 asset URL；無 CDN URL |
| Theme attribute（CAS-FE-CON-004） | 瀏覽器 DevTools DOM 檢查，切換主題後 | `<html>` 的 `data-theme` 屬性更新；無 class 或 style 變更 |
| localStorage try-catch（CAS-FE-CON-003） | 程式碼審查（Code Review） | 所有 localStorage 存取均有 try-catch 包覆 |
| 焦點環（CAS-FE-CON-007） | 鍵盤 Tab 導覽視覺驗證 | 所有互動元素顯示 primary color 焦點指示 |
| CSP font-src（CAS-FE-INT-004） | HTTP response header 或 HTML meta tag 檢查 | 包含 `'self'`、`fonts.googleapis.com`、`fonts.gstatic.com`；無 wildcard |
| system theme CSS（CAS-FE-CON-006） | Token Repository CSS 程式碼審查 | 含 `@media (prefers-color-scheme: dark)` 包含 `:root:not([data-theme="light"])` 的 dark token 覆寫規則 |

**CONSTRAINT**
Token compliance（grep hex）與邏輯屬性（grep left/right）兩項靜態掃描必須在 o01 implementation task 完成後回傳零 match，作為 acceptance 的必要條件（non-blocking 不可接受）。其餘驗證項目在 STS 驗收測試中覆蓋。

**TRACE**
- Objective: `docs/formulation/objectives/o01-frontend-style-conformance.md` §5
- Related SDS: SDS-XCUT-001, SDS-XCUT-003, SDS-OPS-001, SDS-OPS-002
- Related SRS: CON-CSS-001, CON-LOGIC-001, NFR-MAINT-001, NFR-MAINT-002, NFR-A11Y-001, NFR-CSP-001
