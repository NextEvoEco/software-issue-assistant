---
id: sds-software-issue-assistant-product-baseline
document: Software Design Specification
version: 0.2.0
status: confirmed
requirements_baseline: docs/specs/srs.md
author: human user
generate: AI Model
owner_role: system-designer
refs:
  objective: docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
  boundary: docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md
  requirements_baseline: docs/specs/srs.md
  interview: docs/workflow/interviews/sds-i00-software-issue-assistant-product-baseline.md
  impact_report: null
  upstream:
    - docs/specs/srs.md
    - docs/workflow/boundaries/srs-b00-software-issue-assistant-product-baseline.md
    - docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
    - docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md
    - docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md
    - docs/workflow/interviews/sds-i01-llm-connection-model-configuration.md
  primary: docs/specs/srs.md
  related:
    - docs/design/ui-components.md
    - docs/design/login.html
    - docs/design/logout_confirmation.html
    - docs/design/account_locked.html
    - docs/design/forbidden.html
    - docs/design/user_management.html
    - docs/design/audit_log.html
    - docs/design/smtp_settings.html
    - docs/design/personal_settings.html
    - docs/design/file_upload.html
    - docs/design/file_list.html
    - docs/design/issue_trace_chat.html
    - docs/design/chat_history.html
    - docs/design/feedback_history.html
    - docs/design/llm_settings.html
    - docs/design/zh-tw/llm_settings.html
trace_ids:
  - SDS-DES-001
  - SDS-DES-002
  - SDS-CMP-001
  - SDS-CMP-002
  - SDS-CMP-003
  - SDS-CMP-004
  - SDS-CMP-005
  - SDS-CMP-006
  - SDS-CMP-007
  - SDS-CMP-008
  - SDS-CMP-009
  - SDS-CMP-010
  - SDS-FLOW-001
  - SDS-FLOW-002
  - SDS-FLOW-003
  - SDS-FLOW-004
  - SDS-FLOW-005
  - SDS-FLOW-006
  - SDS-FLOW-007
  - SDS-INT-001
  - SDS-INT-002
  - SDS-INT-003
  - SDS-INT-004
  - SDS-INT-005
  - SDS-XCUT-001
  - SDS-XCUT-002
  - SDS-XCUT-003
  - SDS-XCUT-004
  - SDS-ERR-001
  - SDS-OPS-001
  - SDS-OPS-002
  - SDS-OPS-003
created: 2026-08-27
updated: 2026-08-31
---

# 軟體設計規格書（SDS）

> 產生邊界：`docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md`
> 本文件必須維持在 target Boundary 內，並保留 Objective、SRS baseline 與 upstream refs。

> 本文件是 Software Issue Assistant 的純抽象設計規格。
>
> **SDS 主要焦點：**
> - 系統架構概念：high-level architectural patterns 與 structural concepts
> - Component responsibility descriptions：抽象 component responsibilities 與 interactions
> - Design principles and patterns：設計原則、patterns 與 architectural decisions
> - Traceability relationships：requirements、design 與 implementation 之間的 mapping
> - Abstract interface definitions：conceptual level 的 interface contracts
>
> **Implementation details allocation：**
>
> 具體程式語言 implementation details 應交由：
> - `CAS.md`：programming architecture constraints、language-specific patterns 與 concrete implementations
> - `CIS.md`：帶有 programming language context 的 conceptual decision structures 與 implementation choices
> - `CSS.md`：code structure definitions、file organization 與 programming-specific syntax
>
> **SDS exclusion scope：**
> 本文件刻意避免：
> - Programming language syntax 與 specific code patterns
> - Concrete algorithm implementations
> - Language-specific framework configurations
> - Physical deployment 與 packaging details
> - File-level code organization structures

---

## 變更紀錄

