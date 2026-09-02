---
id: srs-software-issue-assistant-product-baseline
document: Software Requirements Specification
version: 0.2.0
status: confirmed
requirements_baseline: srs
author: human user
generate: AI Model
owner_role: system-analyst
refs:
  objective: docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
  boundary: docs/workflow/boundaries/srs-b00-software-issue-assistant-product-baseline.md
  interview: docs/workflow/interviews/i01-i00-software-issue-assistant-product-baseline.md
  impact_report: null
  source_sba: null
  source_sfr: null
  source_snfr: null
  transform: null
  upstream:
    - docs/formulation/goals/g00-product-goals-roadmap.md
    - docs/formulation/intents/i00-software-issue-assistant-product-baseline.md
    - docs/workflow/interviews/i00-g00-product-goals-roadmap.md
    - docs/workflow/interviews/i01-i00-software-issue-assistant-product-baseline.md
    - docs/formulation/goals/g00-product-goals-roadmap.md  # g01 已合併進 g00
    - docs/formulation/intents/i00-software-issue-assistant-product-baseline.md
    - docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
    - docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md
    - docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md
    - docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md
    - docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md
  primary: docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
  related:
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
    - docs/design/components.html
    - docs/design/ui-components.md
    - docs/design/llm_settings.html
    - docs/design/zh-tw/llm_settings.html
trace_ids:
  - FR-AUTH-001
  - FR-AUTH-002
  - FR-AUTH-003
  - FR-AUTH-004
  - FR-AUTH-005
  - FR-AUTH-006
  - FR-AUTH-007
  - FR-AUTH-008
  - FR-AUTH-009
  - FR-AUTH-010
  - FR-AUTH-011
  - FR-SETTINGS-001
  - FR-SETTINGS-002
  - FR-SETTINGS-003
  - FR-SETTINGS-004
  - FR-SETTINGS-005
  - FR-SETTINGS-006
  - FR-SETTINGS-007
  - FR-FILES-001
  - FR-FILES-002
  - FR-FILES-003
  - FR-FILES-004
  - FR-FILES-005
  - FR-FILES-006
  - FR-FILES-007
  - FR-FILES-008
  - FR-SEARCH-001
  - FR-SEARCH-002
  - FR-SEARCH-003
  - FR-SEARCH-004
  - FR-SEARCH-005
  - FR-SEARCH-006
  - FR-SEARCH-007
  - FR-SEARCH-008
  - FR-FEEDBACK-001
  - FR-FEEDBACK-002
  - FR-FEEDBACK-003
  - FR-FEEDBACK-004
  - FR-FEEDBACK-005
  - FR-FEEDBACK-006
  - FR-FEEDBACK-007
  - FR-FEEDBACK-008
  - FR-UI-001
  - FR-API-001
  - FR-DATA-001
  - NFR-PERF-001
  - NFR-SEC-001
  - NFR-SEC-002
  - NFR-REL-001
  - NFR-USE-001
  - NFR-USE-002
  - NFR-MAINT-001
  - NFR-PORT-001
  - BA-SCOPE-001
  - BA-TRACE-001
  - BA-FEEDBACK-001
  - CON-STACK-001
  - CON-DATA-001
  - CON-UI-001
  - FR-LLM-001
  - FR-LLM-002
  - FR-LLM-003
  - FR-LLM-004
  - FR-LLM-005
  - FR-LLM-006
  - FR-LLM-007
  - FR-LLM-008
  - FR-LLM-009
  - NFR-LLM-001
  - BA-LLM-001
  - CON-LLM-001
created: 2026-08-27
updated: 2026-08-31
---

# 軟體需求規格書（SRS）

> 產生邊界：`docs/workflow/boundaries/srs-b00-software-issue-assistant-product-baseline.md`
> 本文件必須維持在 target Boundary 內，並保留 Objective 與 upstream refs。
> 本 SRS 是 consolidated `srs` requirements baseline；除非執行明確的 split 或 merge transformation，否則不得與 role-split SFR/SNFR/SBA output 混用。

---

## 變更紀錄

| 版本  | 日期       | 作者     | 說明                                                                                                                                                                                                                                                                                                                                                                           |
| ----- | ---------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 0.1.0 | 2026-08-27 | AI Model | 依據 objective `o00-software-issue-assistant-product-baseline` 產生初版 SRS，並轉為繁體中文內容。                                                                                                                                                                                                                                                                              |
| 0.2.0 | 2026-08-31 | AI Model | 依據 `docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md` 與已 confirmed 的 objective `o01-llm-connection-model-configuration`，新增 LLM Provider and Model Configuration 功能區（`FR-LLM-001`–`009`、`NFR-LLM-001`、`BA-LLM-001`、`CON-LLM-001`），並延伸 `FR-UI-001` 納入 `docs/design/llm_settings.html`。既有 `srs-b00` 範圍內容與 Trace ID 保持不變。 |

---

## 1. 簡介

### 1.1 目的

本 SRS 定義 Software Issue Assistant 的 consolidated product requirements。它建立一組需求基線，支援一個 self-hosted 支援診斷助理，協助 FAE、CTS 與技術支援工程師把上傳的支援文件轉換成 evidence-backed Problem Trace answers。

本 SRS 用於支援後續 system design、test strategy、implementation planning 與 traceability；除 Objective 已確認的技術與產品約束外，本文件保持 solution-neutral。

### 1.2 範圍

Software Issue Assistant 涵蓋六個功能區：

* Auth：使用者認證、JWT session 行為、protected access、role management、audit logging、SMTP-backed mail flows 與 account management。
* Settings：個人 profile、avatar、language、theme、unsaved-change handling 與 personal privacy。
* Files：document upload、upload queue、parsing/indexing lifecycle、file persistence、supported formats、evidence chunking、file list、file detail 與 soft deletion。
* Search：problem-centered chat、clarification、retrieval、structured Problem Trace answers、answer states、confidence scoring、inline trace display 與 stateless backend conversation handling。
* Feedback：answer rating、tags、comments、AI self-evaluation、feedback history、New Issue creation 與 knowledge enrichment。
* LLM Configuration：admin-only 全域 LLM provider 與 model 設定、per-provider model list / allowlist 管理、save/test connection 分離、runtime connection state log，以及 LLM-dependent workflows 的 blocked/unblocked 行為。

本 SRS 不定義詳細 API endpoints、database schemas、vector collection schemas、UI component implementation、task decomposition、source code、test code、deployment automation，或精確 LLM provider model allowlist 內容。

### 1.3 定義、縮寫與術語

