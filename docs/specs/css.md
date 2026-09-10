---
id: css-software-issue-assistant-product-baseline
document: Coding Structure Specification
version: 0.3.0
status: confirmed
requirements_baseline: srs
author: human user
generate: AI Model
owner_role: structure-designer
refs:
  objective: docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
  boundary: docs/workflow/boundaries/css-b00-software-issue-assistant-product-baseline.md
  interview: docs/workflow/interviews/css-i00-software-issue-assistant-product-baseline.md
  impact_report: null
  upstream:
    - docs/specs/cas.md
    - docs/specs/cis.md
    - docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
    - docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md
    - docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md
    - docs/workflow/boundaries/css-b01-llm-connection-model-configuration.md
    - docs/formulation/objectives/o01-frontend-style-conformance.md
    - docs/workflow/boundaries/cas-b02-frontend-style-conformance.md
    - docs/workflow/boundaries/cis-b02-frontend-style-conformance.md
    - docs/workflow/boundaries/css-b02-frontend-style-conformance.md
  primary: docs/specs/cis.md
  related:
    - docs/specs/srs.md
    - docs/specs/sds.md
    - docs/workflow/interviews/cas-i00-software-issue-assistant-product-baseline.md
    - docs/workflow/interviews/cis-i00-software-issue-assistant-product-baseline.md
    - docs/workflow/interviews/cas-i01-llm-connection-model-configuration.md
    - docs/workflow/interviews/cis-i01-llm-connection-model-configuration.md
    - docs/workflow/interviews/css-i01-llm-connection-model-configuration.md
    - docs/workflow/interviews/i05-i01-frontend-style-conformance.md
    - docs/workflow/interviews/i06-o01-frontend-style-conformance.md
    - docs/design/dark/_dark.css
    - docs/design/components.html
trace_ids:
  - PK-FE-001
  - PK-FE-002
  - PK-BE-001
  - PK-BE-002
  - PK-BE-003
  - PK-BE-004
  - CL-AUTH-001
  - CL-FILES-001
  - CL-SEARCH-001
  - CL-FEEDBACK-001
  - CL-LLM-001
  - CL-LLM-002
  - FN-AUTH-001
  - FN-FILES-001
  - FN-SEARCH-001
  - FN-FEEDBACK-001
  - FN-LLM-001
  - FN-LLM-002
  - FL-FE-001
  - FL-FE-002
  - FL-BE-001
  - FL-BE-002
  - FL-BE-003
  - FL-BE-004
  - PK-FE-STYLE-001
  - CL-STYLE-001
  - CL-STYLE-002
  - CL-STYLE-003
  - FN-STYLE-001
  - FN-STYLE-002
  - FL-FE-STYLE-001
  - FL-FE-STYLE-002
  - FL-FE-STYLE-003
  - FL-FE-STYLE-004
created: 2026-08-27
updated: 2026-09-09
---

# Coding Structure Specification（CSS）

> 產生邊界：`docs/workflow/boundaries/css-b00-software-issue-assistant-product-baseline.md`
> 本文件必須維持在 target Boundary 內，並保留 Objective、CAS 與 CIS upstream refs。

> 本文件定義 code structure blueprint。它說明 planned packages、modules、classes、functions 與 files 的 structural responsibilities，但不定義 behavior、algorithm、function body、source code 或 test code。

---

## 變更紀錄