| 版本  | 日期       | 作者     | 說明                                    |
| ----- | ---------- | -------- | --------------------------------------- |
| 0.1.0 | 2026-08-27 | AI Model | 依據 `docs/specs/srs.md` 產生初版 SDS。 |
| 0.2.0 | 2026-08-31 | AI Model | 依據 `docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md` 與已 confirmed 的 `docs/specs/srs.md` v0.2.0（`srs-b01` 範圍），新增 LLM Provider and Model Configuration 抽象設計：`SDS-CMP-010`、`SDS-FLOW-006`、`SDS-FLOW-007`、`SDS-INT-005`、`SDS-OPS-003`；並延伸既有 `SDS-OPS-001`、`SDS-XCUT-001` 涵蓋多 provider family。既有 `sds-b00` 範圍內容與 Trace ID 保持不變。 |

---

## 1. 目的與範圍

### 1.1 目的

本 SDS 將 `docs/specs/srs.md` 的 consolidated requirements baseline 轉換為 abstract system design。它描述 Software Issue Assistant 的主要 design concepts、components、flows、interfaces、cross-cutting concerns、error handling 與 operational design，讓後續 CAS、CIS、CSS、STS 與 task decomposition 可追溯到同一組 SRS requirements。

### 1.2 範圍

本 SDS 涵蓋 Auth、Settings、Files、Search、Feedback、LLM Provider/Model Configuration、UI shell、storage、AI adapter、admin configuration adapter、SMTP adapter 與 operation concerns 的抽象設計。它不定義具體 endpoint paths、database schemas、vector collection schemas、class/function/module structure、dependency versions、deployment scripts、test cases 或 implementation tasks。

---

## 2. Design Overview

#### SDS-DES-001

**標題**
Problem Trace-centered layered design

**描述**
系統設計採用 problem-centered consultation layer、document/evidence layer、structured application data layer、vector retrieval layer 與 external service adapter layer。UI 負責呈現與保留 conversation context；backend API 負責認證、授權、文件處理、retrieval orchestration、answer assembly、feedback persistence 與 enrichment lifecycle。Storage design 分離 structured records、stored files、Problem Trace fragments 與 vector index references。

**TRACE**
- SRS: `FR-FILES-004`, `FR-FILES-006`, `FR-SEARCH-001`, `FR-SEARCH-003`, `FR-SEARCH-004`, `FR-SEARCH-008`, `FR-DATA-001`, `BA-TRACE-001`, `CON-DATA-001`

---

#### SDS-DES-002

**標題**
Self-hosted local-first system boundary

**描述**
系統設計保留 OSS self-hosted、local-first boundary。核心 state 儲存在 local SQLite、local file storage 與 local ChromaDB；OpenAI API 與 SMTP 是 external adapters，由明確 configuration 驅動。Session design 使用 JWT，避免對 Redis 或集中式 session service 的必要依賴。

**TRACE**
- SRS: `FR-AUTH-003`, `FR-AUTH-008`, `FR-FILES-004`, `NFR-PORT-001`, `CON-STACK-001`, `CON-DATA-001`

---

## 3. Design Components

### 3.1 Identity And Access Components

#### SDS-CMP-001

**標題**
Identity and session component

**描述**
Identity and session component 負責 login、logout、password verification、JWT session issuance、session expiration recognition 與 account status gate。它提供 authenticated identity 給後續 authorization、personal settings、file、search 與 feedback flows 使用。

**責任**
* 驗證 email/password login。
* 發出與驗證 JWT session state。
* 處理 logout 後的 session invalidation behavior。
* 判斷 `active`、`inactive`、`locked` account status。
* 將 login attempts 交由 audit component 記錄。

**互動**
* 與 user/account records 互動以取得 credential、role 與 account status。
* 與 audit component 互動以記錄 login success/failure。
* 與 UI shell 互動以觸發 login、logout、expired session、account locked 與 forbidden states。

**TRACE**
- SRS: `FR-AUTH-001`, `FR-AUTH-002`, `FR-AUTH-003`, `FR-AUTH-005`, `FR-AUTH-011`, `NFR-SEC-002`

---

#### SDS-CMP-002

**標題**
Authorization and role component

**描述**
Authorization and role component 負責保護 backend operations 與 admin-only operations。它以 authenticated identity 與 single-role model 判斷 request 是否可執行，並回傳可供 UI 呈現的 authorization failure state。