| 術語                        | 說明                                                                                                                               |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Software Issue Assistant    | 本 SRS 所描述的產品。                                                                                                              |
| Problem Trace               | 一種方法論，將支援問題、診斷、證據、workaround、solution 與 verification 視為 first-class knowledge。                              |
| RAG                         | Retrieval-augmented generation。                                                                                                   |
| Problem Trace Fragment      | 從文件抽取並映射到一個或多個 Problem Trace fields 的結構化 evidence chunk。                                                        |
| Problem Profile             | RAG 分類，包含 `problem_description`、`observed_symptoms`、`problem_determination_method`、`special_environment`、`dependencies`。 |
| Cause & Scope（原因與範圍） | RAG 分類，包含 `suspected_cause`、`confirmed_cause`、`affected_version`、`impact`、`missing_information`。                         |
| Resolution                  | RAG 分類，包含 `solution`、`workaround`、`verification`、`fixed_version`、`decision`。                                             |
| FAE                         | Field Application Engineer。                                                                                                       |
| CTS                         | Customer Technical Support。                                                                                                       |
| JWT                         | JSON Web Token。                                                                                                                   |
| SMTP                        | Simple Mail Transfer Protocol。                                                                                                    |
| OSS                         | Open-source software。                                                                                                             |
| Admin                       | 可管理帳號、角色、audit logs、SMTP settings、LLM provider/model settings、文件上傳與搜尋的使用者角色。                             |
| User                        | 可管理個人設定、上傳文件、搜尋、檢視答案、提交回饋與建立 New Issue 的一般 authenticated role。                                     |
| Provider family             | 一組 LLM provider 的分類，本 SRS 初始支援 OpenAI、Claude、Ollama 三個 provider families。                                          |
| Generation model            | 用於 clarification、answer generation 與 AI self-evaluation 的 LLM model 設定。                                                    |
| Embedding model             | 用於 document indexing 與 retrieval 的 embedding model 設定，與 generation model 分開設定。                                        |
| Runtime connection state    | 系統對 active LLM provider/model 實際呼叫時觀察到的連線結果，與一次性的 test connection 結果分開記錄。                             |

### 1.4 參考

* `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
* `docs/workflow/boundaries/srs-b00-software-issue-assistant-product-baseline.md`
* `docs/formulation/goals/g00-product-goals-roadmap.md`
* `docs/formulation/intents/i00-software-issue-assistant-product-baseline.md`
* `docs/workflow/interviews/i00-g00-product-goals-roadmap.md`
* `docs/workflow/interviews/i01-i00-software-issue-assistant-product-baseline.md`
* `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
* `docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md`
* `docs/formulation/goals/g00-product-goals-roadmap.md` (g01 已合併)
* `docs/formulation/intents/i00-software-issue-assistant-product-baseline.md`
* `docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md`
* `docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md`
* `docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md`
* `docs/design/ui-components.md`
* front matter `refs.related` 所列的 `docs/design/*.html`

### 1.5 文件概覽

第 2 節描述產品脈絡、使用者類型、operating environment、constraints、assumptions 與 dependencies。第 3 節定義 functional requirements。第 4 節定義 non-functional requirements。第 5 節定義 business rules。第 6 節定義產品層級的 interface requirements。

---

## 2. 整體描述

### 2.1 產品觀點

Software Issue Assistant 是一個 self-hosted web application，服務需要從分散文件中診斷技術問題的支援工程師。產品會把上傳的 tickets、logs、wiki pages、meeting notes、bug reports、changelogs 與 issue records 組織成 Problem Trace evidence，並透過 clarification、retrieval、answer generation、trace display 與 feedback 支援 problem-centered consultation。

本產品不是 generic chatbot，也不是只做 document summary 的 knowledge base。它必須把 problem determination、evidence、missing information 與 verification 明確保留為 answer workflow 的一部分。

### 2.2 產品功能

產品必須提供：

* Authentication 與 role-based access control。
* Personal settings 與 preferences。
* File upload、parsing、indexing 與 file management。
* Problem-centered search 與 structured answer generation。
* Evidence citation、confidence scoring 與 inline trace display。
* Answer rating、AI self-evaluation、feedback history 與 New Issue enrichment。
* 在 files、answers、upload completion、New Issue 與 feedback history 中一致呈現 RAG field coverage。
* Admin-only 全域 LLM provider/model 設定，包含 save/test connection 分離、per-provider model list 管理與 runtime connection state log。

### 2.3 使用者類型與特性

| 使用者類型       | 特性                                                                                                                                          |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Admin            | 管理 user accounts、roles、audit logs、SMTP settings、document upload、search 與 operational review。                                         |
| User             | 使用 personal settings、上傳 documents、執行 problem-centered search、檢視 answers、提交 feedback、建立 New Issue enrichment records。        |
| Support engineer | 角色中立的目標 persona，包含 FAE、CTS、technical support engineer、solution engineer、product support engineer 與 customer success engineer。 |

### 2.4 操作環境

產品預期採 OSS self-hosted deployment。已確認產品約束包含 React + TypeScript SPA frontend、Python 3.12 + FastAPI REST API backend、SQLite structured storage、ChromaDB vector storage、JWT sessions，以及 administrator-configured SMTP。LLM 與 embedding provider 已由 `CON-LLM-001`（延伸 `CON-STACK-001`）擴充為 admin 可設定的 OpenAI、Claude、Ollama 三個初始 provider families，不再限定單一 OpenAI API provider。

### 2.5 設計與實作約束

本 SRS 保留以下已確認約束，但不定義 implementation internals：

* Frontend baseline 是 React + TypeScript SPA。
* Backend baseline 是 Python 3.12 + FastAPI REST API。
* Structured application data、session-related records 與 audit logs 使用 SQLite。
* Vector retrieval data 使用 ChromaDB。
* LLM and embedding provider 支援 OpenAI、Claude、Ollama 三個初始 provider families，由 admin 全域設定；secret configuration 保存於 `.env`。
* Session 使用 JWT。
* Mail delivery 使用 user-configured SMTP。
* UI behavior、state、responsive behavior、accessibility 與 design tokens 必須遵循 `docs/design/` 與 `docs/design/ui-components.md`。

### 2.6 假設與依賴

* 使用者可以提供含有部分或完整 issue evidence 的支援文件。
* 上傳文件可能無法完整覆蓋 15 個 Problem Trace fields。
* Clarification 可在 retrieval 前或 New Issue enrichment 期間補足缺失的 problem context。
* Admin 可在依賴 mail 的流程完成前設定 SMTP。
* 需要 AI extraction、answer generation、clarification、embedding 或 self-evaluation 時，admin 已設定且目前判定為有效的 LLM configuration 可用；若無有效設定，相關 LLM-dependent workflows 依 `FR-LLM-008` 整體 blocked。
* 系統能區分 missing information 與 evidence-backed information。
* Admin 可存取 `.env` 或部署環境，以設定 provider secret configuration。

---

## 3. 功能需求

> 每個 functional requirement 都必須可唯一識別、可追溯且可測試。

### 3.1 Authentication 與 Access Control

#### FR-AUTH-001

**標題**
使用者登入

**描述**
系統應允許使用者以 email address 與 password 登入。登入成功後，系統應建立 session 並導向 authenticated application area。登入失敗時，系統應顯示清楚的 failure state；在 product security policy 允許時，可區分帳號與密碼驗證失敗。

**理由**
Authenticated access 是所有 protected product functions 的入口。