| 版本  | 日期       | 作者     | 說明                                                                                                                                                                                                                                                                             |
| ----- | ---------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0.1.0 | 2026-08-27 | AI Model | 依據 `docs/specs/cas.md` 與 `docs/specs/cis.md` 產生初版 CSS。                                                                                                                                                                                                                   |
| 0.1.1 | 2026-08-27 | AI Model | 依據 `css-i00-software-issue-assistant-product-baseline` interview 的確認結果，將 `CAS-ARCH-001`、`CAS-ARCH-003`、`CAS-CON-001`、`CAS-ASSURE-001` 這 4 個先前未被引用的全域 CAS 約束，補上 trace 到既有 `PK-FE-001`、`PK-BE-001`、`FL-BE-002` 項目，避免上游變更時遺漏下游影響。 |
| 0.2.0 | 2026-08-31 | AI Model | 依據 `docs/workflow/boundaries/css-b01-llm-connection-model-configuration.md` 與已 confirmed 的 `cas-b01`/`cis-b01`，新增 LLM Provider and Model Configuration 結構藍圖：`CL-LLM-001`（LLMConfigurationService）、`CL-LLM-002`（LLMConnectionMonitor）、`FN-LLM-001`（`save_llm_configuration`）、`FN-LLM-002`（`test_llm_connection`）；並延伸既有 `PK-BE-003`、`PK-BE-004`、`PK-FE-002`、`FL-BE-002`、`FL-BE-003`、`FL-BE-004`、`FL-FE-002` 涵蓋 LLM 設定情境。既有 `css-b00` 範圍內容與 Trace ID 保持不變。 |
| 0.3.0 | 2026-09-09 | AI Model | 依據 `docs/workflow/boundaries/css-b02-frontend-style-conformance.md` 與已 confirmed 的 `cas-b02`（§7）/`cis-b02`（§4），新增 Frontend Style Conformance 結構藍圖：`PK-FE-STYLE-001`（shared/ 共用模組套件）、`CL-STYLE-001`（useTheme）、`CL-STYLE-002`（LocaleManager）、`CL-STYLE-003`（FontLoader）、`FN-STYLE-001`（initTheme）、`FN-STYLE-002`（loadCJKFont）、`FL-FE-STYLE-001～004`（styles/theme/locale/fonts/ 計劃路徑）。既有 `css-b00`/`css-b01` 範圍內容與 Trace ID 保持不變。 |

---

## 1. 簡介

### 1.1 目的

本 CSS 將 CAS architecture guardrails 與 CIS conceptual implementation decisions 轉換成 planned code structure。它讓後續 source generation 或 implementation task 能知道應建立哪些 packages、modules、classes、functions 與 files，以及每個 structural element 的責任邊界。

### 1.2 範圍

本 CSS 涵蓋 frontend React SPA structure（含 o01 前端樣式系統 shared module structure）與 backend FastAPI/service structure 的 planned blueprint。它包含 logical package boundaries、核心 class/function responsibilities 與 planned file paths。它不建立實際 source files，不指定 function body，不定義 algorithms，不定義 database schema details，也不產生 tests。CSS 模組架構策略（CSS Modules / global CSS / 混用）是 open question，待 gap analysis task 確認後於實作階段決定。

### 1.3 定義

| 術語     | 說明                                                                                            |
| -------- | ----------------------------------------------------------------------------------------------- |
| CSS      | Coding Structure Specification。                                                                |
| Package  | planned source tree 中的 top-level 或 feature-level structural grouping。                       |
| Class    | 表示一組 structural responsibility 的命名型別；實際語言型別可在 source 階段調整，但責任需保留。 |
| Function | 表示 public operation shape 或 entry point responsibility；不包含 function body。               |
| File     | planned path；目前 repository 尚未實作 source layout。                                          |

### 1.4 參考

* `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
* `docs/workflow/boundaries/css-b00-software-issue-assistant-product-baseline.md`
* `docs/specs/cas.md`
* `docs/specs/cis.md`
* `docs/specs/sds.md`
* `docs/specs/srs.md`
* `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
* `docs/workflow/boundaries/css-b01-llm-connection-model-configuration.md`
* `docs/formulation/objectives/o01-frontend-style-conformance.md`
* `docs/workflow/boundaries/css-b02-frontend-style-conformance.md`
* `docs/workflow/boundaries/cas-b02-frontend-style-conformance.md`
* `docs/workflow/boundaries/cis-b02-frontend-style-conformance.md`
* `docs/workflow/interviews/i05-i01-frontend-style-conformance.md`
* `docs/workflow/interviews/i06-o01-frontend-style-conformance.md`
* `docs/design/dark/_dark.css`
* `docs/design/components.html`

### 1.5 文件概覽

第 2 節描述 structural context、responsibilities 與 hierarchy。第 3 節定義 product baseline 與 LLM amendment（b00/b01）的 packages、classes、functions 與 files。第 4 節定義 Frontend Style Conformance amendment（o01，b02）的 *-STYLE-* structural elements（PK-FE-STYLE-001，CL-STYLE-001～003，FN-STYLE-001～002，FL-FE-STYLE-001～004）。每個 structural item 都保留 CAS-FE-* 或 DC-STYLE-* trace。

---

## 2. Structure Overview

> 本節只描述 structural context 與 hierarchy，不描述 behavior specification 或 implementation details。