**責任**
* 強制執行 protected API authorization。
* 區分 `admin` 與 `user` role capabilities。
* 支援 admin-only navigation 與 operation availability 的狀態判斷。
* 對 unauthorized requests 產生 403 semantic outcome。

**互動**
* 接收 identity component 提供的 current user 與 role。
* 與 account management、audit、file、search、feedback components 共同套用 permission checks。
* 與 UI shell 協調 forbidden state。

**TRACE**
- SRS: `FR-AUTH-004`, `FR-AUTH-006`, `FR-SETTINGS-007`, `NFR-SEC-001`

---

### 3.2 User And Administration Components

#### SDS-CMP-003

**標題**
Account administration component

**描述**
Account administration component 負責 admin users 的 account list、search、creation、role assignment、activation state、manual unlock 與 password reset design。所有 account-changing outcomes 都交由 audit component 記錄，mail-related notifications 交由 SMTP adapter 處理。

**責任**
* 提供 account listing、filtering 與 searchable account view。
* 管理 account creation、role changes、activation/deactivation、unlock 與 password reset。
* 保持 single-role account model。
* 為 account-changing operations 產生 confirmation-required design state。

**互動**
* 使用 authorization component 驗證 admin permission。
* 與 audit component 記錄 account changes。
* 與 SMTP adapter 協調 welcome、password reset 或 account state notification。
* 與 user management UI surface 同步 list 與 detail state。

**TRACE**
- SRS: `FR-AUTH-006`, `FR-AUTH-009`, `FR-AUTH-010`, `FR-AUTH-011`, `FR-UI-001`

---

#### SDS-CMP-004

**標題**
Personal settings component

**描述**
Personal settings component 負責 current-user profile 與 preferences，包括 display name、avatar、language、theme、dirty state、save/cancel outcomes 與 personal privacy boundary。

**責任**
* 管理目前使用者的 profile 與 preferences。
* 支援 avatar file validation 與 upload state。
* 保存 language 與 theme preferences。
* 產生 unsaved-change、saving、success、failure 與 cancellation states。
* 防止使用者讀取或修改其他使用者設定。

**互動**
* 使用 identity component 判斷 current user。
* 使用 authorization component 強制 current-user ownership。
* 與 UI shell 同步 language、RTL 與 theme state。

**TRACE**
- SRS: `FR-SETTINGS-001`, `FR-SETTINGS-002`, `FR-SETTINGS-003`, `FR-SETTINGS-004`, `FR-SETTINGS-005`, `FR-SETTINGS-006`, `FR-SETTINGS-007`, `NFR-USE-002`

---

### 3.3 Document And Evidence Components

#### SDS-CMP-005

**標題**
File intake and lifecycle component

**描述**
File intake and lifecycle component 負責 file selection、drag/drop intake、document type selection、upload queue state、processing lifecycle、file metadata persistence、file detail 與 soft deletion design。

**責任**
* 管理 file upload intake 與 required document type。
* 呈現 pending、uploading、parsing、indexing、ready、error lifecycle states。
* 保存 file metadata 與 stored file references。
* 提供 file list、filtering、selection 與 right-side detail panel 狀態。
* 管理 soft deletion、30 天 recovery window 與 90 天 purge eligibility。

**互動**
* 與 evidence extraction component 交接 uploaded file content。
* 與 storage component 保存 metadata、file lifecycle state 與 retention markers。
* 與 audit component 記錄 delete 或 admin-sensitive file operations。
* 與 UI shell 呈現 file upload 與 file list design states。

**TRACE**
- SRS: `FR-FILES-001`, `FR-FILES-002`, `FR-FILES-003`, `FR-FILES-004`, `FR-FILES-005`, `FR-FILES-007`, `FR-FILES-008`, `CON-DATA-001`

---

#### SDS-CMP-006

**標題**
Problem Trace extraction and indexing component

**描述**
Problem Trace extraction and indexing component 負責將 uploaded documents 分解為 evidence chunks，將 chunks 映射到 15 個 Problem Trace fields，保存 source/location references，並讓 vector retrieval data 可追溯到 structured file metadata。