**驗收條件**
* 使用 active account 的 valid credentials 時，login 成功並顯示 authenticated application。
* 使用 invalid credentials 時，login 失敗並顯示 error state。
* Login screen 遵循 `docs/design/login.html`。

---

#### FR-AUTH-002

**標題**
使用者登出

**描述**
系統應允許 authenticated user 登出。Logout 應在確認後清除 active session，並將使用者重新導向 `/login`。

**理由**
使用者需要明確方式結束 authenticated access。

**驗收條件**
* Logout 在結束 session 前顯示 confirmation dialog。
* 確認 logout 後清除 session 並重新導向 `/login`。
* 取消 logout 時保留目前 session。
* Confirmation flow 遵循 `docs/design/logout_confirmation.html`。

---

#### FR-AUTH-003

**標題**
JWT-based session management

**描述**
系統應使用 JWT 管理 session。Session 應有明確 expiration time；session 過期後，使用者應回到 login flow。

**理由**
JWT 支援已確認的 OSS self-hosted 與 local-first deployment direction，且不需要獨立 session service。

**驗收條件**
* Authenticated requests 可與 valid JWT session 關聯。
* Expired sessions 會被拒絕。
* Frontend 可由 token state 判斷 session status。

---

#### FR-AUTH-004

**標題**
Protected routes 與 authorization

**描述**
系統應阻止 unauthenticated users 存取 protected pages，並對 protected backend APIs 強制執行 authorization。Unauthorized access 應回傳 403 response，並顯示包含 required role、current role、return action 與 contact administrator action 的 forbidden state。

**理由**
Security 必須由 backend APIs 強制執行，並在 UI 中清楚呈現。

**驗收條件**
* Unauthenticated users 存取 protected pages 時會重新導向 `/login`。
* Protected backend APIs 會強制 permission checks。
* Permission failures 回傳 403。
* Forbidden screen 遵循 `docs/design/forbidden.html`。

---

#### FR-AUTH-005

**標題**
Password security

**描述**
系統應使用 bcrypt 或等效 password hashing algorithm 儲存 password，並在 login 時驗證 password 且不回傳 plaintext passwords。當 mail settings 可支援 reset delivery 時，系統應支援 password reset。

**理由**
Password handling 必須保護 credential secrecy。

**驗收條件**
* Stored passwords 必須 hashed。
* Login 驗證 password 時不得暴露 plaintext。
* SMTP 已設定時可啟動 password reset。

---

#### FR-AUTH-006

**標題**
Single-role permission model

**描述**
系統應只支援兩種 user roles：`admin` 與 `user`。每個 user account 同一時間只能持有一種 role。Admin users 可管理 accounts、roles、audit logs、uploads 與 search。User role accounts 可管理自己的 profile、upload documents、search 與 submit feedback。

**理由**
已確認的產品模型使用簡單 single-role authorization，以符合 OSS self-hosting。

**驗收條件**
* 使用者不得同時持有 `admin` 與 `user` roles。
* Admin-only navigation 只對 admin users 顯示。
* Backend permission checks 強制執行 role restrictions。
* User management role controls 使用 single-role selection model。

---

#### FR-AUTH-007

**標題**
Audit 與 security logs

**描述**
系統應記錄 login attempts、account status changes、role changes 與重要 admin operations。Audit records 應包含 timestamp、user、operation type、result 與 IP address。Audit logs 應僅供 admin users read-only 存取，user role accounts 不得存取。

**理由**
Admins 需要 security-sensitive activity 的 traceability。

**驗收條件**
* Successful 與 failed login attempts 都會被記錄。
* Account 與 role changes 會被記錄。
* Audit logs 只對 admin users 可見。
* Audit log presentation 遵循 `docs/design/audit_log.html`。

---

#### FR-AUTH-008

**標題**
SMTP mail configuration

**描述**
系統應透過 administrator-configured SMTP settings 提供 mail delivery，設定包含 host、port、username、password 與 encryption mode。Admin users 應能測試 SMTP connectivity。Mail failures 應被記錄，且不得阻斷 unrelated user operations。

**理由**
產品包含 mail features，同時保留 OSS self-hosted deployment，避免依賴特定 external mail SaaS。

**驗收條件**
* Admin users 可設定 SMTP settings。
* Admin users 可測試 SMTP connectivity。
* Password reset 與 account notification flows 使用 configured SMTP。
* Mail errors 會被記錄。
* SMTP settings UI 遵循 `docs/design/smtp_settings.html`。

---

#### FR-AUTH-009

**標題**
Account list 與 search

**描述**
系統應允許 admin users 檢視與搜尋 user accounts。Account list 應顯示 total users、active users、inactive users、email、role、account status、last login time 與 available operations。

**理由**
Admin users 需要 account visibility 與 management entry points。

**驗收條件**
* Admin users 可列出 user accounts。
* Admin users 可依 email、role 與 status 搜尋或篩選。
* User account list 遵循 `docs/design/user_management.html`。

---

#### FR-AUTH-010

**標題**
Account creation 與 management

**描述**
系統應允許 admin users 建立 accounts、指派單一 role、管理 account activation state、手動 unlock locked accounts、reset passwords，並在適用時觸發 account-related notification emails。會改變 account 的 operations 應要求 confirmation，並記錄於 audit logs。

**理由**
Self-hosted instances 需要 local user administration。

**驗收條件**
* Admin users 可用 email、password 與 role 建立 accounts。
* Admin users 可變更使用者的 single role。
* Admin users 可 activate、deactivate、unlock 與 reset passwords。
* Account changes 需要 confirmation。
* Account changes 會被 audit logged。

---

#### FR-AUTH-011

**標題**
Account status management

**描述**
系統應支援 account statuses：`active`、`inactive`、`locked`。Inactive users 不得登入。Locked accounts 應由 failed-login protection 產生，並可由 admin unlock 或由 configured automatic unlock behavior 解鎖。

**理由**
Account lifecycle states 是 access control 與 login safety 的必要條件。

**驗收條件**
* Active users 在 credentials valid 時可登入。
* Inactive users 不得登入。
* Locked users 會看到 account locked state，內容包含 account、locked time、failure count、expected unlock time、return-to-login action 與 contact administrator action。
* Account locked UI 遵循 `docs/design/account_locked.html`。

---

### 3.2 Personal Settings

#### FR-SETTINGS-001

**標題**
Personal settings page

**描述**
系統應提供 authenticated personal settings page，顯示目前使用者的 profile 與 preferences。

**理由**
使用者需要管理自己的 local account presentation 與 preferences。

**驗收條件**
* Authenticated users 可開啟 personal settings。
* 頁面只顯示目前使用者的 settings。
* 頁面遵循 `docs/design/personal_settings.html`。

---

#### FR-SETTINGS-002

**標題**
Display name management

**描述**
系統應允許使用者編輯並儲存自己的 display name。

**理由**
Display name 支援 audit、feedback 與 account surfaces 中的使用者識別。

**驗收條件**
* 使用者可更新自己的 display name。
* 顯示 save success 與 failure states。
* 在 navigation 或 cancellation 前呈現 unsaved changes。

---

