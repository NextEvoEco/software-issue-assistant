---
id: sts-software-issue-assistant-product-baseline
document: Software Test Specification
version: 0.2.0
status: confirmed
requirements_baseline: docs/specs/srs.md
author: human user
generate: AI Model
owner_role: test-analyst
refs:
  objective: docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
  boundary: docs/workflow/boundaries/sts-b00-software-issue-assistant-product-baseline.md
  requirements_baseline: docs/specs/srs.md
  interview: docs/workflow/interviews/sts-i00-software-issue-assistant-product-baseline.md
  impact_report: null
  upstream:
    - docs/specs/srs.md
    - docs/specs/sds.md
    - docs/specs/cas.md
    - docs/specs/cis.md
    - docs/specs/css.md
    - docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
    - docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md
    - docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md
    - docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md
    - docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md
    - docs/workflow/boundaries/css-b01-llm-connection-model-configuration.md
    - docs/workflow/boundaries/sts-b01-llm-connection-model-configuration.md
  primary: docs/specs/srs.md
  related:
    - docs/workflow/interviews/sds-i00-software-issue-assistant-product-baseline.md
    - docs/workflow/interviews/cas-i00-software-issue-assistant-product-baseline.md
    - docs/workflow/interviews/cis-i00-software-issue-assistant-product-baseline.md
    - docs/workflow/interviews/css-i00-software-issue-assistant-product-baseline.md
    - docs/workflow/interviews/sds-i01-llm-connection-model-configuration.md
    - docs/workflow/interviews/cas-i01-llm-connection-model-configuration.md
    - docs/workflow/interviews/cis-i01-llm-connection-model-configuration.md
    - docs/workflow/interviews/css-i01-llm-connection-model-configuration.md
    - docs/workflow/interviews/sts-i01-llm-connection-model-configuration.md
    - docs/design/llm_settings.html
    - docs/design/zh-tw/llm_settings.html
trace_ids:
  - STS-TC-UNIT-001
  - STS-TC-UNIT-002
  - STS-TC-UNIT-003
  - STS-TC-UNIT-004
  - STS-TC-UNIT-005
  - STS-TC-UNIT-006
  - STS-TC-UNIT-007
  - STS-TC-UNIT-008
  - STS-TC-UNIT-009
  - STS-TC-INT-001
  - STS-TC-INT-002
  - STS-TC-INT-003
  - STS-TC-INT-004
  - STS-TC-INT-005
  - STS-TC-INT-006
  - STS-TC-INT-007
  - STS-TC-INT-008
  - STS-TC-INT-009
  - STS-TC-INT-010
  - STS-TC-INT-011
  - STS-TC-E2E-001
  - STS-TC-E2E-002
  - STS-TC-E2E-003
  - STS-TC-E2E-004
  - STS-TC-E2E-005
  - STS-TC-E2E-006
  - STS-TC-E2E-007
  - STS-TC-E2E-008
created: 2026-08-27
updated: 2026-08-31
---

# Software Test Specification（STS）

> 產生邊界：`docs/workflow/boundaries/sts-b00-software-issue-assistant-product-baseline.md`
> 本文件必須維持在 target Boundary 內，並保留 Objective、requirements baseline 與 upstream refs。

> 本文件定義 structural test specification。它描述 externally observable behaviors、acceptance conditions、preconditions、actions 與 expected results，不假設任何 test framework、tooling 或 implementation strategy。

---

## 變更紀錄

| 版本  | 日期       | 作者     | 說明                                                                                                                                                                                                                                                                                         |
| ----- | ---------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0.1.0 | 2026-08-27 | AI Model | 依據 SRS、SDS、CAS、CIS、CSS 產生初版 STS。                                                                                                                                                                                                                                                  |
| 0.1.1 | 2026-08-27 | AI Model | 依據 `sts-i00-software-issue-assistant-product-baseline` interview 的確認結果：為 `CON-UI-001`、`NFR-PERF-001`、`CAS-CON-004` 補上既有 test case 的 trace；新增 `STS-TC-INT-007`、`STS-TC-INT-008` 涵蓋自主託管邊界與分層架構/API-data 基礎；在 Appendix A.3 補上 `NFR-MAINT-001` 例外說明。 |
| 0.2.0 | 2026-08-31 | AI Model | 依據 `docs/workflow/boundaries/sts-b01-llm-connection-model-configuration.md` 與已 confirmed 的 `srs-b01`/`sds-b01`/`cas-b01`/`cis-b01`/`css-b01`，新增 LLM Provider and Model Configuration 測試規格：`STS-TC-UNIT-007`–`009`、`STS-TC-INT-009`–`011`、`STS-TC-E2E-007`–`008`；並延伸既有 `STS-TC-INT-007` 涵蓋多 provider family。既有 `sts-b00` 範圍內容與 Trace ID 保持不變。 |

---

## 1. 簡介

### 1.1 目的

本 STS 定義 Software Issue Assistant 在 implementation 前應具備的 test specification baseline。它把 SRS requirements、SDS design、CAS architecture guardrails、CIS conceptual decisions 與 CSS planned structure 轉換為 unit、integration 與 end-to-end test coverage。

### 1.2 範圍

本 STS 覆蓋 Auth、Settings、Files、Search、Feedback、LLM Provider/Model Configuration、UI state、traceability、retention、adapter boundary 與 planned structure。它不產生 executable tests，不指定 test framework，不執行測試，也不檢查尚不存在的 source code。

### 1.3 定義、縮寫與術語

| 術語              | 說明                                                                                                        |
| ----------------- | ----------------------------------------------------------------------------------------------------------- |
| STS               | Software Test Specification。                                                                               |
| Unit test         | 驗證單一 structural unit 或 domain rule 的測試規格。                                                        |
| Integration test  | 驗證 components、services、adapters 或 persistence/retrieval boundary 互動的測試規格。                      |
| E2E test          | 驗證完整 user workflow 與 observable UI/API outcome 的測試規格。                                            |
| Observable result | 可由 UI state、API response、record state、audit entry、lifecycle state 或 trace reference 客觀觀察的結果。 |

### 1.4 參考