**責任**
* 抽取 Problem Trace fragments。
* 對 fragments 標記適用的 Problem Trace field coverage。
* 保存 chunk identifiers、source file references 與 location references。
* 將可檢索表示交給 vector retrieval layer。
* 對 unsupported 或 image-only content 產生明確 unsupported state。

**互動**
* 從 file lifecycle component 接收 uploaded content。
* 與 storage component 保存 structured fragments。
* 與 vector retrieval adapter 建立 searchable evidence。
* 將 parsed field coverage 回傳 UI surfaces。

**TRACE**
- SRS: `FR-FILES-003`, `FR-FILES-005`, `FR-FILES-006`, `FR-SEARCH-003`, `NFR-REL-001`, `NFR-USE-001`, `BA-TRACE-001`

---

### 3.4 Consultation Components

#### SDS-CMP-007

**標題**
Consultation orchestration component

**描述**
Consultation orchestration component 負責 problem-centered search flow。它接收 frontend-provided conversation context，判斷是否需要 clarification，協調 retrieval，並交由 answer assembly component 產生 structured Problem Trace answer。

**責任**
* 接收 support question 與 frontend-maintained context。
* 判斷 context 是否足以可靠 retrieval。
* 產生 clarification question state 或進入 retrieval state。
* 允許 user skip clarification。
* 保持 backend stateless conversation handling。

**互動**
* 與 UI shell 交換 consultation state。
* 與 vector retrieval adapter 取得 relevant evidence chunks。
* 與 answer assembly component 交接 retrieved evidence。
* 與 AI adapter 協調 clarification 或 answer-related AI operation。

**TRACE**
- SRS: `FR-SEARCH-001`, `FR-SEARCH-002`, `FR-SEARCH-003`, `FR-SEARCH-005`, `FR-SEARCH-008`, `CON-DATA-001`

---

#### SDS-CMP-008

**標題**
Problem Trace answer assembly component

**描述**
Problem Trace answer assembly component 負責把 retrieved evidence 組裝為 structured Problem Trace answer。Answer 必須包含 15 個 RAG fields、三個固定分類、source references、confidence/similarity display data、missing information 與 inline trace model。

**責任**
* 組裝 `Problem Profile`、`Cause & Scope`、`Resolution` 三分類 answer。
* 對 populated fields 保存 source references。
* 對 missing 或 unsupported fields 明確標示。
* 產生 answer confidence 與 per-chunk similarity display data。
* 提供 inline trace expand/collapse 與 full trace show/hide 所需資料。

**互動**
* 從 consultation orchestration component 接收 retrieved evidence。
* 與 AI adapter 協調 structured answer generation。
* 與 UI shell 呈現 answer card、confidence indicator 與 trace blocks。
* 與 feedback component 交接 answer、query context 與 evidence references。

**TRACE**
- SRS: `FR-SEARCH-004`, `FR-SEARCH-005`, `FR-SEARCH-006`, `FR-SEARCH-007`, `NFR-REL-001`, `NFR-USE-001`, `BA-TRACE-001`

---

### 3.5 Feedback And Operations Components

#### SDS-CMP-009

**標題**
Feedback and enrichment component

**描述**
Feedback and enrichment component 負責 answer rating、quick tags、comments、AI self-evaluation、feedback records、Chat History、New Issue creation、issue creation confirmation 與 Feedback History。它把 missing 或 clarified Problem Trace field data 轉換為可 review 的 enrichment records。

**責任**
* 接收 5-star half-star rating 並轉換為 10-point scale。
* 保存 tags、comment、related answer、query context 與 timestamp。
* 觸發 AI self-evaluation，保存五個 0-10 dimensions。
* 管理 New Issue 的 15-field capture 與 linked evidence。
* 提供 Chat History 與 Feedback History 所需 summary/detail state。