#### FR-SETTINGS-003

**標題**
Avatar upload

**描述**
系統應允許使用者依 design specification 定義的 supported image formats 與 size limits 上傳自己的 avatar。

**理由**
Avatar support 是已確認 personal settings experience 的一部分。

**驗收條件**
* 使用者可選擇或拖放 avatar file。
* Unsupported file types 或 oversized files 會顯示 error。
* 顯示 upload progress 與 result states。

---

#### FR-SETTINGS-004

**標題**
Interface language selection

**描述**
系統應允許使用者從 English、Traditional Chinese、Simplified Chinese、Japanese、Korean、French、Spanish、Russian 與 Arabic 中選擇 interface language。Arabic 必須支援 right-to-left presentation。

**理由**
Design baseline 要求支援這些 locales 的 multilingual operation。

**驗收條件**
* 使用者可選擇任一 supported language。
* Language preference 跨 sessions 保留。
* Arabic 使用符合 UI contract 的 RTL behavior。

---

#### FR-SETTINGS-005

**標題**
Appearance theme selection

**描述**
系統應允許使用者選擇 `light`、`dark` 或 `system` appearance mode。System mode 應跟隨 operating system color preference。

**理由**
Theme preference 是已確認 personal settings baseline 的一部分。

**驗收條件**
* 使用者可選擇 light、dark 或 system theme。
* Theme changes 會套用到 application。
* Theme preference 跨 sessions 保留。

---

#### FR-SETTINGS-006

**標題**
Settings change states

**描述**
系統應呈現 unsaved changes、saving、success、failure、cancellation，以及帶有 unsaved changes 的 navigation 狀態。

**理由**
Settings 必須避免使用者遺失 pending edits。

**驗收條件**
* Dirty settings 顯示 unsaved-change state。
* 離開 dirty page 時顯示 save、discard 與 stay options。
* Save success 與 failure 以 accessible feedback 呈現。

---

#### FR-SETTINGS-007

**標題**
Personal data privacy

**描述**
系統應限制 personal settings access，讓使用者只能檢視與修改自己的 personal profile 與 preferences。

**理由**
User privacy 必須獨立於 frontend navigation 受到保護。

**驗收條件**
* 使用者不得檢視或編輯其他使用者的 personal settings。
* Backend APIs 對 personal settings 強制執行 current-user ownership。

---

### 3.3 File Upload 與 Management

#### FR-FILES-001

**標題**
File selection 與 upload

**描述**
系統應允許 authenticated users 透過 file picker 或 drag and drop 上傳一個或多個 documents。每次 upload 應要求從 `Ticket`、`Log`、`Wiki`、`Meeting Notes`、`Bug Report`、`Changelog`、`Issue`、`Other` 選擇 document type。

**理由**
Uploaded documents 是 Problem Trace retrieval 的 source evidence。

**驗收條件**
* 使用者可 upload single 與 multiple files。
* 使用者可選擇 required document type。
* Upload entry 遵循 `docs/design/file_upload.html`。

---

#### FR-FILES-002

**標題**
Upload queue 與 progress

**描述**
系統應顯示 upload queue entries，涵蓋 pending、uploading、parsing、indexing、ready 與 error states。每個 queue item 應顯示 file name、size、progress percentage、current stage 與 error message。

**理由**
使用者需要從檔案選擇到 search readiness 的可觀察進度。

**驗收條件**
* Queue entries 顯示 current stage 與 progress。
* Uploading、parsing、indexing entries 在適用時提供 cancellation。
* Ready entries 提供 remove 與 field visibility actions。
* Ready entries 顯示 parsed-field count，例如 `7 / 15 fields parsed`。

---

#### FR-FILES-003

**標題**
Upload processing pipeline

**描述**
系統應以 `Upload`、`Parsing`、`Indexing`、`Ready` 四個階段處理 uploaded files。Ready files 應依 `Problem Profile`、`Cause & Scope`、`Resolution` 顯示 RAG field coverage。

**理由**
四階段 pipeline 讓 document readiness 與 RAG coverage 更清楚。

**驗收條件**
* 每個 uploaded file 可被呈現為四個 processing stages 之一。
* Ready state 表示 search readiness。
* Field coverage 使用 15-field category order 與一致的 covered/missing semantics。

---

#### FR-FILES-004

**標題**
File persistence

**描述**
系統應將 uploaded file content 保存於 local file storage，並將 file metadata 保存於 SQLite。系統應保留 files 與 generated Problem Trace fragments 之間的關聯。

**理由**
Evidence traceability 依賴穩定的 file 與 fragment relationships。

**驗收條件**
* Uploaded file metadata 被持久化。
* Stored file content 可與其 metadata 關聯。
* Problem Trace fragments 保留 source file references。

---

#### FR-FILES-005

**標題**
Supported file formats

**描述**
系統應支援 Markdown、TXT、PDF 與 DOCX uploads，且 single-file size limit 為 20 MB。Unsupported formats、scanned PDFs 與 image-only documents 應顯示清楚的 unsupported-file messages。

**理由**
Supported document baseline 必須明確，以支援 upload validation 與 user expectations。

**驗收條件**
* Markdown、TXT、PDF 與 DOCX files 在 size limit 內時可接受。
* 超過 20 MB 的 files 會被拒絕並顯示清楚訊息。
* Unsupported 與 image-only documents 會被拒絕或標記為 unsupported，並顯示清楚訊息。

---

#### FR-FILES-006

**標題**
Document decomposition

**描述**
系統應將 uploaded documents 分解為 retrievable evidence chunks，並將每個 chunk 映射到適用的 Problem Trace fields。每個 chunk 應保留穩定的 source file 與 location references。

**理由**
Problem-centered retrieval 需要 structured evidence，而不是只有 whole-document similarity。

**驗收條件**
* Documents 會被分解為 evidence chunks。
* Evidence chunks 可與一個或多個 Problem Trace fields 關聯。
* Chunk identifiers 穩定且可追溯到 source files。

---

#### FR-FILES-007

**標題**
File list

**描述**
系統應提供 file list，讓 authenticated users 瀏覽 uploaded files，依 processing status、field coverage count 與 document type 搜尋或篩選，並選取 file 在 right-side detail panel 檢視詳細資訊。

**理由**
使用者需要檢查 corpus 與 uploaded evidence 的 readiness state。

**驗收條件**
* File list 顯示 document type、file name、size 與 parsed-field count。
* List 支援 search 與 filtering。
* 選取 file 時更新 detail panel。
* File list 遵循 `docs/design/file_list.html`。

---

#### FR-FILES-008

**標題**
File operations 與 soft deletion

**描述**
系統應允許 authenticated users 檢視 file details，並使用 soft deletion 刪除 files。Deleted files 應有 30 天 recovery window。Deleted file content 與 indexed content 應於 90 天後 purge。Delete operations 應要求 confirmation 並保留 audit traceability。

**理由**
File management 必須平衡 user control、recovery、auditability 與 data retention。