### 2.1 Structural Context

Software Issue Assistant 的 planned structure 分為 frontend 與 backend 兩個 source roots。Frontend root 承擔 React SPA、screen composition、feature UI、API client contract 與 design-system alignment。Backend root 承擔 FastAPI entry boundary、application services、domain workflows、persistence/retrieval adapters、AI/SMTP adapters 與 operational lifecycle structures。

### 2.2 Structural Responsibilities

* Frontend structures own route/screen composition、UI state、conversation context、design tokens 與 API client boundary。
* Backend API structures own request/response contract、identity binding、authorization gate 與 error response shape。
* Backend service/domain structures own Auth、Settings、Files、Search、Feedback workflows 的 structural responsibility。
* Adapter structures own SQLite、file storage、ChromaDB、OpenAI API 與 SMTP interaction boundaries。
* Shared structures own common domain IDs、trace references、lifecycle state names 與 error/result envelopes。

### 2.3 Structural Hierarchy

```text
src/frontend/
  src/
    app/
    features/
    shared/
      styles/        # Token Repository CSS（FL-FE-STYLE-001）
      theme/         # ThemeManager hook + pre-React init（FL-FE-STYLE-002）
      locale/        # LocaleManager module（FL-FE-STYLE-003）
      fonts/         # FontLoader module（FL-FE-STYLE-004）
src/backend/
  app/
    api/
    core/
    domain/
    services/
    adapters/
    persistence/
```

以上 path 是 planned structure，不代表目前檔案已存在。`shared/` 子目錄（styles/、theme/、locale/、fonts/）屬 o01 amendment；具體 CSS 模組組織策略（CSS Modules / global CSS / 混用）待 gap analysis 後於實作階段確定。

---

## 3. Structural Elements

> 每個 structural element 只定義一個主要責任。

### 3.1 Packages

#### PK-FE-001

**標題**
Frontend application shell package

**描述**
`src/frontend/src/app/` owns SPA-level composition：routing、authenticated layout、navigation rail、theme/language application、global providers 與 screen mounting boundaries。

**TRACE**
- CAS: `CAS-ARCH-001`, `CAS-CON-001`, `CAS-MOD-001`, `CAS-MOD-002`, `CAS-INT-001`
- CIS: `DC-FOUND-001`, `DC-UI-001`, `DC-SETTINGS-001`

---

#### PK-FE-002

**標題**
Frontend feature packages

**描述**
`src/frontend/src/features/` owns feature-level UI structures for auth、settings、files、search、feedback、admin。每個 feature package owns screen-specific state、forms、view models 與 API client usage，但不得直接 access storage、SMTP、AI provider 或 vector index。既有 `admin/` substructure 涵蓋 LLM provider/model 設定畫面（LLM settings），不需另立 feature substructure。

**TRACE**
- CAS: `CAS-MOD-001`, `CAS-MOD-002`
- CIS: `DC-AUTH-001`, `DC-SETTINGS-001`, `DC-FILE-001`, `DC-SEARCH-001`, `DC-FEEDBACK-001`, `DC-UI-001`, `DC-LLM-001`

---

#### PK-BE-001

**標題**
Backend API package

**描述**
`src/backend/app/api/` owns FastAPI route grouping、request/response model binding、authentication dependency binding、authorization dispatch 與 error envelope structure。它不得包含 domain workflow internals。

**TRACE**
- CAS: `CAS-ARCH-001`, `CAS-ARCH-003`, `CAS-CON-001`, `CAS-MOD-003`, `CAS-CON-003`, `CAS-INT-001`
- CIS: `DC-FOUND-001`, `DC-AUTH-001`, `DC-UI-001`

---

#### PK-BE-002

**標題**
Backend domain package

**描述**
`src/backend/app/domain/` owns domain records and state names for identity、account、file lifecycle、Problem Trace fragments、consultation outcomes、feedback records、New Issue records、audit events 與 retention markers。

**TRACE**
- CAS: `CAS-ARCH-002`, `CAS-MOD-004`, `CAS-MOD-005`, `CAS-MOD-006`, `CAS-MOD-007`
- CIS: `DC-AUTH-002`, `DC-FILE-001`, `DC-SEARCH-002`, `DC-FEEDBACK-002`, `DC-OPS-001`

---

#### PK-BE-003

**標題**
Backend service package