**互動**
* 從 answer assembly component 接收 answer 與 trace references。
* 與 AI adapter 協調 self-evaluation。
* 與 storage component 保存 feedback 與 New Issue records。
* 與 evidence extraction/indexing component 在 validation 後銜接 Issue evidence。
* 與 UI shell 呈現 feedback panel、history 與 confirmation。

**TRACE**
- SRS: `FR-FEEDBACK-001`, `FR-FEEDBACK-002`, `FR-FEEDBACK-003`, `FR-FEEDBACK-004`, `FR-FEEDBACK-005`, `FR-FEEDBACK-006`, `FR-FEEDBACK-007`, `FR-FEEDBACK-008`, `BA-FEEDBACK-001`

---

### 3.6 LLM Provider And Model Configuration Components

#### SDS-CMP-010

**標題**
LLM provider and model configuration component

**描述**
LLM provider and model configuration component 負責 admin-only 全域 LLM provider/model 設定的抽象設計：provider family 選擇（OpenAI、Claude、Ollama）、generation model 與 embedding model 分離設定，以及 per-provider model list / allowlist 管理（static defaults、admin-maintained entries、provider discovery、Ollama local discovery 四種來源）。一般 user 不可檢視或修改此設定；所有 authenticated users 共用 admin 設定的 active provider/model。

**責任**
* 提供 provider family 與 model 的全域、admin-only 設定介面設計。
* 分離 generation model 與 embedding model 兩組獨立設定。
* 管理每個 provider family 的 model list / allowlist，整合四種來源。
* 保持設定變更僅由 admin 觸發，並交由 authorization component 驗證權限。

**互動**
* 使用 authorization component（`SDS-CMP-002`）驗證 admin 權限。
* 與 LLM admin configuration adapter（`SDS-INT-005`）交接設定的讀取與保存。
* 與 audit component 記錄設定變更（比照既有 account administration 記錄慣例）。
* 與 UI shell 呈現 LLM settings 畫面狀態。

**TRACE**
- SRS: `FR-LLM-001`, `FR-LLM-002`, `FR-LLM-003`, `FR-LLM-009`, `CON-LLM-001`

---

## 4. Interaction & Data Flow

#### SDS-FLOW-001

**標題**
Authentication and protected access flow

**描述**
使用者提交 credentials 後，identity component 驗證 account status 與 password。成功時建立 JWT session 並進入 authenticated UI shell；失敗、locked、expired 或 unauthorized outcomes 分別映射到 login error、account locked、login redirect 或 forbidden UI state。Backend protected operations 每次都經 authorization component 判斷。

**TRACE**
- SRS: `FR-AUTH-001`, `FR-AUTH-002`, `FR-AUTH-003`, `FR-AUTH-004`, `FR-AUTH-011`, `NFR-SEC-001`

---

#### SDS-FLOW-002

**標題**
Upload to searchable evidence flow

**描述**
使用者選擇 document type 並 upload files。File lifecycle component 維護 queue state，成功 upload 後交由 extraction component parsing、field mapping 與 indexing。Ready state 回傳 parsed field coverage；unsupported、failed parsing 或 indexing errors 回傳明確 state。Structured metadata、stored file reference、fragments 與 vector references 彼此保持 traceable。

**TRACE**
- SRS: `FR-FILES-001`, `FR-FILES-002`, `FR-FILES-003`, `FR-FILES-004`, `FR-FILES-005`, `FR-FILES-006`, `NFR-PERF-001`, `NFR-REL-001`

---

#### SDS-FLOW-003

**標題**
Problem consultation and answer flow

**描述**
Frontend 將 current question 與 conversation context 傳給 consultation orchestration component。若 context 不足，系統回傳 clarification state；若足夠或 user skips clarification，系統執行 retrieval，取得 relevant evidence chunks，並組裝 structured Problem Trace answer、confidence、similarity 與 inline trace data。

**TRACE**
- SRS: `FR-SEARCH-001`, `FR-SEARCH-002`, `FR-SEARCH-003`, `FR-SEARCH-004`, `FR-SEARCH-005`, `FR-SEARCH-006`, `FR-SEARCH-007`, `FR-SEARCH-008`

---