**驗收條件**
* File detail 顯示 metadata、field coverage、processing timeline 與 delete action。
* Delete 需要 confirmation。
* Deleted files 可在 30 天內恢復。
* Deleted file content 與 index content 於 90 天後移除。
* File detail 保持在 file list right-side panel，不建立獨立頁面。

---

### 3.4 Search 與 Problem Trace Answers

#### FR-SEARCH-001

**標題**
Problem input 與 conversation

**描述**
系統應提供 Problem Trace Search page，讓 authenticated users 輸入支援問題並參與 multi-turn consultation flow。

**理由**
核心工作流程是 problem-centered support consultation。

**驗收條件**
* 使用者可提交 support questions。
* Frontend 保留 visible conversation history。
* Search UI 遵循 `docs/design/issue_trace_chat.html`。

---

#### FR-SEARCH-002

**標題**
Clarification questions

**描述**
當 user input 缺少足以可靠 retrieval 與 answer generation 的 context 時，系統應提出 clarification questions。Clarification 不設定固定輪數限制，直到 relevant Problem Trace fields 足夠清楚；除非使用者選擇 skip clarification。

**理由**
Problem Trace 重視 diagnostic completeness，而不是縮短 conversation。

**驗收條件**
* 系統可在 retrieval 前提出 clarification questions。
* Clarification 可使用 free text、quick options 或其他 supported input forms。
* User answers 會加入 query context。
* 使用者可 skip clarification 並進入 retrieval。

---

#### FR-SEARCH-003

**標題**
Retrieval 與 matching

**描述**
系統應依 user question 與 clarification context，從 uploaded and indexed documents 中 retrieval relevant evidence chunks。Retrieval results 應依 relevance 排序，並可使用 confidence thresholds。

**理由**
Problem-centered answer generation 依賴 relevant evidence retrieval。

**驗收條件**
* Retrieval 使用 current question 與 provided context。
* Retrieved chunks 包含 source attribution 與 similarity information。
* Results 可依 relevance 排序。

---

#### FR-SEARCH-004

**標題**
Structured Problem Trace answer（結構化 Problem Trace 答案）

**描述**
系統應基於 retrieved evidence 產生 structured Problem Trace answer。Answer 應包含固定 15 個 RAG fields，並依 `Problem Profile`、`Cause & Scope`、`Resolution` 分組。每個 populated field 應包含 source references；missing 或 unsupported fields 應明確標示。

**理由**
Answers 必須 evidence-backed、diagnostic，且誠實呈現 gaps。

**驗收條件**
* Answer 包含所有 15 fields 並使用 required category grouping。
* Populated fields 包含 source references。
* Missing information 會被清楚標示。
* Answer summary 在 evidence 支持時突出 solution、affected version、fixed version 等 actionable fields。

---

#### FR-SEARCH-005

**標題**
Answer states

**描述**
系統應以清楚 UI feedback 呈現 `clarifying`、`answering`、`lowConfidence` 與 `no_results` answer states。

**理由**
使用者需要理解系統目前的 consultation state。

**驗收條件**
* 等待 user clarification 時顯示 clarification state。
* Answer generation 期間顯示 answering state。
* Confidence 低於 configured threshold 時顯示 low-confidence state。
* 找不到 relevant evidence 時顯示 no-results state。

---

#### FR-SEARCH-006

**標題**
Confidence 與 similarity display

**描述**
系統應以 0 到 100 的百分比顯示 answer confidence，計算基礎為 retrieved chunk average similarity 與 result-count weighting。Similarity 高於 0.8 為 high confidence，0.6 到 0.8 為 medium confidence，低於 0.6 為 low confidence 並顯示 warning。

**理由**
Confidence transparency 可協助使用者校準對 generated answers 的信任。

**驗收條件**
* Answers 顯示 confidence percentage。
* Referenced chunks 顯示 similarity scores。
* Average similarity 低於 0.6 時觸發 low-confidence warning。
* Confidence 以文字加 visual indicator 呈現，不只依賴顏色。

---

#### FR-SEARCH-007

**標題**
Inline trace display

**描述**
系統應在 Issue Trace Chat page 內 inline 顯示 Problem Trace source details。Trace content 應支援 expand、collapse 與 full trace show/hide behavior。Trace blocks 應顯示 field name、value、source document、confidence 與 similarity。

**理由**
使用者需要在 consultation view 內直接查看 evidence traceability。

**驗收條件**
* Trace details 會在 search page 內 inline 顯示。
* Trace nodes 可 expand 與 collapse。
* Full trace visibility 可 toggle。
* Trace behavior 遵循 `docs/design/issue_trace_chat.html`。

---

#### FR-SEARCH-008

**標題**
Stateless backend conversation handling

**描述**
Backend 不得持久化 user conversation history。Frontend 應維護 conversation context，並在每個 search、clarification、retrieval 與 answer request 中包含足夠 context。

**理由**
這保留已確認的 stateless backend product constraint。

**驗收條件**
* Backend requests 可使用 supplied context 獨立處理。
* Conversation history 由 frontend 維護。
* Backend storage 不保存 persisted user conversation transcripts；透過 feedback 或 New Issue records 另行捕捉者除外。

---

### 3.5 Feedback 與 Knowledge Improvement

#### FR-FEEDBACK-001

**標題**
Answer rating

**描述**
系統應在 supported Problem Trace answers 上顯示 feedback panel。使用者應以 5-star input 且支援 half-star 評分。系統應將 user ratings 轉換為 10-point internal scale。Submit action 應在 required rating 被選擇前維持 disabled。

**理由**
Rating 捕捉 answer quality，同時保留已確認的 10-point analytics baseline。

**驗收條件**
* 使用者可選擇 5-star half-star rating。
* Selected rating 會轉換為 10-point scale。
* Submit Feedback 在 rating requirement 滿足前 disabled。

---

#### FR-FEEDBACK-002

**標題**
Quick feedback tags

**描述**
系統應允許使用者為 answer 選擇一個或多個 predefined quick feedback tags。

**理由**
Tags 讓 feedback analysis 不只依賴 numeric scores。

**驗收條件**
* 使用者可選擇 multiple tags。
* Selected tags 會與 feedback 一起保存。

---

#### FR-FEEDBACK-003

**標題**
Feedback comment

**描述**
系統應允許使用者提交 optional free-text feedback comment。

**理由**
Free-text feedback 可捕捉 numeric ratings 與 tags 無法表達的 context。

**驗收條件**
* 使用者可輸入 optional comment。
* Submit 時 comment 會隨 feedback record 保存。

---

#### FR-FEEDBACK-004

**標題**
AI self-evaluation

**描述**
使用者提交 feedback 後，系統應觸發 AI self-evaluation，維度包含 relevance、accuracy、completeness、traceability 與 actionability。每個維度應使用 0-10 score，並與 feedback record 一起保存。

**理由**
Self-evaluation 支援 quality monitoring 與 improvement workflows。

**驗收條件**
* Feedback submission 會觸發 AI self-evaluation。
* Self-evaluation 包含 relevance、accuracy、completeness、traceability、actionability。
* 每個維度使用 0-10 score。
* Self-evaluation results 會與 feedback 一起保存。

