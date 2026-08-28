---
id: css-software-issue-assistant-product-baseline
document: Coding Structure Specification
version: 0.1.2
status: draft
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
  primary: docs/specs/cis.md
  related:
    - docs/specs/srs.md
    - docs/specs/sds.md
    - docs/workflow/interviews/cas-i00-software-issue-assistant-product-baseline.md
    - docs/workflow/interviews/cis-i00-software-issue-assistant-product-baseline.md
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
  - FN-AUTH-001
  - FN-FILES-001
  - FN-SEARCH-001
  - FN-FEEDBACK-001
  - FL-FE-001
  - FL-FE-002
  - FL-BE-001
  - FL-BE-002
  - FL-BE-003
  - FL-BE-004
created: 2026-08-27
updated: 2026-08-27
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
| 0.1.2 | 2026-08-28 | AI Model | 依使用者明確要求，把 source code 產出根目錄從並列的 `frontend/`、`backend/` 收斂為單一 `src/` 之下的 `src/frontend/`、`src/backend/`，限制所有原始碼只能落在 `src/` 內。更新 §2.1 Structural Context、§2.3 Structural Hierarchy 與全部 `PK-*`/`FL-*` 項目的 path；不新增或移除任何 Trace ID，CAS/CIS trace 關係不變。 |

---

## 1. 簡介

### 1.1 目的

本 CSS 將 CAS architecture guardrails 與 CIS conceptual implementation decisions 轉換成 planned code structure。它讓後續 source generation 或 implementation task 能知道應建立哪些 packages、modules、classes、functions 與 files，以及每個 structural element 的責任邊界。

### 1.2 範圍

本 CSS 涵蓋 frontend React SPA structure 與 backend FastAPI/service structure 的 planned blueprint。它包含 logical package boundaries、核心 class/function responsibilities 與 planned file paths。它不建立實際 source files，不指定 function body，不定義 algorithms，不定義 database schema details，也不產生 tests。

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

### 1.5 文件概覽

第 2 節描述 structural context、responsibilities 與 hierarchy。第 3 節定義 packages、classes、functions 與 files。每個 structural item 都保留 CAS/CIS trace。

---

## 2. Structure Overview

> 本節只描述 structural context 與 hierarchy，不描述 behavior specification 或 implementation details。

### 2.1 Structural Context

Software Issue Assistant 的 planned structure 統一收斂在單一 `src/` root 之下，分為 `src/frontend/` 與 `src/backend/` 兩個 source root，限制所有產生的原始碼只能落在 `src/` 之內。Frontend root 承擔 React SPA、screen composition、feature UI、API client contract 與 design-system alignment。Backend root 承擔 FastAPI entry boundary、application services、domain workflows、persistence/retrieval adapters、AI/SMTP adapters 與 operational lifecycle structures。

### 2.2 Structural Responsibilities

* Frontend structures own route/screen composition、UI state、conversation context、design tokens 與 API client boundary。
* Backend API structures own request/response contract、identity binding、authorization gate 與 error response shape。
* Backend service/domain structures own Auth、Settings、Files、Search、Feedback workflows 的 structural responsibility。
* Adapter structures own SQLite、file storage、ChromaDB、OpenAI API 與 SMTP interaction boundaries。
* Shared structures own common domain IDs、trace references、lifecycle state names 與 error/result envelopes。

### 2.3 Structural Hierarchy

```text
src/
  frontend/
    app/
    features/
    shared/
  backend/
    app/
      api/
      core/
      domain/
      services/
      adapters/
      persistence/
```

以上 path 是 planned structure，不代表目前檔案已存在。所有 source code 的產出都限制在 `src/`
之內；`src/` 之外只允許 build/package manifest（如 `package.json`、`requirements.txt`、
`vite.config.ts`）等非 source-code 設定檔案。

---

## 3. Structural Elements

> 每個 structural element 只定義一個主要責任。

### 3.1 Packages

#### PK-FE-001

**標題**
Frontend application shell package

**描述**
`src/frontend/app/` owns SPA-level composition：routing、authenticated layout、navigation rail、theme/language application、global providers 與 screen mounting boundaries。

**TRACE**
- CAS: `CAS-ARCH-001`, `CAS-CON-001`, `CAS-MOD-001`, `CAS-MOD-002`, `CAS-INT-001`
- CIS: `DC-FOUND-001`, `DC-UI-001`, `DC-SETTINGS-001`