#### SDS-FLOW-004

**標題**
Feedback to enrichment flow

**描述**
使用者從 answer 提交 rating、tags 與 optional comment。Feedback component 保存 feedback record，觸發 AI self-evaluation，並更新 Chat History。當使用者建立 New Issue 時，系統以 source query、related answer、linked evidence 與 15 Problem Trace fields 建立 enrichment record；validation 後可成為 retrievable Issue evidence。

**TRACE**
- SRS: `FR-FEEDBACK-001`, `FR-FEEDBACK-002`, `FR-FEEDBACK-003`, `FR-FEEDBACK-004`, `FR-FEEDBACK-005`, `FR-FEEDBACK-006`, `FR-FEEDBACK-007`, `FR-FEEDBACK-008`, `BA-FEEDBACK-001`

---

#### SDS-FLOW-005

**標題**
Retention and purge flow

**描述**
Audit records、deleted file markers、stored file content 與 indexed content 由 operational retention design 管理。Audit logs 在 90 天後清除。Deleted files 在 30 天內保持 recoverable state，90 天後 purge stored content 與 indexed content。Conversation history 不由 backend persisted；只有 feedback 與 New Issue records 作為明確例外進入 persistent records。

**TRACE**
- SRS: `FR-AUTH-007`, `FR-FILES-008`, `FR-SEARCH-008`, `CON-DATA-001`, `NFR-PORT-001`

---

#### SDS-FLOW-006

**標題**
LLM configuration save and test-connection flow

**描述**
Admin 在 LLM settings 畫面選擇 provider family、model 與必要參數後，可將「儲存設定」與「測試連線」視為兩個分離操作：即使目前無法連線到 provider，admin 仍可儲存 configuration；儲存後可針對目前輸入或已儲存的設定隨時執行 test connection。Test connection 結果只做為診斷性的 test-connection state 呈現，系統不保存「configuration 是否已驗證」這個狀態。

**TRACE**
- SRS: `FR-LLM-004`, `FR-LLM-005`, `FR-LLM-006`

---

#### SDS-FLOW-007

**標題**
LLM-dependent workflow blocked and unblocked flow

**描述**
系統以 active provider/model 是否已設定、`.env` provider secret 是否可讀取，以及最近一次 runtime connection state 是否成功，作為 blocked/unblocked 判定基礎。當判定為無有效 LLM configuration 時，upload、search 等 LLM-dependent workflows 整體進入 blocked 狀態並顯示明確原因；判定恢復有效後，這些 workflows 應可重新使用。此判定邏輯集中設計，供 upload flow（`SDS-FLOW-002`）與 consultation flow（`SDS-FLOW-003`）共用，避免各自重複定義判定基礎。

**TRACE**
- SRS: `FR-LLM-008`, `BA-LLM-001`

---

## 5. Interfaces & Adapters

#### ID: SDS-INT-001

**描述**
UI-to-API interface 是 authenticated SPA 與 backend application services 的 conceptual contract。它傳遞 identity/session state、current user context、file upload state、conversation context、retrieval/answer requests、feedback submissions 與 admin operations。此 interface 必須支援 clear error states 與 UI design references。

**TRACE**
- SRS: `FR-UI-001`, `FR-API-001`, `FR-AUTH-004`, `FR-SEARCH-008`, `NFR-USE-002`

---

#### ID: SDS-INT-002

**描述**
Storage interface 抽象化 structured records、stored files、Problem Trace fragments、audit records、feedback records、New Issue records 與 lifecycle/retention markers。此 interface 必須保留 source evidence 與 derived outputs 的 stable references，但不在 SDS 中定義 concrete schemas。

**TRACE**
- SRS: `FR-DATA-001`, `FR-FILES-004`, `FR-FILES-006`, `FR-FEEDBACK-005`, `CON-DATA-001`

---

#### ID: SDS-INT-003

**描述**
AI service adapter interface 抽象化 document field extraction、clarification support、structured answer generation、embedding-related operation 與 AI self-evaluation。此 adapter 必須讓 failure、unavailable service、low confidence 與 missing information 可被上層 components 呈現。