---

#### FR-FEEDBACK-005

**標題**
Feedback records 與 chat history

**描述**
系統應持久化 feedback records，內容包含 rating、tags、comment、AI self-evaluation、timestamp、related answer 與 query context。Chat History 應顯示 10-point average answer rating、rated conversation count、low-scoring conversations、New Issues created 與 dimension trends。

**理由**
Support teams 需要 feedback history 與 completed consultations 的 quality analysis。

**驗收條件**
* Feedback records 被持久化。
* Chat History 顯示 answer rating、rated conversation count、low scores、New Issues created 與 dimension trends。
* Chat History 遵循 `docs/design/chat_history.html`。

---

#### FR-FEEDBACK-006

**標題**
New Issue creation 與 knowledge improvement

**描述**
系統應允許使用者從 Problem Trace answer 建立 New Issue。New Issue 應捕捉 source query、related answer、linked evidence，以及依 `Problem Profile`、`Cause & Scope`、`Resolution` 分組的 15 個 Problem Trace fields。New Issue records 應使用 document type `Issue`，且不要求額外的 `type`、`severity`、`status` 或 `source` fields。

**理由**
New Issue records 會把 clarification 與 missing-field discoveries 轉換成可重用 knowledge。

**驗收條件**
* 使用者可從 Issue Trace Chat 開啟 New Issue creation。
* New Issue fields 限定為 15 個 Problem Trace fields，加上 source query、related answer 與 linked evidence。
* New Issue 使用與 search answers、file coverage 相同的三個 RAG 分類。
* Created New Issue records 可在 validation 後成為 retrievable Issue documents。

---

#### FR-FEEDBACK-007

**標題**
Issue creation confirmation

**描述**
New Issue 建立後，系統應顯示包含 new issue identifier 的 confirmation message，並讓該 record 可於 Feedback History 中檢視。

**理由**
使用者需要確認 enrichment 已被捕捉。

**驗收條件**
* New Issue creation 成功時顯示 issue ID。
* Created issues 會出現在 Feedback History。

---

#### FR-FEEDBACK-008

**標題**
Feedback history

**描述**
系統應提供 Feedback History，讓使用者檢視 feedback records 與 New Issue records。Feedback History 應支援依 creator、fields、status 與 search 篩選。Details 應在適用時顯示 issue ID、document type、RAG field coverage 與 New Issue content。

**理由**
Feedback History 支援 answer quality 與 knowledge enrichment state 的 review。

**驗收條件**
* 使用者可檢視 feedback 與 New Issue records。
* Feedback History 支援 required filters。
* Summary statistics 包含 open count 與 fields captured。
* 選取 record 後，在 right-side detail panel 或 drawer 顯示 details。
* Feedback History 遵循 `docs/design/feedback_history.html`。

---

### 3.6 LLM Provider and Model Configuration

#### FR-LLM-001

**標題**
Admin-only 全域 LLM 設定

**描述**
系統應提供 admin-only 的全域 LLM provider 與 model 設定能力。一般 user 不得檢視或修改 provider/model 選擇；所有 authenticated users 共用 admin 設定的 active provider/model。

**理由**
模型選擇會影響成本、品質、延遲與資料路由政策，屬於 operator-level 責任，不應由每位使用者各自決定。

**驗收條件**
* 只有 admin 角色可以檢視與修改 LLM provider/model 設定。
* User 角色無法透過 UI 或直接 API 呼叫選擇或變更 provider/model。
* LLM settings 畫面遵循 `docs/design/llm_settings.html`。

---

#### FR-LLM-002

**標題**
Generation model 與 embedding model 分離設定

**描述**
系統應分別設定 generation model（用於 clarification、answer generation、AI self-evaluation）與 embedding model（用於 indexing 與 retrieval）。兩者不得共用單一設定欄位。

**理由**
Generation 與 embedding models 具有不同 API、成本與相容性限制；產品現有功能同時依賴兩者。

**驗收條件**
* Admin 可分別設定 generation model 與 embedding model。
* 系統不得把兩者視為同一個設定值。

---

#### FR-LLM-003

**標題**
初始 provider families

**描述**
系統應支援 OpenAI、Claude、Ollama 三個初始 provider families 作為 LLM 與 embedding provider 選項。

**理由**
`g01` interview（Q1）已核准把 provider 範圍從單一 OpenAI 擴充為三個 provider families，延伸原先 `CON-STACK-001` 只列 OpenAI 的產品約束。

**驗收條件**
* Admin 可從 OpenAI、Claude、Ollama 三個 provider families 中選擇。
* 系統不因新增 provider families 而移除既有 OpenAI 支援。

---

#### FR-LLM-004

**標題**
Secret configuration 讀取與保護

**描述**
系統應從 `.env` 讀取 provider secret configuration（例如 API key）。Admin UI 與 API 不得顯示或允許編輯 secret 原文；讀取操作應以遮蔽或省略方式呈現 secret 狀態。

**理由**
`i01`/`i04` 已確認 secret 保存於 `.env`，且 admin UI 不應成為 secret 外洩管道。

**驗收條件**
* 系統可從 `.env` 讀取 provider secret。
* Admin UI 與 API 回應都不包含 secret 明文。
* Secret 狀態以「已設定/未設定」等遮蔽方式呈現。

---

#### FR-LLM-005

**標題**
Save configuration 與 test connection 分離

**描述**
系統應把「儲存設定」與「測試連線」視為兩個分離操作。即使目前無法連線到 provider，admin 仍可儲存 configuration；儲存後可隨時針對目前輸入或已儲存的設定執行 test connection。

**理由**
`i02`（Q4）與 `i03`（Q1）已確認 save 與 test 必須分離，允許 admin 在離線或 provider 暫不可用時先保存草稿設定。

**驗收條件**
* 儲存 configuration 不要求先通過 test connection。
* Test connection 可在儲存前或儲存後，針對目前設定值執行。
* Provider 目前無法連線時，configuration 仍可成功儲存。

---

#### FR-LLM-006

**標題**
Test connection state 與 configure state 的區別

**描述**
系統應把 test connection 結果視為診斷性的 test connection state，不得作為系統保存的 configure state。系統不保存「configuration 是否已驗證」這個狀態。

**理由**
`i03`（Q2）已確認：即使 test connection 曾經成功，實際 runtime connection 仍可能因故失敗；保存一個過期的「已驗證」狀態沒有意義，反而可能誤導 admin。

**驗收條件**
* Test connection 執行後，其結果只顯示為當次診斷結果，不寫入 configuration 的持久化欄位。
* 系統不提供「已驗證」或「configure state」這類需要長期保存判定結果的欄位。

---

#### FR-LLM-007

**標題**
Runtime connection state log

**描述**
系統應記錄實際 runtime 呼叫 active LLM provider（例如 upload extraction、search answer generation、embedding、AI self-evaluation）時的連線結果，作為可觀察的 runtime connection state log，與 test connection 的診斷結果分開。

