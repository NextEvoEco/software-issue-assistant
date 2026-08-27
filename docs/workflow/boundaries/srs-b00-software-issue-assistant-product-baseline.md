---
meta:
  type: boundary
  id: "srs-b00-software-issue-assistant-product-baseline"
  target: "srs"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "srs"
  phase: "specification"
  status: "draft"
  creation_method: "generate"
  author: human user
  generate: AI Model
  owner_role: "system-analyst"
  created: "2026-08-27"
  updated: "2026-08-27"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/specs/srs.md"
  interview: "docs/workflow/interviews/i01-i00-software-issue-assistant-product-baseline.md"
  impact_report: null
  upstream:
    - "docs/formulation/goals/g00-product-goals-roadmap.md"
    - "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/i00-g00-product-goals-roadmap.md"
    - "docs/workflow/interviews/i01-i00-software-issue-assistant-product-baseline.md"
  source_artifacts: []
  primary: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  related:
    - "docs/design/login.html"
    - "docs/design/logout_confirmation.html"
    - "docs/design/account_locked.html"
    - "docs/design/forbidden.html"
    - "docs/design/user_management.html"
    - "docs/design/audit_log.html"
    - "docs/design/smtp_settings.html"
    - "docs/design/personal_settings.html"
    - "docs/design/file_upload.html"
    - "docs/design/file_list.html"
    - "docs/design/issue_trace_chat.html"
    - "docs/design/chat_history.html"
    - "docs/design/feedback_history.html"
    - "docs/design/components.html"
    - "docs/design/ui-components.md"
relations:
  depends_on:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "FR-AUTH-001"
    - "FR-AUTH-002"
    - "FR-AUTH-003"
    - "FR-AUTH-004"
    - "FR-AUTH-005"
    - "FR-AUTH-006"
    - "FR-AUTH-007"
    - "FR-AUTH-008"
    - "FR-AUTH-009"
    - "FR-AUTH-010"
    - "FR-AUTH-011"
    - "FR-SETTINGS-001"
    - "FR-SETTINGS-002"
    - "FR-SETTINGS-003"
    - "FR-SETTINGS-004"
    - "FR-SETTINGS-005"
    - "FR-SETTINGS-006"
    - "FR-SETTINGS-007"
    - "FR-FILES-001"
    - "FR-FILES-002"
    - "FR-FILES-003"
    - "FR-FILES-004"
    - "FR-FILES-005"
    - "FR-FILES-006"
    - "FR-FILES-007"
    - "FR-FILES-008"
    - "FR-SEARCH-001"
    - "FR-SEARCH-002"
    - "FR-SEARCH-003"
    - "FR-SEARCH-004"
    - "FR-SEARCH-005"
    - "FR-SEARCH-006"
    - "FR-SEARCH-007"
    - "FR-SEARCH-008"
    - "FR-FEEDBACK-001"
    - "FR-FEEDBACK-002"
    - "FR-FEEDBACK-003"
    - "FR-FEEDBACK-004"
    - "FR-FEEDBACK-005"
    - "FR-FEEDBACK-006"
    - "FR-FEEDBACK-007"
    - "FR-FEEDBACK-008"
    - "FR-UI-001"
    - "FR-API-001"
    - "FR-DATA-001"
    - "NFR-PERF-001"
    - "NFR-SEC-001"
    - "NFR-SEC-002"
    - "NFR-REL-001"
    - "NFR-USE-001"
    - "NFR-USE-002"
    - "NFR-MAINT-001"
    - "NFR-PORT-001"
    - "BA-SCOPE-001"
    - "BA-TRACE-001"
    - "BA-FEEDBACK-001"
    - "CON-STACK-001"
    - "CON-DATA-001"
    - "CON-UI-001"
---

# 邊界：SRS

> 檔案名稱：`docs/workflow/boundaries/srs-b00-software-issue-assistant-product-baseline.md`

## 1. 目的

本邊界控制 `docs/specs/srs.md` 的 consolidated 軟體需求規格書產生作業，範圍是 Software Issue Assistant 的完整產品基線。

SRS 必須把已核准的產品基線整理成可追溯、solution-neutral 的需求，不得建立下游設計、架構、實作、任務、source code、test code 或 evidence artifact。

## 2. 範圍

### 範圍內

* 產生涵蓋 Auth、Settings、Files、Search、Feedback 的 consolidated SRS。
* 保留 RAG 15 欄位模型，以及 `Problem Profile`、`Cause & Scope`、`Resolution` 三個分類。
* 保留登入、登出確認、帳號鎖定、禁止存取、使用者管理、稽核日誌、SMTP 設定、個人設定、檔案上傳、檔案列表、Issue Trace Chat、Chat History、Feedback History、共享元件與 UI token 的設計契約引用。
* 保留已確認的產品約束：OSS 自主託管、本地優先、React + TypeScript SPA、FastAPI REST API、SQLite、ChromaDB、OpenAI API、JWT session、使用者自配 SMTP。
* 定義由 Objective 與上游 artifact 直接支持的功能需求、非功能需求、business rule、interface requirement、assumption、constraint 與 open question。

### 範圍外