**描述**
`src/backend/app/services/` owns application service boundaries for auth/account、settings、file ingestion、search consultation、answer assembly、feedback/enrichment、audit、retention orchestration，以及 admin-only LLM provider/model configuration（`CL-LLM-001`）與 runtime connection observability（`CL-LLM-002`）。Services depend on domain records and adapters, not on UI implementation.

**TRACE**
- CAS: `CAS-MOD-004`, `CAS-MOD-005`, `CAS-MOD-006`, `CAS-MOD-007`, `CAS-CON-004`, `CAS-MOD-008`
- CIS: `DC-AUTH-001`, `DC-SETTINGS-001`, `DC-FILE-002`, `DC-SEARCH-001`, `DC-FEEDBACK-001`, `DC-OPS-001`, `DC-LLM-001`, `DC-LLM-002`

---

#### PK-BE-004

**標題**
Backend adapter and persistence package

**描述**
`src/backend/app/adapters/` 與 `src/backend/app/persistence/` own infrastructure boundaries for SQLite、file storage、ChromaDB、可設定的 AI provider adapter（OpenAI、Claude、Ollama）、SMTP 與 secret-aware configuration access。此外，本 package 也 own LLM admin configuration adapter（`CAS-INT-005`）——與既有 runtime AI provider adapter 分開的獨立 adapter boundary，負責 `.env` secret 讀取（不回傳明文）與 save/test-connection 分離操作。Feature services interact through interfaces rather than provider-specific details。

**TRACE**
- CAS: `CAS-CON-002`, `CAS-INT-002`, `CAS-INT-003`, `CAS-INT-004`, `CAS-INT-005`, `CAS-CON-006`
- CIS: `DC-FOUND-002`, `DC-FILE-001`, `DC-SEARCH-002`, `DC-AUTH-002`, `DC-LLM-001`

---

### 3.2 Classes

#### CL-AUTH-001

**標題**
AuthSessionService

**描述**
`AuthSessionService` represents the structural boundary for credential verification coordination、JWT session issuing/validation、account status gate 與 protected identity context creation。

**責任**
* Own session-related structural operations.
* Coordinate password verification through secret-safe boundary.
* Provide identity context for authorization checks.
* Expose account locked/expired session structural outcomes.

**TRACE**
- CAS: `CAS-MOD-004`, `CAS-CON-003`
- CIS: `DC-AUTH-001`

---

#### CL-FILES-001

**標題**
FileLifecycleService

**描述**
`FileLifecycleService` represents upload lifecycle、document type validation boundary、file metadata state、soft delete/recovery/purge markers 與 Problem Trace extraction handoff。

**責任**
* Own file lifecycle structural states.
* Coordinate extraction/indexing boundaries.
* Preserve field coverage and source references.
* Represent retention and purge eligibility markers.

**TRACE**
- CAS: `CAS-MOD-005`, `CAS-CON-005`, `CAS-INT-004`
- CIS: `DC-FILE-001`, `DC-FILE-002`

---

#### CL-SEARCH-001

**標題**
ConsultationService

**描述**
`ConsultationService` represents the structural boundary for stateless consultation requests、clarification decision outcome、retrieval orchestration、answer assembly handoff 與 trace data shaping。

**責任**
* Accept frontend-provided conversation context.
* Return clarification/retrieval/answer structural outcomes.
* Coordinate retrieval and AI adapters.
* Preserve missing-information and source-reference structures.

**TRACE**
- CAS: `CAS-MOD-006`, `CAS-CON-004`, `CAS-INT-002`, `CAS-INT-004`
- CIS: `DC-SEARCH-001`, `DC-SEARCH-002`

---

#### CL-FEEDBACK-001

**標題**
FeedbackEnrichmentService

**描述**
`FeedbackEnrichmentService` represents feedback record lifecycle、rating conversion boundary、AI self-evaluation handoff、Chat History summary structure、New Issue capture 與 validated Issue evidence handoff。

**責任**
* Own feedback and New Issue structural records.
* Coordinate AI self-evaluation adapter.
* Preserve related answer/query/evidence references.
* Handoff validated Issue records to evidence lifecycle structures.

**TRACE**
- CAS: `CAS-MOD-007`, `CAS-INT-002`, `CAS-INT-004`
- CIS: `DC-FEEDBACK-001`, `DC-FEEDBACK-002`