**理由**
`i03`（Q2）已確認：test connection 成功後，實際 runtime connection 仍可能失敗，因此系統需要獨立於 test connection 的 runtime 觀察機制。

**驗收條件**
* 每次 runtime LLM 呼叫失敗時，系統記錄可觀察的 connection state。
* Runtime connection state log 與 test connection 結果在資料與呈現上都可區分。

---

#### FR-LLM-008

**標題**
無有效 LLM 設定時的 blocked workflow 行為

**描述**
當系統判定沒有有效 LLM configuration 時，upload、search 與其他 LLM-dependent workflows 應整體 blocked，並向使用者顯示清楚的原因與後續動作（例如聯繫 admin）。「有效」的判定基礎見 `FR-LLM-009` 與 `BA-LLM-001`。

**理由**
`i02`（Q5）已確認：無有效 LLM 設定時，相關 workflows 應整體 blocked，而非只停用部分 AI-dependent actions。

**驗收條件**
* 沒有有效 LLM configuration 時，upload 與 search 等 LLM-dependent workflows 顯示 blocked 狀態，而非允許使用者進入功能後才失敗。
* Blocked 狀態顯示清楚原因與（如適用）聯繫 admin 的操作路徑。
* 有效 LLM configuration 恢復後，blocked workflows 應可重新使用。

---

#### FR-LLM-009

**標題**
Per-provider model list / allowlist 管理

**描述**
系統應為每個 provider family 提供 model list / allowlist 管理能力，至少支援四種來源：內建 static defaults、admin-maintained custom entries、provider API discovery（可用時），以及 Ollama local model discovery。

**理由**
`i01`（Q3、Q4）已確認：admin 需要管理「可連接哪些模型」的能力，而非只能輸入單一 model ID；`i04`（Q3）進一步確認四種來源。

**驗收條件**
* Admin 可檢視並管理每個 provider 的 model list。
* Model list 來源至少涵蓋 static defaults、admin-maintained entries、provider discovery（可用時）與 Ollama local discovery。
* 系統不要求精確 model 名稱寫死於本 SRS——實際預設值與更新策略留待 SDS/CAS 定義。

---

## 4. 非功能需求

### 4.1 Performance

#### NFR-PERF-001

**標題**
可觀察的長時間操作

**描述**
系統應針對可能需要可感知時間的 operations 提供 visible progress 或 state feedback，包括 upload、parsing、indexing、retrieval、answer generation、feedback submission 與 AI self-evaluation。

**驗收條件**
* Long-running operations 顯示 progress、loading 或 state labels。
* Upload pipeline progress 區分 Upload、Parsing、Indexing、Ready。
* Answer generation 顯示 `answering` state。

---

### 4.2 安全性

#### NFR-SEC-001

**標題**
Backend-enforced authorization

**描述**
Backend 應對所有 protected APIs 強制執行 authorization，不得依賴 frontend-only visibility controls 進行 access control。

**驗收條件**
* Protected backend operations 拒絕 unauthorized requests。
* Admin-only operations 會拒絕 non-admin users。
* Personal settings operations 強制 current-user ownership。

---

#### NFR-SEC-002

**標題**
Sensitive data protection

**描述**
系統應保護 sensitive authentication 與 SMTP data。Passwords 不得以 plaintext 儲存或回傳。SMTP credentials 不得透過一般 read operations 暴露。

**驗收條件**
* User passwords 必須 hashed。
* Password responses 不得包含 plaintext passwords。
* SMTP credential retrieval 會 mask 或 omit secret values。

---

#### NFR-LLM-001

**標題**
LLM provider secret 保護

**描述**
系統應保護 LLM provider secret configuration（例如 API key）。任何讀取路徑（admin UI、API response、log）都不得回傳或記錄 secret 明文。

**驗收條件**
* Admin UI 與 API 回應都不包含 provider secret 明文。
* 系統 log 不記錄 provider secret 明文。
* Secret 狀態只以遮蔽或「已設定/未設定」方式呈現。

---

### 4.3 可靠性

#### NFR-REL-001

**標題**
Honest gap handling

**描述**
系統應明確呈現 missing information、unsupported document content、low confidence、mail failure、no retrieval results，以及 failed upload 或 parsing states，而不是靜默呈現 unsupported conclusions。

**驗收條件**
* Problem Trace answers 標示 unsupported 或 missing fields。
* Low-confidence 與 no-results states 可見。
* Unsupported files 與 processing failures 顯示清楚訊息。
* Mail failures 會被記錄，且不阻斷 unrelated operations。

---

### 4.4 易用性

#### NFR-USE-001

**標題**
一致的 Problem Trace field presentation

**描述**
系統應在 Upload Ready、File Detail、Search Answer、New Issue 與 Feedback History 中，以相同 category order 與相同 covered/missing semantics 呈現 15 個 Problem Trace fields。

**驗收條件**
* 三個分類固定為 `Problem Profile`、`Cause & Scope`、`Resolution`。
* Covered fields 與 missing fields 在視覺與文字上都可區分。
* Field status 不得只以顏色傳達。

---

#### NFR-USE-002

**標題**
Accessible and responsive UI

**描述**
UI 應遵循 shared design contract，滿足 WCAG 2.1 AA accessibility、keyboard access、focus states、responsive layouts、readable text 與 non-overlapping controls。

**驗收條件**
* Interactive controls 可用 keyboard 操作。
* 有意義的 icon-only controls 具備 accessible names。
* Status colors 搭配 text、icon、numeric 或 ARIA state。
* Desktop、tablet、mobile layouts 避免 text 與 control overlap。

---

### 4.5 可維護性

#### NFR-MAINT-001

**標題**
Traceable requirement baseline

**描述**
SRS 應持續可追溯到其 objective、boundary、intent、interviews、goal 與適用 design references。Downstream artifacts 應保留所選 `srs` requirements baseline，除非執行明確 baseline transformation。

**驗收條件**
* SRS front matter 包含 objective 與 boundary refs。
* Requirements 使用 stable trace IDs。
* Downstream work 可引用 SRS trace IDs。

---

### 4.6 可移植性

#### NFR-PORT-001

**標題**
Self-hosted local-first operation

**描述**
產品應保留 OSS self-hosted、local-first operating model，並避免要求 configured AI 與 SMTP services 以外的 nonessential external infrastructure。

**驗收條件**
* Core structured storage 使用 SQLite。
* Vector retrieval 使用 local ChromaDB。
* Session management 不需要 Redis。
* Mail delivery 使用 configurable SMTP，而不是 mandatory mail SaaS。

---

## 5. 商業分析 / 規則

#### BA-SCOPE-001: Complete Product Baseline

**Trace ID**
`BA-SCOPE-001`

**描述**
SRS 應涵蓋 Auth、Settings、Files、Search、Feedback 的完整產品版本。Phased delivery 與 implementation sequencing 應於後續 task decomposition 處理。

**驗收條件**
* SRS 不縮減為較小 MVP。
* 本 SRS 不定義 implementation phase splitting。

---

#### BA-TRACE-001: Evidence-Backed Answers

**Trace ID**
`BA-TRACE-001`