* 不產生 SDS、CAS、CIS、CSS、STS、source code、test code、task decomposition 或 evidence。
* 不定義具體 API endpoint path、database table schema、vector collection schema、dependency version、CI/CD、部署腳本或 component implementation internals。
* 不導入 Auth、Settings、Files、Search、Feedback 以外的新模組。
* 不取代或重寫 `docs/design/` 或 `docs/engineering/` artifact。
* 不把 role-split specification artifact 當成隱含上游輸入。

## 3. 約束

| 類型         | 約束                                                                                                     |
| ------------ | -------------------------------------------------------------------------------------------------------- |
| Baseline     | 產生的 requirements baseline 必須是 `srs`。                                                              |
| 範圍         | SRS 必須涵蓋完整產品版本；phase splitting 延後到 task decomposition。                                    |
| Product      | 產品必須服務 FAE、CTS 與 technical support engineer 的支援診斷與 evidence-backed issue resolution 工作。 |
| Deployment   | 系統是 OSS self-hosted 且 local-first。                                                                  |
| Frontend     | 產品需求可將 React + TypeScript SPA 作為約束，但不得規定 component implementation internals。            |
| Backend      | 產品需求可將 Python 3.12 + FastAPI REST API 作為約束，但不得規定 endpoint implementation details。       |
| Storage      | SQLite 用於 structured application data；ChromaDB 用於 vector retrieval data。                           |
| Auth         | Session 使用 JWT；使用者只能持有 `admin` 或 `user` 其中一個角色。                                        |
| Email        | Mail delivery 依賴 administrator-configured SMTP settings。                                              |
| Retention    | Audit log 保留 90 天；已刪除檔案有 30 天恢復窗口；已刪除檔案內容與 index content 於 90 天後清除。        |
| UI           | UI 行為與 acceptance criteria 必須在適用處引用 `docs/design/` 與 `docs/design/ui-components.md`。        |
| Conversation | Backend service 不得持久化使用者 conversation history；frontend request 必須提供必要 context。           |

## 4. 輸入

| Artifact         | 必要用途                                                                                                           |
| ---------------- | ------------------------------------------------------------------------------------------------------------------ |
| Objective        | 定義 outcome、in-scope modules、out-of-scope limits、constraints 與 success criteria。                             |
| Goal             | 提供完整產品 roadmap、feature list、RAG model 與 design-aligned requirement source。                               |
| Intent           | 提供已澄清的 product baseline intent 與 known constraints。                                                        |
| Interview record | 提供 file deletion policy、rating conversion、AI self-review scale 與 complete objective scope 的已解決 unknowns。 |
| Impact report    | 不適用；目前沒有 impact report。                                                                                   |

## 5. 預期輸出

| 輸出                  | 路徑                | Trace IDs                                           | 驗收條件                                                                                             |
| --------------------- | ------------------- | --------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| 軟體需求規格書（SRS） | `docs/specs/srs.md` | 本 Boundary 列出的 `FR-*`、`NFR-*`、`BA-*`、`CON-*` | SRS 遵循 template structure、保留 refs、維持在 scope 內，並在 artifact 內嵌所有 expected trace IDs。 |

## 6. 追溯規則

* 保留 `refs.objective`。
* 保留 target artifact reference 於 `refs.artifact`。
* 有 `refs.interview` 時必須保留。
* 所有 upstream dependency 必須記錄於 `refs.upstream` 與 `relations.depends_on`。
* 每個 expected output item 必須在 target artifact 中嵌入穩定 Trace ID。
* Trace ID 必須維持在本 Boundary 宣告的 target prefix 與 Expected Output 內。
* 不得導入輸入 artifact 未支持的 requirement、decision 或 scope。
* 每個 requirement 必須保持 solution-neutral。

### 6.1 預期 Trace IDs

* `FR-AUTH-001` 到 `FR-AUTH-011`
* `FR-SETTINGS-001` 到 `FR-SETTINGS-007`
* `FR-FILES-001` 到 `FR-FILES-008`
* `FR-SEARCH-001` 到 `FR-SEARCH-008`
* `FR-FEEDBACK-001` 到 `FR-FEEDBACK-008`
* `FR-UI-001`
* `FR-API-001`
* `FR-DATA-001`
* `NFR-PERF-001`
* `NFR-SEC-001` 到 `NFR-SEC-002`
* `NFR-REL-001`
* `NFR-USE-001` 到 `NFR-USE-002`
* `NFR-MAINT-001`
* `NFR-PORT-001`
* `BA-SCOPE-001`
* `BA-TRACE-001`
* `BA-FEEDBACK-001`
* `CON-STACK-001`
* `CON-DATA-001`
* `CON-UI-001`

## 7. 未決問題

| #   | 問題                                                                   | Owner      | 狀態     |
| --- | ---------------------------------------------------------------------- | ---------- | -------- |
| 1   | 無。Objective 與 intent interview 沒有阻塞 SRS generation 的 unknown。 | Human / AI | resolved |

## 8. 確認

**Confirmed by:** user command `/adc-generate srs`
**Confirmed at:** 2026-08-27 00:00

> Signature: draft boundary created by SRS generator from active objective and approved SRS route.

## 9. 變更控制

本 Boundary 由 SRS generator internal boundary resolver 建立。若 complete product scope、baseline route、UI contract、retention policy、scoring policy 或 technology constraints 變更，必須將本 Boundary 與 `docs/specs/srs.md` 標記為需要 review。