---

#### CL-LLM-001

**標題**
LLMConfigurationService

**描述**
`LLMConfigurationService` represents the structural boundary for admin-only LLM provider/
model configuration：provider family 選擇（OpenAI、Claude、Ollama）、generation/embedding
model 分離設定、per-provider model list / allowlist 管理、`.env` secret 讀取，以及 save
configuration 與 test connection 的分離操作。與 `CL-LLM-002`（唯讀觀察）責任分開（訪談
`css-i01` 確認）。

**責任**
* Own LLM provider/model configuration structural state（不含 secret 明文）。
* Coordinate save configuration 與 test connection 兩個分離操作。
* Manage per-provider model list 的四種來源（static defaults、admin-maintained、provider
  discovery、Ollama local discovery）。
* Enforce admin-only access through the authorization boundary（`CL-AUTH-001`）。

**TRACE**
- CAS: `CAS-MOD-008`, `CAS-INT-005`, `CAS-CON-006`, `CAS-CON-007`
- CIS: `DC-LLM-001`, `DC-LLM-002`

---

#### CL-LLM-002

**標題**
LLMConnectionMonitor

**描述**
`LLMConnectionMonitor` represents the structural boundary for runtime LLM connection state
觀察：記錄實際 runtime 呼叫 active LLM provider（upload extraction、search answer
generation、embedding、AI self-evaluation）時的連線結果，與 test connection 的診斷結果分開。
此 monitor 是唯讀觀察角色，不修改 `CL-LLM-001` 擁有的 configuration state。

**責任**
* Own runtime connection state 的結構化記錄（不含 secret 明文）。
* Provide connection state 給 blocked/unblocked 判定邏輯與未來 operational 監控介面使用。
* Remain read-only with respect to LLM configuration state.

**TRACE**
- CAS: `CAS-ASSURE-001`
- CIS: `DC-LLM-003`

---

### 3.3 Functions

#### FN-AUTH-001

**標題**
authenticate_user

**描述**
Public service operation shape for login credential submission and session outcome creation.

**SIGNATURE**
`authenticate_user(credentials, request_context) -> AuthOutcome`

**TRACE**
- CAS: `CAS-MOD-003`, `CAS-MOD-004`, `CAS-CON-003`
- CIS: `DC-AUTH-001`

---

#### FN-FILES-001

**標題**
register_upload

**描述**
Public service operation shape for accepting upload metadata, document type and lifecycle initialization before extraction/indexing.

**SIGNATURE**
`register_upload(file_input, document_type, user_context) -> FileLifecycleOutcome`

**TRACE**
- CAS: `CAS-MOD-005`, `CAS-INT-004`
- CIS: `DC-FILE-001`

---

#### FN-SEARCH-001

**標題**
run_consultation

**描述**
Public service operation shape for processing a stateless consultation request with frontend-provided conversation context.

**SIGNATURE**
`run_consultation(question, conversation_context, user_context) -> ConsultationOutcome`

**TRACE**
- CAS: `CAS-MOD-006`, `CAS-CON-004`, `CAS-INT-001`
- CIS: `DC-SEARCH-001`, `DC-SEARCH-002`

---

#### FN-FEEDBACK-001

**標題**
submit_feedback

**描述**
Public service operation shape for creating feedback records, rating conversion and AI self-evaluation handoff.

**SIGNATURE**
`submit_feedback(feedback_input, answer_reference, user_context) -> FeedbackOutcome`

**TRACE**
- CAS: `CAS-MOD-007`, `CAS-INT-002`
- CIS: `DC-FEEDBACK-001`

---

#### FN-LLM-001

**標題**
save_llm_configuration

**描述**
Public service operation shape for persisting admin-submitted LLM provider/model
configuration, independent of test connection outcome.

**SIGNATURE**
`save_llm_configuration(configuration_input, admin_context) -> LLMConfigurationOutcome`

**TRACE**
- CAS: `CAS-MOD-008`, `CAS-INT-005`
- CIS: `DC-LLM-001`, `DC-LLM-002`

---

#### FN-LLM-002

**標題**
test_llm_connection

**描述**
Public service operation shape for running a diagnostic connection test against current
input or saved LLM provider configuration, without persisting a configure state.

**SIGNATURE**
`test_llm_connection(configuration_input_or_reference, admin_context) -> LLMConnectionTestOutcome`