* `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
* `docs/workflow/boundaries/sts-b00-software-issue-assistant-product-baseline.md`
* `docs/specs/srs.md`
* `docs/specs/sds.md`
* `docs/specs/cas.md`
* `docs/specs/cis.md`
* `docs/specs/css.md`
* `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`
* `docs/workflow/boundaries/sts-b01-llm-connection-model-configuration.md`
* `docs/design/llm_settings.html`

### 1.5 文件概覽

第 2 節說明整體測試觀點、範圍、角色、環境假設、約束與依賴。第 3 節定義 unit、integration 與 E2E test cases。Appendix A 說明 traceability policy。Appendix B 說明 authoring constraints。

---

## 2. Overall Test Description

### 2.1 Test Perspective

測試採用三層觀點：

* Unit：驗證單一 service boundary、domain state、conversion rule、trace mapping 或 structural contract 的 isolation-level behavior，依 specification 使用 mocked dependencies。
* Integration：驗證 API、service、adapter、persistence/retrieval、AI/SMTP adapter outcome 與 lifecycle state 的 component interaction。
* E2E：驗證完整 user workflows，包含 UI state、form submission、navigation、observable records、trace display、accessibility/responsive states。

### 2.2 Test Scope and Coverage

* Auth：login/logout、JWT session、protected access、single-role authorization、account status、audit、SMTP-dependent flows。
* Settings：current-user profile/preference ownership、avatar upload state、language/theme persistence、dirty-state behavior。
* Files：upload queue、document type、supported formats、processing lifecycle、Problem Trace extraction、field coverage、soft deletion、retention/purge。
* Search：clarification、retrieval、structured 15-field answer、confidence/similarity、inline trace、stateless backend conversation handling。
* Feedback：rating conversion、tags/comments、AI self-evaluation、Chat History、New Issue enrichment、Feedback History。
* LLM Provider/Model Configuration：admin-only provider/model 設定、generation/embedding model 分離、model list 管理、save/test-connection 分離、secret 保護、LLM-dependent workflow blocking、runtime connection state 可觀察性。
* Cross-cutting：backend authorization、secret handling、traceability、RAG field consistency、accessibility、observability、adapter isolation。

### 2.3 Test Roles and Responsibilities

| 角色             | 責任                                                                        |
| ---------------- | --------------------------------------------------------------------------- |
| Test Analyst     | 維護 STS、traceability 與 coverage intent。                                 |
| Developer        | 後續依 STS 實作 executable tests 與 source behavior。                       |
| Quality Engineer | 後續執行測試、記錄 evidence、追蹤 coverage gaps。                           |
| Admin test actor | 驗證 admin-only account、audit、SMTP、upload/search workflows。             |
| User test actor  | 驗證 general user settings、upload、search、feedback、New Issue workflows。 |

### 2.4 Test Environment Assumptions

* Source code、test code、dependency manifests、test runner 與 CI commands 尚未存在。
* 後續 unit tests 可使用 mock/stub adapters 驗證 isolated structural behavior。
* 後續 integration tests 應使用 application boundary 內可控制的 SQLite、file storage、ChromaDB/test double、AI adapter/test double 與 SMTP adapter/test double。
* 後續 E2E tests 應透過 UI 與 API observable outcomes 驗證 user workflows。
* 目前 STS 只定義 specification，不執行任何測試。

### 2.5 Test Constraints

* 不得從尚未存在的 source code 推導測試。
* 不得指定未確認 test framework 或 CI tool。
* 每個 test case 必須 trace 到上游 spec IDs。
* 測試 expected result 必須可客觀觀察。
* UI-related tests 必須覆蓋 design contract、accessibility、responsive 與 state behavior。

### 2.6 Assumptions and Dependencies

* SRS、SDS、CAS、CIS、CSS 是目前完整 specification graph。
* Requirements baseline route 是 consolidated `srs`。
* CSS paths 是 planned structure，不代表 repository source files 已存在。
* CAS/CIS/CSS interviews 中的 scaffold gaps 是 non-blocking；但後續 implementation/testing evidence 不得聲稱已完成。

---

## 3. Test Specifications

> 每個 test specification 都必須可唯一識別、可追溯且可客觀驗證。

### 3.1 Unit Test Suite

> Unit tests 驗證單一 function、class 或 domain rule。Dependencies 使用 mock/stub，測試保持快速且 isolation-focused。

#### STS-TC-UNIT-001

**標題**
身份驗證與 session outcome 規格

**LAYER**
UNIT - 驗證 isolated auth/session boundary。

**描述**
驗證 login credential outcome、JWT session outcome、expired session outcome 與 account status gate 能被表示為明確 domain outcomes。

**GIVEN / 前置條件**
存在 mock user/account records，涵蓋 active、inactive、locked 與 invalid credentials。

**WHEN / 測試動作**
對 auth/session structural operation 提供不同 credential 與 account state 組合。

**THEN / 預期結果**
系統回傳 success、invalid credentials、inactive、locked 或 expired session 等可區分 outcome，且不暴露 plaintext password。

**TRACE**
- SRS: `FR-AUTH-001`, `FR-AUTH-003`, `FR-AUTH-005`, `FR-AUTH-011`, `NFR-SEC-002`
- SDS: `SDS-CMP-001`, `SDS-FLOW-001`
- CAS: `CAS-MOD-004`, `CAS-CON-003`
- CIS: `DC-AUTH-001`
- CSS: `CL-AUTH-001`, `FN-AUTH-001`

---

#### STS-TC-UNIT-002

**標題**
Role authorization decision 規格

**LAYER**
UNIT - 驗證 isolated authorization rule。

**描述**
驗證 `admin` 與 `user` single-role model 對 protected operation、admin-only operation 與 current-user ownership operation 的 authorization outcome。

**GIVEN / 前置條件**
存在 mock identity contexts，分別代表 unauthenticated、admin、user、不同 user owner。

**WHEN / 測試動作**
對 authorization structural operation 提供 operation type 與 user context。

**THEN / 預期結果**
系統回傳 allow 或 403/forbidden outcome；current-user scoped settings 不允許跨 user access。

**TRACE**
- SRS: `FR-AUTH-004`, `FR-AUTH-006`, `FR-SETTINGS-007`, `NFR-SEC-001`
- SDS: `SDS-CMP-002`, `SDS-XCUT-001`
- CAS: `CAS-MOD-003`, `CAS-CON-003`
- CIS: `DC-AUTH-001`, `DC-SETTINGS-001`
- CSS: `PK-BE-001`, `CL-AUTH-001`

---

#### STS-TC-UNIT-003

**標題**
Settings preference state 規格

**LAYER**
UNIT - 驗證 isolated settings state 與 preference rule。

**描述**
驗證 display name、avatar state、language、theme、dirty state 與 current-user ownership 可被表示為獨立 settings outcomes。

**GIVEN / 前置條件**
存在 current-user settings input、invalid avatar input、supported locale/theme input 與 dirty form state。

**WHEN / 測試動作**
對 settings structural operation 提供 save、cancel、avatar validation、language/theme update 與 ownership check input。

**THEN / 預期結果**
系統回傳 success、failure、invalid avatar、dirty warning、saved preference 或 ownership denied 等 outcome。

**TRACE**
- SRS: `FR-SETTINGS-001`, `FR-SETTINGS-003`, `FR-SETTINGS-004`, `FR-SETTINGS-005`, `FR-SETTINGS-006`, `FR-SETTINGS-007`
- SDS: `SDS-CMP-004`, `SDS-XCUT-004`
- CAS: `CAS-MOD-001`, `CAS-MOD-002`
- CIS: `DC-SETTINGS-001`
- CSS: `PK-FE-002`, `FL-FE-002`, `PK-BE-003`

---

#### STS-TC-UNIT-004

**標題**
File lifecycle state 規格

**LAYER**
UNIT - 驗證 isolated file lifecycle rule。

**描述**
驗證 upload、parsing、indexing、ready、error、soft deleted、recoverable 與 purge eligible states 可被正確表示，並保留 document type 與 source reference。

**GIVEN / 前置條件**
存在 mock file metadata、document type、processing outcome、delete marker 與 retention dates。

**WHEN / 測試動作**
對 file lifecycle structural operation 提供 upload registration、processing update、delete 與 retention inputs。

**THEN / 預期結果**
系統回傳正確 lifecycle state、field coverage state、30 天 recovery state 與 90 天 purge eligibility state。

**TRACE**
- SRS: `FR-FILES-001`, `FR-FILES-002`, `FR-FILES-003`, `FR-FILES-008`, `CON-DATA-001`
- SDS: `SDS-CMP-005`, `SDS-FLOW-002`, `SDS-FLOW-005`
- CAS: `CAS-MOD-005`, `CAS-CON-005`
- CIS: `DC-FILE-001`, `DC-FILE-002`
- CSS: `CL-FILES-001`, `FN-FILES-001`

---

#### STS-TC-UNIT-005

**標題**
Problem Trace answer model 規格

**LAYER**
UNIT - 驗證 isolated answer model mapping。

**描述**
驗證 retrieved evidence 可被映射為 15 個 Problem Trace fields、三個固定 categories、source references、missing fields、confidence 與 similarity display data。

**GIVEN / 前置條件**
存在 mock retrieved chunks，包含 populated fields、missing fields、source references 與 similarity scores。

**WHEN / 測試動作**
對 answer assembly structural operation 提供 retrieved evidence outcome。

**THEN / 預期結果**
Answer outcome 包含 `Problem Profile`、`Cause & Scope`、`Resolution` 三分類、全部 15 fields、source references、missing state 與 confidence/similarity data。

**TRACE**
- SRS: `FR-SEARCH-004`, `FR-SEARCH-006`, `FR-SEARCH-007`, `NFR-USE-001`, `BA-TRACE-001`
- SDS: `SDS-CMP-008`, `SDS-XCUT-002`, `SDS-XCUT-003`
- CAS: `CAS-MOD-006`, `CAS-INT-004`
- CIS: `DC-SEARCH-002`
- CSS: `CL-SEARCH-001`, `FN-SEARCH-001`

---

#### STS-TC-UNIT-006

**標題**
Feedback rating 與 self-evaluation state 規格

**LAYER**
UNIT - 驗證 isolated feedback conversion 與 record state。

**描述**
驗證 5-star half-star rating 能轉換為 10-point scale，feedback record 能表示 tags、comment、AI self-evaluation dimensions 與 self-evaluation failure state。

**GIVEN / 前置條件**
存在 mock feedback input、answer reference、rating value、tags、comment 與 AI self-evaluation outcome。

**WHEN / 測試動作**
對 feedback structural operation 提供 valid/invalid rating 與 AI self-evaluation outcomes。

**THEN / 預期結果**
系統建立 feedback outcome、保存 10-point rating、五個 0-10 self-evaluation dimensions，並在 AI failure 時保留可追溯 feedback state。

**TRACE**
- SRS: `FR-FEEDBACK-001`, `FR-FEEDBACK-002`, `FR-FEEDBACK-003`, `FR-FEEDBACK-004`, `FR-FEEDBACK-005`
- SDS: `SDS-CMP-009`, `SDS-FLOW-004`
- CAS: `CAS-MOD-007`, `CAS-INT-002`
- CIS: `DC-FEEDBACK-001`
- CSS: `CL-FEEDBACK-001`, `FN-FEEDBACK-001`

---

#### STS-TC-UNIT-007

**標題**
LLM provider/model configuration 狀態模型規格

**LAYER**
UNIT - 驗證 isolated LLM 設定狀態模型。

**描述**
驗證 provider family 選擇（OpenAI、Claude、Ollama）、generation model 與 embedding model
分離設定，以及 per-provider model list（static defaults、admin-maintained、provider
discovery、Ollama local discovery 四種來源）可被正確表示為獨立設定狀態。

**GIVEN / 前置條件**
存在 mock provider family 選項、generation/embedding model 輸入，以及四種來源的 model
list 項目。

**WHEN / 測試動作**
對 LLM 設定 structural operation 提供 provider/model 組合與 model list 來源輸入。

**THEN / 預期結果**
系統回傳正確的 provider/model 設定狀態，generation 與 embedding model 保持獨立欄位，
model list 依來源正確分類且不重複。

**TRACE**
- SRS: `FR-LLM-001`, `FR-LLM-002`, `FR-LLM-003`, `FR-LLM-009`
- SDS: `SDS-CMP-010`
- CAS: `CAS-MOD-008`
- CIS: `DC-LLM-001`
- CSS: `CL-LLM-001`

---

#### STS-TC-UNIT-008

**標題**
Save/test-connection 分離與 secret 保護規格

**LAYER**
UNIT - 驗證 isolated save/test-connection 操作與 secret 保護規則。

**描述**
驗證 save configuration 與 test connection 為兩個分離操作：save 不受連線成敗影響；test
connection 結果只作為診斷性 test-connection state，不落為系統保存的 configure state；任何
讀取路徑都不回傳 provider secret 明文。

**GIVEN / 前置條件**
存在 mock 已儲存設定、未儲存輸入、成功/失敗連線結果，以及 `.env` secret 值。

**WHEN / 測試動作**
分別觸發 save configuration（連線可用/不可用兩種情境）與 test connection（對目前輸入或
已儲存設定）。

**THEN / 預期結果**
Save 操作在連線不可用時仍成功；test connection 結果不影響已保存的 configure state；任何
回傳結果都不包含 secret 明文。

**TRACE**
- SRS: `FR-LLM-004`, `FR-LLM-005`, `FR-LLM-006`, `NFR-LLM-001`
- SDS: `SDS-FLOW-006`
- CAS: `CAS-INT-005`, `CAS-CON-006`
- CIS: `DC-LLM-002`
- CSS: `CL-LLM-001`, `FN-LLM-001`, `FN-LLM-002`

---

#### STS-TC-UNIT-009

**標題**
LLM runtime connection state 記錄規格

**LAYER**
UNIT - 驗證 isolated runtime connection state 記錄行為。

**描述**
驗證實際 runtime 呼叫 active LLM provider 的連線結果，能被正確記錄為 runtime connection
state，與 test connection 的診斷結果分開，且不包含 secret 明文。

**GIVEN / 前置條件**
存在 mock runtime 呼叫結果（成功、失敗、逾時），與獨立的 test connection 診斷結果。

**WHEN / 測試動作**
對 connection monitor structural operation 提供不同 runtime 呼叫結果。

**THEN / 預期結果**
系統記錄對應的 runtime connection state，且與 test connection 結果保持獨立、不互相覆蓋；
記錄內容不含 secret 明文。

**TRACE**
- SRS: `FR-LLM-007`, `NFR-LLM-001`
- SDS: `SDS-OPS-003`
- CAS: `CAS-ASSURE-001`
- CIS: `DC-LLM-003`
- CSS: `CL-LLM-002`

---

### 3.2 Integration Test Suite

> Integration tests 驗證 components、services、adapters 與 data flow 的互動。測試仍不指定 framework 或 executable code。

#### STS-TC-INT-001

**標題**
Login、authorization 與 audit integration 規格

**LAYER**
INTEGRATION - 驗證 API、identity、authorization、audit interaction。

**描述**
驗證 login request、JWT session outcome、protected API access、403 failure 與 audit record capture 能在 backend boundary 內整合。

**GIVEN / 前置條件**
存在 admin/user accounts、audit record storage boundary 與 protected operation。

**WHEN / 測試動作**
執行 successful login、failed login、protected access 與 unauthorized access。

**THEN / 預期結果**
成功 login 產生 session outcome；failed login 與 account/role changes 產生 audit records；unauthorized operation 回傳 403 outcome。

**TRACE**
- SRS: `FR-AUTH-001`, `FR-AUTH-004`, `FR-AUTH-006`, `FR-AUTH-007`
- SDS: `SDS-FLOW-001`, `SDS-XCUT-001`
- CAS: `CAS-MOD-003`, `CAS-MOD-004`, `CAS-CON-003`
- CIS: `DC-AUTH-001`, `DC-AUTH-002`
- CSS: `PK-BE-001`, `PK-BE-002`, `PK-BE-003`

---

#### STS-TC-INT-002

**標題**
SMTP configuration 與 account notification integration 規格

**LAYER**
INTEGRATION - 驗證 account service 與 SMTP adapter interaction。

**描述**
驗證 SMTP settings、connectivity test、password reset/account notification request 與 mail failure reporting 能透過 adapter boundary 表示。

**GIVEN / 前置條件**
存在 admin context、SMTP configuration boundary、account notification event 與 success/failure SMTP adapter outcomes。

**WHEN / 測試動作**
Admin 設定 SMTP、測試 connectivity，並觸發 password reset 或 account notification。

**THEN / 預期結果**
SMTP success/failure outcome 可觀察；mail failure 被記錄且不阻斷 unrelated account operation。

**TRACE**
- SRS: `FR-AUTH-005`, `FR-AUTH-008`, `FR-AUTH-010`, `NFR-REL-001`
- SDS: `SDS-INT-004`, `SDS-ERR-001`
- CAS: `CAS-INT-003`, `CAS-MOD-004`
- CIS: `DC-AUTH-002`
- CSS: `PK-BE-004`, `FL-BE-004`

---

#### STS-TC-INT-003

**標題**
Upload、extraction、storage 與 vector indexing integration 規格

**LAYER**
INTEGRATION - 驗證 file lifecycle、extraction、persistence、retrieval adapter interaction。

**描述**
驗證 file upload metadata、stored file reference、Problem Trace fragment extraction、field coverage 與 vector index reference 在 application boundary 內保持 traceable。

**GIVEN / 前置條件**
存在 supported document input、file storage boundary、structured persistence boundary、vector adapter boundary 與 extraction outcome。

**WHEN / 測試動作**
提交 upload 並完成 parsing/indexing lifecycle。

**THEN / 預期結果**
File lifecycle 進入 Ready 或 Error；Ready result 包含 parsed-field count、15-field coverage、source file references 與 vector retrieval references。

**TRACE**
- SRS: `FR-FILES-001`, `FR-FILES-003`, `FR-FILES-004`, `FR-FILES-006`, `NFR-PERF-001`
- SDS: `SDS-FLOW-002`, `SDS-INT-002`
- CAS: `CAS-MOD-005`, `CAS-CON-002`, `CAS-INT-004`
- CIS: `DC-FILE-001`
- CSS: `CL-FILES-001`, `FL-BE-002`, `FL-BE-004`

---

#### STS-TC-INT-004

**標題**
Consultation、retrieval、AI adapter 與 answer assembly integration 規格

**LAYER**
INTEGRATION - 驗證 search/answer component interaction。

**描述**
驗證 frontend-provided conversation context、clarification decision、retrieval results、AI adapter outcome、structured answer 與 inline trace data 的整合。

**GIVEN / 前置條件**
存在 indexed evidence、conversation context、retrieval adapter outcome 與 AI adapter success/low-confidence/no-result outcomes。

**WHEN / 測試動作**
提交 support question，分別觸發 clarification、retrieval answer、low confidence 與 no-results outcomes。

**THEN / 預期結果**
系統回傳對應 consultation state，且 answer outcome 包含 15 fields、source references、confidence/similarity 與 inline trace data。

**TRACE**
- SRS: `FR-SEARCH-001`, `FR-SEARCH-002`, `FR-SEARCH-003`, `FR-SEARCH-004`, `FR-SEARCH-005`, `FR-SEARCH-006`, `FR-SEARCH-007`, `FR-SEARCH-008`, `NFR-PERF-001`
- SDS: `SDS-FLOW-003`, `SDS-CMP-007`, `SDS-CMP-008`
- CAS: `CAS-MOD-006`, `CAS-INT-001`, `CAS-INT-002`, `CAS-INT-004`, `CAS-CON-004`
- CIS: `DC-SEARCH-001`, `DC-SEARCH-002`
- CSS: `CL-SEARCH-001`, `FN-SEARCH-001`

---

#### STS-TC-INT-005

**標題**
Feedback、AI self-evaluation 與 New Issue enrichment integration 規格

**LAYER**
INTEGRATION - 驗證 feedback/enrichment service、AI adapter、persistence interaction。

**描述**
驗證 feedback submission、rating conversion、AI self-evaluation、Chat History update、New Issue creation 與 validated Issue handoff 的整合。

**GIVEN / 前置條件**
存在 answer reference、query context、linked evidence、feedback input、New Issue input 與 AI self-evaluation adapter outcome。

**WHEN / 測試動作**
提交 feedback，並從 answer 建立 New Issue。

**THEN / 預期結果**
Feedback record、AI self-evaluation dimensions、Chat History summary、New Issue record、field coverage 與 evidence links 都可觀察且可追溯。

**TRACE**
- SRS: `FR-FEEDBACK-001`, `FR-FEEDBACK-004`, `FR-FEEDBACK-005`, `FR-FEEDBACK-006`, `FR-FEEDBACK-007`, `FR-FEEDBACK-008`, `BA-FEEDBACK-001`
- SDS: `SDS-FLOW-004`, `SDS-CMP-009`
- CAS: `CAS-MOD-007`, `CAS-INT-002`, `CAS-INT-004`
- CIS: `DC-FEEDBACK-001`, `DC-FEEDBACK-002`
- CSS: `CL-FEEDBACK-001`, `FN-FEEDBACK-001`

---

#### STS-TC-INT-006

**標題**
Retention、audit 與 purge lifecycle integration 規格

**LAYER**
INTEGRATION - 驗證 retention lifecycle interaction。

**描述**
驗證 audit log retention、file soft deletion、30-day recovery window 與 90-day purge lifecycle 在 persistence/retrieval boundaries 中可被協調。

**GIVEN / 前置條件**
存在 audit records、deleted file records、stored file references、indexed content references 與 retention dates。

**WHEN / 測試動作**
評估 30-day recovery window、90-day audit/file purge eligibility 與 purge outcome。

**THEN / 預期結果**
Audit logs 在 retention 到期後可 purge；deleted file 在 30 天內 recoverable；90 天後 file content 與 indexed content purge outcome 可觀察。

**TRACE**
- SRS: `FR-AUTH-007`, `FR-FILES-008`, `CON-DATA-001`
- SDS: `SDS-FLOW-005`, `SDS-OPS-002`
- CAS: `CAS-CON-005`, `CAS-ASSURE-001`
- CIS: `DC-FILE-002`, `DC-OPS-001`
- CSS: `CL-FILES-001`, `FL-BE-002`, `FL-BE-003`

---

#### STS-TC-INT-007

**標題**
自主託管、local-first infrastructure boundary integration 規格

**LAYER**
INTEGRATION - 驗證 self-hosted、local-first 基礎設施邊界的整合。

**描述**
驗證核心 state（結構化資料、檔案內容、向量索引）維持 local-first，僅透過明確 adapter 邊界與可設定的 AI provider（OpenAI、Claude、Ollama）、SMTP 等 external service 互動，且不引入 Redis、SSR-first frontend 或 mandatory third-party mail SaaS 等未核准依賴。

**GIVEN / 前置條件**
存在 SQLite-backed structured persistence boundary、local file storage boundary、ChromaDB-backed vector retrieval boundary，以及可設定的 AI provider adapter（OpenAI、Claude、Ollama）與 SMTP adapter 的 test double。

**WHEN / 測試動作**
針對 structured data、file storage、vector retrieval 執行 read/write 操作，並透過 adapter 邊界觸發 AI 與 mail 相關操作。

**THEN / 預期結果**
結構化資料、檔案內容與向量索引皆可在 local boundary 內觀察到一致狀態；AI 與 mail 互動只透過對應 adapter 進行，且系統不依賴任何未核准的 external infrastructure（如 Redis session store 或 mandatory mail SaaS）。

**TRACE**
- SRS: `NFR-PORT-001`, `CON-STACK-001`, `CON-LLM-001`
- SDS: `SDS-DES-002`, `SDS-OPS-001`
- CAS: `CAS-ARCH-001`, `CAS-CON-001`
- CIS: `DC-FOUND-002`
- CSS: `PK-BE-004`, `FL-BE-004`

---

#### STS-TC-INT-008

**標題**
分層架構與 API/data foundational boundary integration 規格

**LAYER**
INTEGRATION - 驗證 UI/API/domain/persistence/adapter 分層 dependency direction 與 API/data 介面基礎。

**描述**
驗證系統的 UI layer、API/application service layer、domain workflow layer、persistence/retrieval layer 與 external adapter layer 維持單向 dependency（上層依賴下層 contract，下層不得依賴上層 UI 行為），backend API 具備支援各功能區所需的能力，且 AI adapter 邊界將 provider-specific 行為與 domain modules 隔離。

**GIVEN / 前置條件**
存在跨 Auth、Settings、Files、Search、Feedback 的 API/application service boundary、domain workflow boundary、persistence/retrieval boundary，以及 AI adapter test double。

**WHEN / 測試動作**
針對各功能區發出 API request，並檢視 domain workflow 與 persistence/retrieval 之間的呼叫方向；針對 AI 相關操作檢視 domain module 收到的是否為已整理過的 structured outcome。

**THEN / 預期結果**
較低層（domain、persistence、adapter）不會反向依賴較高層（UI、API）的行為或狀態；每個功能區都能透過 backend API 完成對應能力；AI adapter 回傳給 domain module 的是 structured outcome，而非未經處理的 provider-specific 回應。

**TRACE**
- SRS: `FR-API-001`, `FR-DATA-001`
- SDS: `SDS-DES-001`, `SDS-INT-003`
- CAS: `CAS-ARCH-002`, `CAS-ARCH-003`
- CIS: `DC-FOUND-001`
- CSS: `PK-BE-001`, `PK-BE-002`, `PK-BE-003`, `PK-BE-004`

---

#### STS-TC-INT-009

**標題**
LLM admin configuration adapter integration 規格

**LAYER**
INTEGRATION - 驗證 LLM 設定 service、admin configuration adapter、authorization interaction。

**描述**
驗證 admin-only 授權、LLM provider/model 設定讀寫，以及 save configuration 與 test
connection 分離操作，能透過 LLM admin configuration adapter boundary 整合。

**GIVEN / 前置條件**
存在 admin/user contexts、LLM 設定 adapter boundary、`.env` secret 讀取 test double，與
成功/失敗連線的 provider client test double。

**WHEN / 測試動作**
以 admin 與 non-admin context 分別嘗試讀寫 LLM 設定，並執行 save 與 test connection。

**THEN / 預期結果**
Non-admin 請求回傳 403/forbidden outcome；admin 請求成功讀寫設定；save 與 test connection
結果分別可觀察，且皆不回傳 secret 明文。

**TRACE**
- SRS: `FR-LLM-001`, `FR-LLM-004`, `FR-LLM-005`
- SDS: `SDS-INT-005`
- CAS: `CAS-INT-005`, `CAS-CON-006`
- CIS: `DC-LLM-001`, `DC-LLM-002`
- CSS: `CL-LLM-001`, `PK-BE-003`, `PK-BE-004`

---

#### STS-TC-INT-010

**標題**
LLM-dependent workflow blocking integration 規格

**LAYER**
INTEGRATION - 驗證 LLM 設定狀態與 upload/search workflow 的 blocking 整合。

**描述**
驗證無有效 LLM configuration（active provider/model 未設定、`.env` secret 不可讀取，或最近
一次 runtime connection state 失敗）時，upload 與 search 等 LLM-dependent workflows 整體
進入 blocked 狀態；恢復有效設定後，這些 workflows 可重新使用。

**GIVEN / 前置條件**
存在有效與無效兩種 LLM configuration 狀態組合，以及 upload、search API boundary。

**WHEN / 測試動作**
在無效 LLM configuration 狀態下嘗試 upload 與 search；恢復有效狀態後重試。

**THEN / 預期結果**
無效狀態下 upload 與 search 回傳一致的 blocked outcome 與原因；恢復有效狀態後，兩者皆可
正常執行，判定邏輯來源一致（不各自重複實作）。

**TRACE**
- SRS: `FR-LLM-008`, `BA-LLM-001`
- SDS: `SDS-FLOW-007`
- CAS: `CAS-CON-007`
- CIS: `DC-LLM-002`
- CSS: `CL-LLM-001`

---

#### STS-TC-INT-011

**標題**
LLM runtime connection state 可觀察性 integration 規格

**LAYER**
INTEGRATION - 驗證 runtime AI adapter 呼叫與 connection monitor 的整合。

**描述**
驗證實際 runtime 呼叫 active LLM provider（upload extraction、search answer generation、
embedding、AI self-evaluation）時的連線結果，能透過 connection monitor 記錄，並與 test
connection 的診斷結果分開觀察。

**GIVEN / 前置條件**
存在 runtime AI adapter test double（成功/失敗/逾時結果）與獨立的 test connection 診斷
結果。

**WHEN / 測試動作**
觸發 upload extraction、search answer generation 等 runtime AI 呼叫，並個別執行 test
connection。

**THEN / 預期結果**
每次 runtime 呼叫的連線結果都被記錄為可觀察的 runtime connection state，與 test
connection 結果分開呈現，且不包含 secret 明文。

**TRACE**
- SRS: `FR-LLM-007`, `NFR-LLM-001`
- SDS: `SDS-OPS-003`
- CAS: `CAS-ASSURE-001`
- CIS: `DC-LLM-003`
- CSS: `CL-LLM-002`

---

### 3.3 End-to-End Test Suite

> E2E tests 驗證 complete user workflows through UI 與 observable interfaces，不指定 browser automation framework。

#### STS-TC-E2E-001

**標題**
Login、protected navigation 與 logout workflow

**LAYER**
E2E - 驗證完整 authenticated access user workflow。

**描述**
驗證使用者從 login page 登入、進入 authenticated UI、遇到 protected route handling，並透過 logout confirmation 結束 session。

**GIVEN / 前置條件**
存在 active user account 與 login UI。

**WHEN / 測試動作**
使用 valid credentials login，瀏覽 protected page，啟動 logout，確認 logout。

**THEN / 預期結果**
UI 顯示 authenticated area；protected page 可存取；logout confirmation 可見；確認後導回 `/login`。

**TRACE**
- SRS: `FR-AUTH-001`, `FR-AUTH-002`, `FR-AUTH-003`, `FR-AUTH-004`, `FR-UI-001`, `CON-UI-001`
- SDS: `SDS-FLOW-001`, `SDS-INT-001`
- CAS: `CAS-MOD-001`, `CAS-MOD-003`, `CAS-CON-003`
- CIS: `DC-AUTH-001`, `DC-UI-001`
- CSS: `PK-FE-001`, `PK-FE-002`, `FL-FE-001`, `FL-BE-001`

---

#### STS-TC-E2E-002

**標題**
Admin account management 與 SMTP settings workflow

**LAYER**
E2E - 驗證 admin-only management workflow。

**描述**
驗證 admin 可進入 user management、檢視 account list、篩選 account、建立或管理 account，並進入 SMTP settings 測試 mail configuration outcome。

**GIVEN / 前置條件**
存在 admin account、user management UI、audit log UI 與 SMTP settings UI。

**WHEN / 測試動作**
Admin login 後檢視/篩選 accounts、執行 account operation confirmation，並測試 SMTP settings。

**THEN / 預期結果**
Admin-only UI 可見；account operation 需要 confirmation；audit state 可檢視；SMTP test success/failure outcome 可見。

**TRACE**
- SRS: `FR-AUTH-006`, `FR-AUTH-007`, `FR-AUTH-008`, `FR-AUTH-009`, `FR-AUTH-010`, `FR-UI-001`
- SDS: `SDS-CMP-003`, `SDS-INT-004`
- CAS: `CAS-MOD-004`, `CAS-INT-003`
- CIS: `DC-AUTH-002`, `DC-UI-001`
- CSS: `PK-FE-002`, `PK-BE-003`, `FL-FE-002`

---

#### STS-TC-E2E-003

**標題**
Personal settings workflow

**LAYER**
E2E - 驗證 current-user settings workflow。

**描述**
驗證 user 可開啟 personal settings、修改 display name、avatar、language、theme，並看到 dirty、save success/failure 與 RTL/theme state。

**GIVEN / 前置條件**
存在 authenticated user 與 personal settings UI。

**WHEN / 測試動作**
修改 settings fields、觸發 dirty navigation、保存 language/theme/avatar changes。

**THEN / 預期結果**
Dirty warning 可見；save/success/failure state 可見；language/theme preference 套用並保存；使用者不得存取他人 settings。

**TRACE**
- SRS: `FR-SETTINGS-001`, `FR-SETTINGS-002`, `FR-SETTINGS-003`, `FR-SETTINGS-004`, `FR-SETTINGS-005`, `FR-SETTINGS-006`, `FR-SETTINGS-007`, `NFR-USE-002`
- SDS: `SDS-CMP-004`, `SDS-XCUT-004`
- CAS: `CAS-MOD-001`, `CAS-MOD-002`
- CIS: `DC-SETTINGS-001`, `DC-UI-001`
- CSS: `PK-FE-001`, `PK-FE-002`, `FL-FE-002`

---

#### STS-TC-E2E-004

**標題**
File upload、field coverage 與 soft delete workflow

**LAYER**
E2E - 驗證 complete file management workflow。

**描述**
驗證 user 可 upload supported document、查看 upload queue stages、看到 Ready field coverage、在 file list detail panel 檢視 metadata，並執行 soft delete confirmation。

**GIVEN / 前置條件**
存在 authenticated user、file upload UI、file list UI 與 supported document。

**WHEN / 測試動作**
Upload file，等待 Upload/Parsing/Indexing/Ready states，選取 file detail，執行 delete confirmation。

**THEN / 預期結果**
Queue 顯示 stage/progress；Ready 顯示 parsed-field count 與 15-field coverage；file detail 顯示 metadata；delete 後進入 soft-deleted/recoverable state。

**TRACE**
- SRS: `FR-FILES-001`, `FR-FILES-002`, `FR-FILES-003`, `FR-FILES-005`, `FR-FILES-007`, `FR-FILES-008`, `NFR-USE-001`
- SDS: `SDS-FLOW-002`, `SDS-CMP-005`, `SDS-CMP-006`
- CAS: `CAS-MOD-005`, `CAS-INT-004`
- CIS: `DC-FILE-001`, `DC-FILE-002`
- CSS: `PK-FE-002`, `CL-FILES-001`, `FN-FILES-001`

---

#### STS-TC-E2E-005

**標題**
Problem Trace search、clarification、answer 與 inline trace workflow

**LAYER**
E2E - 驗證 complete search consultation workflow。

**描述**
驗證 user 可輸入 support question、回答或 skip clarification、取得 structured answer、查看 confidence/similarity、展開 inline trace，並看到 missing information 或 low-confidence/no-results state。

**GIVEN / 前置條件**
存在 authenticated user、indexed evidence、Issue Trace Chat UI 與 retrievable evidence。

**WHEN / 測試動作**
提交 question，處理 clarification 或 skip，取得 answer，展開/collapse trace。

**THEN / 預期結果**
UI 顯示 clarifying/answering/lowConfidence/no_results states；answer 包含 15 fields 與三分類；populated fields 有 source references；trace 可展開/收合。

**TRACE**
- SRS: `FR-SEARCH-001`, `FR-SEARCH-002`, `FR-SEARCH-004`, `FR-SEARCH-005`, `FR-SEARCH-006`, `FR-SEARCH-007`, `BA-TRACE-001`
- SDS: `SDS-FLOW-003`, `SDS-CMP-007`, `SDS-CMP-008`, `SDS-XCUT-002`
- CAS: `CAS-MOD-006`, `CAS-INT-001`, `CAS-INT-002`
- CIS: `DC-SEARCH-001`, `DC-SEARCH-002`
- CSS: `PK-FE-002`, `CL-SEARCH-001`, `FN-SEARCH-001`

---

#### STS-TC-E2E-006

**標題**
Feedback、Chat History、New Issue 與 Feedback History workflow

**LAYER**
E2E - 驗證 complete feedback/enrichment workflow。

**描述**
驗證 user 可對 answer 評分、選 tags、提交 comment、觸發 AI self-evaluation、查看 Chat History，並從 answer 建立 New Issue，在 Feedback History 中檢視 field coverage 與 detail。

**GIVEN / 前置條件**
存在 authenticated user、completed Problem Trace answer、feedback panel、Chat History UI 與 Feedback History UI。

**WHEN / 測試動作**
選擇 5-star half-star rating、提交 feedback、建立 New Issue、檢視 Feedback History detail。

**THEN / 預期結果**
Submit 在 rating 前 disabled；rating 轉為 10-point scale；self-evaluation dimensions 可見或以 failure state 表示；New Issue 顯示 issue ID；Feedback History 顯示 filters、summary、field coverage 與 details。

**TRACE**
- SRS: `FR-FEEDBACK-001`, `FR-FEEDBACK-002`, `FR-FEEDBACK-003`, `FR-FEEDBACK-004`, `FR-FEEDBACK-005`, `FR-FEEDBACK-006`, `FR-FEEDBACK-007`, `FR-FEEDBACK-008`, `BA-FEEDBACK-001`
- SDS: `SDS-FLOW-004`, `SDS-CMP-009`, `SDS-XCUT-003`
- CAS: `CAS-MOD-007`, `CAS-INT-002`, `CAS-INT-004`
- CIS: `DC-FEEDBACK-001`, `DC-FEEDBACK-002`, `DC-UI-001`
- CSS: `PK-FE-002`, `CL-FEEDBACK-001`, `FN-FEEDBACK-001`

---

#### STS-TC-E2E-007

**標題**
Admin LLM settings 完整操作 workflow

**LAYER**
E2E - 驗證 admin-only LLM provider/model 設定完整使用者流程。

**描述**
驗證 admin 可進入 LLM settings 畫面（`docs/design/llm_settings.html`）、選擇 provider
family 與 model、分別設定 generation 與 embedding model、管理 model list、儲存設定，並
執行 test connection 查看診斷結果。

**GIVEN / 前置條件**
存在 admin account 與 LLM settings UI。

**WHEN / 測試動作**
Admin login 後進入 LLM settings，選擇 provider/model、編輯 model list、儲存設定，並執行
test connection（連線可用與不可用兩種情境）。

**THEN / 預期結果**
一般 user 無法看到或存取此畫面；admin 可見 provider/model 選項與 model list 管理介面；
save 成功即使 test connection 失敗；test connection 結果以獨立診斷狀態呈現，且不顯示
secret 明文。

**TRACE**
- SRS: `FR-LLM-001`, `FR-LLM-002`, `FR-LLM-003`, `FR-LLM-004`, `FR-LLM-005`, `FR-LLM-006`, `FR-LLM-009`, `FR-UI-001`
- SDS: `SDS-CMP-010`, `SDS-FLOW-006`
- CAS: `CAS-MOD-008`
- CIS: `DC-LLM-001`, `DC-LLM-002`
- CSS: `PK-FE-002`, `CL-LLM-001`

---

#### STS-TC-E2E-008

**標題**
無有效 LLM 設定時的 blocked workflow 體驗

**LAYER**
E2E - 驗證使用者端 LLM-dependent workflow blocked/unblocked 體驗。

**描述**
驗證一般 user 在系統無有效 LLM configuration 時，嘗試 upload 或 search 會看到清楚的
blocked 狀態與原因（例如聯繫 admin）；admin 修正設定後，這些 workflow 恢復可用。

**GIVEN / 前置條件**
存在 authenticated user、file upload UI、search UI，以及可由 admin 切換的有效/無效 LLM
configuration 狀態。

**WHEN / 測試動作**
在無效 LLM configuration 狀態下嘗試 upload 與 search；admin 修正設定後，user 重新嘗試。

**THEN / 預期結果**
Blocked 狀態顯示清楚原因與後續動作指引，而非讓使用者進入功能後才失敗；設定恢復有效後，
upload 與 search 可正常使用。

**TRACE**
- SRS: `FR-LLM-008`, `BA-LLM-001`, `FR-UI-001`
- SDS: `SDS-FLOW-007`
- CAS: `CAS-CON-007`
- CIS: `DC-LLM-002`
- CSS: `PK-FE-002`

---

## Appendix A. Traceability Policy (Informative)

### A.1 Trace Enablement

每個 `STS-TC-*` item 都包含 SRS、SDS、CAS、CIS、CSS trace。後續 test-code generation 應保留 STS test case ID，並把 executable tests 的 evidence 回寫到對應 test report 或 evidence artifact。

### A.2 Trace Scope

STS 覆蓋 selected `srs` baseline 與目前完整 specification graph。若任一 upstream spec item retired、split、merged 或改寫，相關 test cases 必須 review。

### A.3 Partial Trace and Exceptions

`BA-SCOPE-001` 是 SDS interview 確認的 delivery-scope/process policy，不要求對應 SDS design item；STS 透過本文件整體 scope 與 Boundary 覆蓋 complete product baseline，不為該 policy 建立單獨 test case。

`NFR-MAINT-001`（可追溯需求基線）是 STS interview（`sts-i00-software-issue-assistant-product-baseline`）確認的另一個 documentation-level 例外：它描述的是 SRS 前置 refs、stable trace ID 等規格鏈本身的可追溯性，而不是可觀察的系統執行期行為，因此不建立單獨 test case。此政策的可驗證性由本文件與各 review report 的 trace-ID 交叉檢查滿足，而非由 executable test 滿足。

---

## Appendix B. Authoring and Structural Constraints (Informative)

### B.1 Heading Hierarchy

* Section hierarchy 與 numbering 固定。
* 不新增不必要 heading levels。

### B.2 Mandatory Fields

* 所有 test items 必須宣告 ID。
* 所有 test items 必須包含描述、前置條件、測試動作、預期結果與 trace。
* 不在定義欄位外加入無追溯 test content。

### B.3 Test Item Identification Rules

* Unit Test IDs 使用 `STS-TC-UNIT-*`。
* Integration Test IDs 使用 `STS-TC-INT-*`。
* E2E Test IDs 使用 `STS-TC-E2E-*`。
* ID 必須在同一 layer 內唯一。

---

## Appendix C. Methodology Compatibility Notes (Informative)

本 STS 與 TDD、BDD、ATDD workflow 相容。Given / When / Then 語意透過 structured fields 表達；methodology choice 不改變本文件 authority 或 governance。

---

## Appendix D. Notes

目前 source code、test code、test runner、CI command 與 fixture strategy 尚未存在。這是 specification phase 的預期狀態，不阻塞 STS 完成；後續 implementation 或 test-code generation 必須補上可執行測試與 evidence。