**描述**
Problem Trace answers 應把 evidence 與 traceability 視為必要 product behavior。Populated answer fields 中的 claims 應連結到 retrieved source evidence，missing information 應明確標示。

**驗收條件**
* Populated answer fields 包含 source references。
* Missing fields 不以 unsupported content 填補。
* Inline trace details 可從 consultation view 查看。

---

#### BA-FEEDBACK-001: Knowledge Enrichment Loop

**Trace ID**
`BA-FEEDBACK-001`

**描述**
Feedback 與 New Issue creation 應支援 knowledge improvement loop，讓 missing 或 clarified Problem Trace field data 可成為 validated Issue evidence，供未來 retrieval 使用。

**驗收條件**
* New Issue records 捕捉 15 個 Problem Trace fields。
* Created Issue records 可被 review，並於後續作為 retrievable evidence。
* Feedback History 暴露 New Issue 與 field coverage status。

---

#### BA-LLM-001: Blocked/Unblocked Determination Basis

**Trace ID**
`BA-LLM-001`

**描述**
LLM-dependent workflows 的 blocked/unblocked 判定，應以 active provider/model 是否已設定、`.env` provider secret 是否可讀取，以及最近一次 runtime connection state 是否成功，作為主要判定基礎。系統不得以「曾經 test connection 成功」單獨作為判定依據。

**驗收條件**
* Blocked/unblocked 判定同時考量 active provider/model 設定、secret 可讀性與 runtime connection state。
* 判定邏輯不得只依賴 test connection 的歷史結果。
* 判定結果與其依據可被追溯（例如透過 runtime connection state log）。

---

#### CON-STACK-001: Confirmed Technology Stack

**Trace ID**
`CON-STACK-001`

**描述**
Product baseline 將 frontend 約束為 React + TypeScript SPA，backend 約束為 Python 3.12 + FastAPI REST API，vector retrieval 約束為 ChromaDB，structured storage 約束為 SQLite，sessions 約束為 JWT，mail delivery 約束為 user-configured SMTP。LLM and embedding provider 約束見 `CON-LLM-001`。

**驗收條件**
* Downstream design 保留 confirmed stack，除非變更被明確核准。
* SRS 不導入 Redis、SSR、mandatory third-party mail SaaS 或其他未核准 infrastructure。

---

#### CON-LLM-001: Multi-Provider LLM Constraint

**Trace ID**
`CON-LLM-001`

**描述**
延伸並取代 `CON-STACK-001` 原先僅列 OpenAI API 的 LLM/embedding provider 範圍：LLM and embedding provider 約束為 admin 可設定的 OpenAI、Claude、Ollama 三個初始 provider families，secret configuration 保存於 `.env`。此擴充的核准來源為 `docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md` Q1。

**驗收條件**
* Downstream design 保留 OpenAI、Claude、Ollama 三個 provider families 作為初始基線。
* 新增 provider family 之外的其他 provider 需要明確核准，比照本約束的擴充方式處理。
* 變更本約束時必須同步檢視 `CON-STACK-001` 與相依的 SDS/CAS 內容。

---

#### CON-DATA-001: Retention And Conversation Storage

**Trace ID**
`CON-DATA-001`

**描述**
Audit logs 應保留 90 天。Deleted files 應有 30 天 recovery window，且 deleted file content 與 indexed content 應於 90 天後 purge。Backend services 不得持久化 user conversation history；透過 feedback 或 New Issue records 捕捉者除外。

**驗收條件**
* Retention behavior 會在 downstream data design 中保留。
* Conversation history 由 frontend 維護並提供給 search requests。
* Feedback 與 New Issue persistence 作為明確例外保留。

---

#### CON-UI-001: Design Contract

**Trace ID**
`CON-UI-001`

**描述**
User-facing UI requirements 應保留 `docs/design/` 與 `docs/design/ui-components.md` 中的 design contract，包含 shared tokens、component states、accessibility behavior、responsive rules 與 screen-specific interactions。

**驗收條件**
* UI implementation work 引用適用 design files。
* SRS 中的 UI states 與 interactions 對應到 documented design references。
* WCAG 2.1 AA、keyboard access、focus、responsive 與 non-overlap requirements 被保留。

---

## 6. 介面需求

### 6.1 User Interface

#### FR-UI-001

**描述**
User interface 應提供 authenticated navigation 與 screen flows，涵蓋 login、logout confirmation、account locked、forbidden、user management、audit log、SMTP settings、LLM settings、personal settings、file upload、file list、issue trace chat、chat history、feedback history 與 shared components。

**驗收條件**
* 每個 referenced screen 遵循對應的 `docs/design/` file。
* Shared controls 遵循 `docs/design/ui-components.md`。
* UI states 在適用時包含 loading、success、failure、warning、disabled、focus、confirmation 與 dirty-form behavior。

---

### 6.2 API Interfaces

#### FR-API-001

**描述**
系統應提供足以支援 authentication、account management、settings、SMTP configuration、LLM provider/model configuration、file upload and processing、retrieval、answer generation、feedback、AI self-evaluation 與 New Issue records 的 backend API capabilities。

**Endpoints**
具體 endpoint paths 不屬於本 SRS 範圍，應由 downstream system design 定義。

**資料格式**
Requests 與 responses 應保留足以支援 SRS requirements 的 structured data，包含 user identity、role、session state、file metadata、Problem Trace fields、evidence references、confidence scores、feedback records、New Issue records，以及 LLM provider/model configuration、model list entries 與 runtime connection state（皆不包含 secret 明文）。

**錯誤處理**
APIs 應暴露 authentication failure、authorization failure、validation failure、unsupported files、processing failure、no retrieval results、適用時的 low confidence、mail failure、LLM configuration invalid/blocked 與 unavailable AI operations 等清楚 error states。

---

### 6.3 Data Interfaces

#### FR-DATA-001

**描述**
系統應管理 structured product data、stored files、extracted Problem Trace fragments、vector retrieval data、audit records、feedback records、New Issue records，以及 LLM provider/model configuration 與 model list entries，並保留 source evidence 與 derived outputs 之間的 stable references。

**資料綱要**
Concrete schemas 不屬於本 SRS 範圍，應由 downstream system design 定義。Data model 至少應保留 users、roles、account state、SMTP settings、file metadata、file lifecycle state、Problem Trace fragment references、RAG field coverage、answer evidence references、feedback ratings、AI self-evaluation dimensions、New Issue field values，以及 active LLM provider/model selection、per-provider model list entries 與 runtime connection state log（不含 secret 明文；secret 保存於 `.env`）。

**方向**
Uploaded documents 流向 stored file content、structured metadata、extracted evidence chunks 與 vector retrieval data。Search requests 從 frontend-maintained context 流向 retrieval 與 answer generation。Feedback 與 New Issue records 從 answers 與 user input 流向 persistent structured records，並在 validation 後成為 retrievable Issue evidence。Admin 設定的 LLM provider/model configuration 流向 runtime LLM 呼叫（extraction、clarification、answer generation、embedding、self-evaluation），並產生 runtime connection state log。