**TRACE**
- CAS: `CAS-INT-005`, `CAS-CON-007`
- CIS: `DC-LLM-002`

---

### 3.4 Files

#### FL-FE-001

**PATH**
`src/frontend/src/app/`

**描述**
Planned frontend app root for SPA composition, providers, routing, authenticated layout, navigation, theme and language application. This path owns app-level structure, not feature business behavior.

**TRACE**
- CAS: `CAS-MOD-001`, `CAS-INT-001`
- CIS: `DC-FOUND-001`, `DC-UI-001`

---

#### FL-FE-002

**PATH**
`src/frontend/src/features/`

**描述**
Planned frontend feature root with substructures for `auth/`, `settings/`, `files/`, `search/`, `feedback/`, and `admin/`. Each feature owns screen state and API client usage for its product capability. The existing `admin/` substructure covers LLM provider/model configuration (LLM settings screen); no new substructure is introduced.

**TRACE**
- CAS: `CAS-MOD-002`
- CIS: `DC-AUTH-001`, `DC-SETTINGS-001`, `DC-FILE-001`, `DC-SEARCH-001`, `DC-FEEDBACK-001`, `DC-LLM-001`

---

#### FL-BE-001

**PATH**
`src/backend/app/api/`

**描述**
Planned backend API root for FastAPI route grouping, request/response binding, auth dependencies, authorization checks and error response envelope structure.

**TRACE**
- CAS: `CAS-MOD-003`, `CAS-INT-001`
- CIS: `DC-AUTH-001`, `DC-UI-001`

---

#### FL-BE-002

**PATH**
`src/backend/app/domain/`