**TRACE**
- SRS: `FR-SEARCH-002`, `FR-SEARCH-004`, `FR-SEARCH-006`, `FR-FEEDBACK-004`, `NFR-REL-001`, `CON-STACK-001`

---

#### ID: SDS-INT-004

**描述**
SMTP adapter interface 抽象化 mail configuration、connectivity testing、password reset delivery、welcome or notification delivery 與 mail failure reporting。此 adapter 由 admin-configured settings 驅動，不依賴 mandatory third-party mail SaaS。

**TRACE**
- SRS: `FR-AUTH-005`, `FR-AUTH-008`, `FR-AUTH-010`, `FR-AUTH-011`, `NFR-REL-001`, `CON-STACK-001`

---

#### ID: SDS-INT-005

**描述**
LLM admin configuration adapter interface 抽象化 admin-only LLM provider/model 設定的讀取與保存：provider family 選擇、generation/embedding model 分離設定、per-provider model list 管理、`.env` provider secret 讀取（不回傳明文）、save configuration 與 test connection 的分離操作。此 adapter 與 `SDS-INT-003`（runtime AI service adapter）語意分開：`SDS-INT-005` 處理 admin 設定時機的讀寫，`SDS-INT-003` 處理 runtime AI 呼叫時機的服務互動；兩者共用同一組底層 provider client，但介面契約與呼叫時機不同。

**TRACE**
- SRS: `FR-LLM-001`, `FR-LLM-002`, `FR-LLM-003`, `FR-LLM-004`, `FR-LLM-005`, `FR-LLM-009`, `CON-LLM-001`

---

## 6. Cross-Cutting Concerns

#### ID: SDS-XCUT-001

**描述**
Security concern 要求所有 protected backend operations 經 authorization component 判斷，passwords、SMTP secrets 與 LLM provider secrets 不得 plaintext exposed，account status 必須在 login 與 protected access flows 中被尊重。任何讀取路徑（admin UI、API response、log）都不得回傳或記錄 LLM provider secret 明文。

**TRACE**
- SRS: `NFR-SEC-001`, `NFR-SEC-002`, `NFR-LLM-001`, `FR-AUTH-004`, `FR-AUTH-005`, `FR-AUTH-006`, `FR-AUTH-011`, `FR-LLM-004`

---

#### ID: SDS-XCUT-002

**描述**
Traceability concern 要求 uploaded documents、Problem Trace fragments、retrieved chunks、answer fields、feedback records 與 New Issue records 保持 stable references。Populated answer fields 必須連結 source evidence，missing fields 不得以 unsupported content 補齊。

**TRACE**
- SRS: `BA-TRACE-001`, `FR-FILES-006`, `FR-SEARCH-004`, `FR-SEARCH-007`, `FR-FEEDBACK-006`, `NFR-MAINT-001`

---

#### ID: SDS-XCUT-003

**描述**
RAG field consistency concern 要求 15 個 Problem Trace fields 在 Upload Ready、File Detail、Search Answer、New Issue 與 Feedback History 中使用相同三分類、相同順序與相同 covered/missing semantics，且 field status 不只依賴顏色。

**TRACE**
- SRS: `NFR-USE-001`, `FR-FILES-003`, `FR-FILES-008`, `FR-SEARCH-004`, `FR-FEEDBACK-006`, `FR-FEEDBACK-008`

---

#### ID: SDS-XCUT-004

**描述**
UI accessibility and responsiveness concern 要求 UI shell 與 screen-specific surfaces 遵循 `docs/design/` 與 `docs/design/ui-components.md`，包含 keyboard access、focus state、WCAG 2.1 AA、responsive layout、RTL language support 與 non-overlapping controls。

**TRACE**
- SRS: `FR-UI-001`, `FR-SETTINGS-004`, `NFR-USE-002`, `CON-UI-001`

---

## 7. Error Handling Strategy

#### ID: SDS-ERR-001