---

#### PK-FE-002

**標題**
Frontend feature packages

**描述**
`src/frontend/features/` owns feature-level UI structures for auth、settings、files、search、feedback、admin。每個 feature package owns screen-specific state、forms、view models 與 API client usage，但不得直接 access storage、SMTP、OpenAI API 或 vector index。

**TRACE**
- CAS: `CAS-MOD-001`, `CAS-MOD-002`
- CIS: `DC-AUTH-001`, `DC-SETTINGS-001`, `DC-FILE-001`, `DC-SEARCH-001`, `DC-FEEDBACK-001`, `DC-UI-001`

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
`src/backend/app/services/` owns application service boundaries for auth/account、settings、file ingestion、search consultation、answer assembly、feedback/enrichment、audit 與 retention orchestration。Services depend on domain records and adapters, not on UI implementation.

**TRACE**
- CAS: `CAS-MOD-004`, `CAS-MOD-005`, `CAS-MOD-006`, `CAS-MOD-007`, `CAS-CON-004`
- CIS: `DC-AUTH-001`, `DC-SETTINGS-001`, `DC-FILE-002`, `DC-SEARCH-001`, `DC-FEEDBACK-001`, `DC-OPS-001`

---

#### PK-BE-004

**標題**
Backend adapter and persistence package

**描述**
`src/backend/app/adapters/` 與 `src/backend/app/persistence/` own infrastructure boundaries for SQLite、file storage、ChromaDB、OpenAI API、SMTP 與 secret-aware configuration access。Feature services interact through interfaces rather than provider-specific details.

**TRACE**
- CAS: `CAS-CON-002`, `CAS-INT-002`, `CAS-INT-003`, `CAS-INT-004`
- CIS: `DC-FOUND-002`, `DC-FILE-001`, `DC-SEARCH-002`, `DC-AUTH-002`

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

### 3.4 Files

#### FL-FE-001

**PATH**
`src/frontend/app/`

**描述**
Planned frontend app root for SPA composition, providers, routing, authenticated layout, navigation, theme and language application. This path owns app-level structure, not feature business behavior.

**TRACE**
- CAS: `CAS-MOD-001`, `CAS-INT-001`
- CIS: `DC-FOUND-001`, `DC-UI-001`

---

#### FL-FE-002

**PATH**
`src/frontend/features/`

**描述**
Planned frontend feature root with substructures for `auth/`, `settings/`, `files/`, `search/`, `feedback/`, and `admin/`. Each feature owns screen state and API client usage for its product capability.

**TRACE**
- CAS: `CAS-MOD-002`
- CIS: `DC-AUTH-001`, `DC-SETTINGS-001`, `DC-FILE-001`, `DC-SEARCH-001`, `DC-FEEDBACK-001`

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
Planned backend domain root for domain records, trace references, lifecycle states, value objects and domain result envelopes.

**TRACE**
- CAS: `CAS-ARCH-002`, `CAS-ASSURE-001`, `CAS-MOD-004`, `CAS-MOD-005`, `CAS-MOD-006`, `CAS-MOD-007`
- CIS: `DC-FOUND-001`, `DC-FILE-002`, `DC-OPS-001`

---

#### FL-BE-003

**PATH**
`src/backend/app/services/`

**描述**
Planned backend service root for auth/account, settings, file lifecycle, consultation, answer assembly, feedback/enrichment, audit and retention service boundaries.

**TRACE**
- CAS: `CAS-MOD-004`, `CAS-MOD-005`, `CAS-MOD-006`, `CAS-MOD-007`
- CIS: `DC-AUTH-002`, `DC-SETTINGS-001`, `DC-FILE-001`, `DC-SEARCH-002`, `DC-FEEDBACK-002`

---

#### FL-BE-004

**PATH**
`src/backend/app/adapters/` and `src/backend/app/persistence/`

**描述**
Planned backend infrastructure roots for SQLite persistence, local file storage, ChromaDB retrieval, OpenAI API, SMTP and secret-aware configuration adapters.

**TRACE**
- CAS: `CAS-CON-002`, `CAS-INT-002`, `CAS-INT-003`, `CAS-INT-004`
- CIS: `DC-FOUND-002`, `DC-FILE-001`, `DC-SEARCH-002`, `DC-AUTH-002`