**描述**
Planned backend domain root for domain records, trace references, lifecycle states, value objects and domain result envelopes. This root also owns LLM provider/model configuration domain records and runtime connection state records (read-only from `CL-LLM-002`'s perspective).

**TRACE**
- CAS: `CAS-ARCH-002`, `CAS-ASSURE-001`, `CAS-MOD-004`, `CAS-MOD-005`, `CAS-MOD-006`, `CAS-MOD-007`, `CAS-MOD-008`
- CIS: `DC-FOUND-001`, `DC-FILE-002`, `DC-OPS-001`, `DC-LLM-003`

---

#### FL-BE-003

**PATH**
`src/backend/app/services/`

**描述**
Planned backend service root for auth/account, settings, file lifecycle, consultation, answer assembly, feedback/enrichment, audit, retention, and LLM provider/model configuration (`CL-LLM-001`) and connection observability (`CL-LLM-002`) service boundaries.

**TRACE**
- CAS: `CAS-MOD-004`, `CAS-MOD-005`, `CAS-MOD-006`, `CAS-MOD-007`, `CAS-MOD-008`
- CIS: `DC-AUTH-002`, `DC-SETTINGS-001`, `DC-FILE-001`, `DC-SEARCH-002`, `DC-FEEDBACK-002`, `DC-LLM-001`, `DC-LLM-002`

---

#### FL-BE-004

**PATH**
`src/backend/app/adapters/` and `src/backend/app/persistence/`

**描述**
Planned backend infrastructure roots for SQLite persistence, local file storage, ChromaDB retrieval, a configurable AI provider adapter (OpenAI, Claude, Ollama), SMTP, and secret-aware configuration adapters — including the LLM admin configuration adapter (distinct from the runtime AI provider adapter) that backs `CL-LLM-001`.

**TRACE**
- CAS: `CAS-CON-002`, `CAS-INT-002`, `CAS-INT-003`, `CAS-INT-004`, `CAS-INT-005`, `CAS-CON-006`
- CIS: `DC-FOUND-002`, `DC-FILE-001`, `DC-SEARCH-002`, `DC-AUTH-002`, `DC-LLM-001`

---

## 4. Frontend Style Conformance Structural Elements（o01 Amendment）

> 產生邊界：`docs/workflow/boundaries/css-b02-frontend-style-conformance.md`
>
> 以下結構元素將 `CAS-FE-MOD-001～004`、`CAS-FE-CON-001～007`、`CAS-FE-INT-001～004` 護欄與
> `DC-STYLE-001～006` 概念指引，具體化為 `src/frontend/src/shared/` 的計劃程式碼結構。
> 既有 §3 PK-FE-*/PK-BE-*/CL-*/FN-*/FL-* 的結構元素與 Trace ID 保持不變。
>
> **Open Questions（待實作階段決定）：**
> - CSS 模組架構策略（CSS Modules / global CSS / 混用）影響 FL-FE-STYLE-001 的具體組織方式
> - FN-STYLE-001 的所屬位置（`index.html` inline script vs. Vite entry）影響 FL-FE-STYLE-002 的子目錄結構

---

### 4.1 Packages（o01）

#### PK-FE-STYLE-001

**標題**
Frontend shared style system package

**描述**
`src/frontend/src/shared/` owns cross-feature shared infrastructure：style system modules（Token Repository、ThemeManager、LocaleManager、FontLoader）、共用 utility hooks 與 shared type definitions。此 package 不得包含 feature-specific business UI；style system modules 在此 package 內各自擁有獨立子目錄（`styles/`、`theme/`、`locale/`、`fonts/`）。

**TRACE**
- CAS: `CAS-FE-MOD-001`, `CAS-FE-MOD-002`, `CAS-FE-MOD-003`, `CAS-FE-MOD-004`
- CIS: `DC-STYLE-001`, `DC-STYLE-002`, `DC-STYLE-003`, `DC-STYLE-004`, `DC-STYLE-005`

---

### 4.2 Classes（o01）

#### CL-STYLE-001

**標題**
useTheme

**描述**
`useTheme` represents the structural boundary of the ThemeManager React custom hook：localStorage `"theme"` key 的 sync-safe read/write（`"light"|"dark"|"system"` type）、`data-theme` attribute 的設定與清除、system mode 下 `window.matchMedia("(prefers-color-scheme: dark)")` listener 的訂閱與清除。此 hook 不管理 token 值本身（由 CSS 定義）；它只控制 `<html>` 的 `data-theme` attribute。

**責任**
* Own localStorage `"theme"` key read/write access with failure-safe boundary.
* Own `data-theme` attribute state on `document.documentElement`.
* Provide system color scheme change detection interface in system mode.
* Expose current theme state and theme update interface to UI controls.
* Own theme preference fallback boundary on storage failure.

**TRACE**
- CAS: `CAS-FE-MOD-002`, `CAS-FE-CON-003`, `CAS-FE-CON-004`, `CAS-FE-CON-006`, `CAS-FE-INT-002`
- CIS: `DC-STYLE-002`

---

#### CL-STYLE-002

**標題**
LocaleManager

**描述**
`LocaleManager` represents the structural boundary of the locale management module：持有 9 locale → `{ dir, needsCJK }` 的 TypeScript static map、設定 `document.documentElement.dir`（`"rtl"` for `ar`，`"ltr"` for others），以及通知 `FontLoader`（`CL-STYLE-003`）判斷是否需要 CJK CDN inject。此 module 不持有 i18n strings；它只負責 dir attribute 與 font 觸發。

**責任**
* Own the typed locale → dir / CJK font requirement static map.
* Own `dir` attribute control boundary for `document.documentElement`.
* Coordinate CJK font loading notification to FontLoader.
* Remain stateless with respect to i18n string content.

**TRACE**
- CAS: `CAS-FE-MOD-003`, `CAS-FE-CON-002`, `CAS-FE-INT-003`
- CIS: `DC-STYLE-003`

---

#### CL-STYLE-003

**標題**
FontLoader

**描述**
`FontLoader` represents the structural boundary of the font loading module：持有 Noto Sans CJK CDN `<link>` inject 的責任（runtime path），並宣告 DM Sans `@font-face` 的 same-origin build output URL（build-time path，由 CSS 定義而非 JS 管理）。Runtime path 僅在 `LocaleManager` 通知需要 CJK 字型時執行；對同一 locale 的重複通知具有冪等性（不重複注入）。

**責任**
* Accept CJK locale notification from LocaleManager.
* Dynamically inject a `<link rel="stylesheet">` pointing to the Google Fonts CDN endpoint for the specified CJK script.
* Guard against duplicate CDN link injection for the same locale.
* Not manage DM Sans — its `@font-face` is declared in the global CSS token file (build-time).

**TRACE**
- CAS: `CAS-FE-MOD-004`, `CAS-FE-CON-005`, `CAS-FE-INT-003`, `CAS-FE-INT-004`
- CIS: `DC-STYLE-004`

---

### 4.3 Functions（o01）

#### FN-STYLE-001

**標題**
initTheme

**描述**
Pre-React synchronous theme initialization function shape。負責在 React root mount 之前完成主題狀態同步：讀取已持久化的主題偏好並將結果反映至 document root。執行位置（`index.html` inline script 或 Vite entry top-level）為 Open Q，由 task 規格決定。

**SIGNATURE**
`initTheme(): void`

**TRACE**
- CAS: `CAS-FE-MOD-002`, `CAS-FE-CON-003`, `CAS-FE-CON-004`, `CAS-FE-INT-002`
- CIS: `DC-STYLE-002`, `DC-STYLE-005`

---

#### FN-STYLE-002

**標題**
loadCJKFont

**描述**
Runtime Noto Sans CJK CDN link injection function。接受 CJK locale 參數（`"zh-TW"|"zh-CN"|"ja"|"ko"`），若對應的 CDN `<link>` 尚未存在於 `<head>` 則建立並 append；已存在則直接返回（冪等）。CDN stylesheet URL 格式遵照 `CAS-FE-INT-003` 規定。

**SIGNATURE**
`loadCJKFont(locale: "zh-TW" | "zh-CN" | "ja" | "ko"): void`

**TRACE**
- CAS: `CAS-FE-MOD-004`, `CAS-FE-INT-003`, `CAS-FE-INT-004`
- CIS: `DC-STYLE-004`

---

### 4.4 Files（o01）

#### FL-FE-STYLE-001

**PATH**
`src/frontend/src/shared/styles/`

**描述**
Planned Token Repository CSS location：包含全域 CSS Custom Property 定義（`:root` light tokens）、dark theme 覆寫（`:root[data-theme="dark"]` 與 `@media (prefers-color-scheme: dark)` + `:root:not([data-theme="light"])`），以及 DM Sans `@font-face` 宣告（same-origin build output URL）。此路徑是 CAS-FE-ASSURE-001 grep 掃描的基準之一。具體 CSS 模組架構（單一全域 CSS file vs. 根 import 分層）由 gap analysis 後決定。

**TRACE**
- CAS: `CAS-FE-MOD-001`, `CAS-FE-CON-001`, `CAS-FE-CON-005`, `CAS-FE-CON-006`, `CAS-FE-INT-001`, `CAS-FE-ASSURE-001`
- CIS: `DC-STYLE-001`, `DC-STYLE-005`

---

#### FL-FE-STYLE-002

**PATH**
`src/frontend/src/shared/theme/`

**描述**
Planned ThemeManager module location：包含 `useTheme` hook（`CL-STYLE-001`）與 `initTheme` pre-React init 函式（`FN-STYLE-001`）的 TypeScript 模組。`initTheme` 的確切所屬檔案（此目錄下獨立 ts 檔案 vs. Vite entry `main.ts`）由 CSS/task 規格在 Open Q 解決後決定。

**TRACE**
- CAS: `CAS-FE-MOD-002`, `CAS-FE-CON-003`, `CAS-FE-CON-004`, `CAS-FE-INT-002`
- CIS: `DC-STYLE-002`, `DC-STYLE-005`

---

#### FL-FE-STYLE-003

**PATH**
`src/frontend/src/shared/locale/`

**描述**
Planned LocaleManager module location：包含 `LocaleManager`（`CL-STYLE-002`）模組，以及 locale → dir / CJK need 的 TypeScript static map。此模組依賴 `CL-STYLE-003`（FontLoader）完成 CJK 字型通知。

**TRACE**
- CAS: `CAS-FE-MOD-003`, `CAS-FE-CON-002`, `CAS-FE-INT-003`
- CIS: `DC-STYLE-003`

---

#### FL-FE-STYLE-004

**PATH**
`src/frontend/src/shared/fonts/`

**描述**
Planned FontLoader module location：包含 `FontLoader`（`CL-STYLE-003`）模組與 `loadCJKFont`（`FN-STYLE-002`）函式。此模組在 runtime 動態注入 Noto Sans CJK CDN `<link>`；DM Sans `@font-face` 由 `FL-FE-STYLE-001`（Token Repository CSS）宣告，不在此模組定義。

**TRACE**
- CAS: `CAS-FE-MOD-004`, `CAS-FE-CON-005`, `CAS-FE-INT-003`, `CAS-FE-INT-004`
- CIS: `DC-STYLE-004`