**描述**
Error handling design 將 errors 與 exceptional outcomes 視為可呈現狀態，而不是隱藏的 technical failure。Login failure、expired session、forbidden access、locked account、unsupported file、oversized file、processing failure、no retrieval results、low confidence、mail failure、AI unavailable 與 validation failure 都必須映射到清楚的 domain/UI state。

**TRACE**
- SRS: `FR-AUTH-001`, `FR-AUTH-004`, `FR-AUTH-011`, `FR-FILES-002`, `FR-FILES-005`, `FR-SEARCH-005`, `FR-SEARCH-006`, `FR-AUTH-008`, `FR-API-001`, `NFR-REL-001`

---

## 8. Deployment & Operational Design

#### ID: SDS-OPS-001

**描述**
Operational design 保留 self-hosted local-first execution model。Core data 與 vector retrieval stay local；external interactions 經可設定的 AI provider adapter（OpenAI、Claude、Ollama 三個初始 provider families，由 admin 設定 active provider/model）與 SMTP adapter。系統設計不得要求 Redis、mandatory mail SaaS、SSR 或其他未核准 infrastructure。

**TRACE**
- SRS: `NFR-PORT-001`, `CON-STACK-001`, `CON-LLM-001`, `FR-AUTH-003`, `FR-AUTH-008`, `FR-FILES-004`

---

#### ID: SDS-OPS-002

**描述**
Observability and lifecycle design 要求 long-running operations、audit events、file lifecycle states、feedback/self-evaluation state、retention eligibility 與 purge outcomes 都具備可觀察狀態。使用者可見狀態應回到 UI surfaces；administrative/security records 應進入 audit 或 operational records。

**TRACE**
- SRS: `NFR-PERF-001`, `FR-AUTH-007`, `FR-FILES-002`, `FR-FILES-003`, `FR-FILES-008`, `FR-FEEDBACK-004`, `CON-DATA-001`

---

#### ID: SDS-OPS-003

**描述**
LLM runtime connection observability 要求系統記錄實際 runtime 呼叫 active LLM provider（upload extraction、search answer generation、embedding、AI self-evaluation）時的連線結果，作為與 test connection 診斷結果分開的 runtime connection state log。此 log 是 `SDS-FLOW-007` blocked/unblocked 判定的依據之一，且不得記錄 provider secret 明文。

**TRACE**
- SRS: `FR-LLM-007`, `NFR-LLM-001`

---

## Appendix A. Traceability Policy (Informative)

本 SDS 的每個 `SDS-*` item 必須追溯到 selected SRS baseline 的 `FR-*`、`NFR-*`、`BA-*` 或 `CON-*` IDs。後續 CAS、CIS、CSS、STS 與 task decomposition 應保留 SDS ID 與 SRS ID 的雙向 traceability。若 SRS trace ID retired、split 或 merged，受影響的 SDS items 必須 review。

---

## Appendix B. Authoring and Structural Constraints (Informative)

* Section hierarchy 與 numbering 固定。
* 所有 design items 必須宣告 ID。
* 不得在定義欄位外加入無追溯 narrative design content。
* SDS 不得描述 programming-language implementation details。

---

## Appendix C. Notes

目前沒有阻塞 SDS 的未決問題。Objective front matter 仍標為 `draft`，但 `.adc/status.md` 標示 current objective approved，且本次 user command 明確要求 `/adc-generate sds`。

**v0.2.0 補充：** 本次修訂由 `docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md` 治理，人類已透過直接執行 `/adc-generate sds` 確認該 Boundary（見其 §8 確認）。新增的 `SDS-INT-005` 與既有 `SDS-INT-003` 語意分開的決策、`SDS-FLOW-007` 維持獨立、以及 `refs.objective` 主值維持 `o00`，均已於 `docs/workflow/interviews/sds-i01-llm-connection-model-configuration.md` 訪談中由使用者確認。`/adc-review sds` 已 `approved`（見 `docs/reports/review/review-sds-o01-llm-connection-model-configuration.md`），依 `.adc/skills/review/sds.md` §5 執行規則第 4 項，approved 結果直接將本文件 `meta.status` 更新為 `confirmed`。
