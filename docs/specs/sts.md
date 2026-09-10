---
id: sts-software-issue-assistant-product-baseline
document: Software Test Specification
version: 0.3.0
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
    - docs/formulation/objectives/o01-frontend-style-conformance.md
    - docs/workflow/boundaries/srs-b02-frontend-style-conformance.md
    - docs/workflow/boundaries/cas-b02-frontend-style-conformance.md
    - docs/workflow/boundaries/cis-b02-frontend-style-conformance.md
    - docs/workflow/boundaries/css-b02-frontend-style-conformance.md
    - docs/workflow/boundaries/sts-b02-frontend-style-conformance.md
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
    - docs/workflow/interviews/i05-i01-frontend-style-conformance.md
    - docs/workflow/interviews/i06-o01-frontend-style-conformance.md
    - docs/design/components.html
    - docs/design/dark/_dark.css
    - docs/design/personal_settings.html
    - docs/design/ar/login.html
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
  - STS-TC-UNIT-010
  - STS-TC-UNIT-011
  - STS-TC-UNIT-012
  - STS-TC-UNIT-013
  - STS-TC-UNIT-014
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
  - STS-TC-INT-012
  - STS-TC-INT-013
  - STS-TC-INT-014
  - STS-TC-INT-015
  - STS-TC-E2E-001
  - STS-TC-E2E-002
  - STS-TC-E2E-003
  - STS-TC-E2E-004
  - STS-TC-E2E-005
  - STS-TC-E2E-006
  - STS-TC-E2E-007
  - STS-TC-E2E-008
  - STS-TC-E2E-009
  - STS-TC-E2E-010
  - STS-TC-E2E-011
  - STS-TC-E2E-012
  - STS-TC-E2E-013
  - STS-TC-E2E-014
created: 2026-08-27
updated: 2026-09-09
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
| 0.3.0 | 2026-09-09 | AI Model | 依據 `docs/workflow/boundaries/sts-b02-frontend-style-conformance.md` 與已 confirmed 的 SRS v1.0.0（o01）、`cas-b02`/`cis-b02`/`css-b02`，新增 Frontend Style Conformance 測試規格：`STS-TC-UNIT-010`–`014`、`STS-TC-INT-012`–`015`、`STS-TC-E2E-009`–`014`。涵蓋 Token 系統、ThemeManager、LocaleManager、FontLoader、Bootstrap 序列、grep 掃描、16 畫面視覺符合、RTL layout、多語字型與元件狀態。既有 `sts-b00`/`sts-b01` 範圍內容與 Trace ID 保持不變。 |

---

## 1. 簡介

### 1.1 目的

本 STS 定義 Software Issue Assistant 在 implementation 前應具備的 test specification baseline。它把 SRS requirements、SDS design、CAS architecture guardrails、CIS conceptual decisions 與 CSS planned structure 轉換為 unit、integration 與 end-to-end test coverage。

### 1.2 範圍

本 STS 覆蓋 Auth、Settings、Files、Search、Feedback、LLM Provider/Model Configuration、UI state、traceability、retention、adapter boundary 與 planned structure（§3 b00/b01 範圍），以及 Frontend Style Conformance（§3 b02 amendment）：CSS Token 系統、ThemeManager、LocaleManager、FontLoader、Bootstrap 初始化序列、16 個設計畫面的視覺符合、RTL layout（ar 語系）、多語字型（9 語系）、元件狀態、焦點可及性與 grep 合規掃描。它不產生 executable tests，不指定 test framework，不執行測試，也不檢查尚不存在的 source code。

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
* `docs/formulation/objectives/o01-frontend-style-conformance.md`
* `docs/workflow/boundaries/sts-b02-frontend-style-conformance.md`
* `docs/workflow/interviews/i05-i01-frontend-style-conformance.md`
* `docs/workflow/interviews/i06-o01-frontend-style-conformance.md`
* `docs/design/components.html`
* `docs/design/dark/_dark.css`
* `docs/design/personal_settings.html`
* `docs/design/ar/login.html`

### 1.5 文件概覽

第 2 節說明整體測試觀點、範圍、角色、環境假設、約束與依賴。第 3 節定義 unit、integration 與 E2E test cases（b00/b01 範圍：UNIT-001～009、INT-001～011、E2E-001～008；b02 o01 amendment：UNIT-010～014、INT-012～015、E2E-009～014）。Appendix A 說明 traceability policy。Appendix B 說明 authoring constraints。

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
* Frontend Style Conformance（o01 amendment）：CSS Custom Property token 完整性（light/dark）、pre-React sync theme init、`useTheme` hook 持久化與同步、`LocaleManager` dir 映射與 CJK 通知、`loadCJKFont()` 冪等注入、Bootstrap 初始化序列、hex 色彩 grep 掃描（PR-blocking）、邏輯屬性 grep 掃描（PR-blocking）、16 個畫面 light/dark 視覺符合、ar 語系 RTL layout、9 語系多語字型、元件狀態（hover/active/disabled/loading/callout/form validation）、focus-visible 可及性。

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

#### STS-TC-UNIT-010

**標題**
`initTheme()` pre-React sync theme init 規格

**LAYER**
UNIT - 驗證 isolated pre-React theme initialization function behavior。

**描述**
驗證 `initTheme()` 函式在 React root mount 之前能正確同步初始化主題狀態：從 `localStorage["theme"]` 讀取持久化偏好，將結果反映至 `document.documentElement` 的 `data-theme` attribute；在讀取失敗（`localStorage` 不可用或拋出例外）時靜默降級至 `"system"` 模式（不設定 `data-theme`）；在 `"system"` 模式下不設定 `data-theme`，由 CSS `@media (prefers-color-scheme)` 接管。

**GIVEN / 前置條件**
存在 mock `localStorage`（可返回 `"light"` / `"dark"` / `"system"` / 拋出例外 / 返回 `null` 等五種狀態），以及可觀察的 `document.documentElement` attribute 狀態。

**WHEN / 測試動作**
對 `initTheme()` 提供各種 localStorage 狀態，觀察執行後 `document.documentElement.getAttribute("data-theme")` 的值。

**THEN / 預期結果**
`localStorage["theme"] === "light"` → `data-theme="light"` 被設定；
`localStorage["theme"] === "dark"` → `data-theme="dark"` 被設定；
`localStorage["theme"] === "system"` 或 `null` 或例外 → `data-theme` 不被設定；
所有路徑中無未捕獲例外拋出。

**TRACE**
- SRS: `FR-STORE-001`, `FR-STORE-002`
- SDS: `SDS-FLOW-001`, `SDS-FLOW-003`
- CAS: `CAS-FE-CON-003`, `CAS-FE-CON-004`
- CIS: `DC-STYLE-002`, `DC-STYLE-005`
- CSS: `FN-STYLE-001`, `FL-FE-STYLE-002`

---

#### STS-TC-UNIT-011

**標題**
CSS Custom Property token 完整性規格（light + dark）

**LAYER**
UNIT - 驗證 isolated token repository CSS 結構。

**描述**
驗證 `:root` 定義所有 light theme CSS 自定義屬性（包含所有 `--color-*`、`--space-*`、`--radius-*`、`--font-sans`），且 `:root[data-theme="dark"]` 定義所有 `--color-*` token 的 dark 覆寫值（與 `docs/design/dark/_dark.css` 一致），非色彩 token（間距、圓角、字型）在 dark 選擇器中不重複宣告。

**GIVEN / 前置條件**
存在 Token Repository CSS 樣式表（`shared/styles/` 下），可解析 CSS AST 或以 `getComputedStyle` 讀取；存在 `docs/design/components.html` 的 light token 參考值與 `docs/design/dark/_dark.css` 的 dark token 參考值。

**WHEN / 測試動作**
解析 Token Repository CSS，列舉 `:root` 與 `:root[data-theme="dark"]` 的自定義屬性名稱與值，與設計規格比對。

**THEN / 預期結果**
`:root` 包含所有指定 `--color-*`（19 個）、`--space-1`～`--space-8`（8 個）、`--radius-sm/md/lg`（3 個）、`--font-sans`（1 個），值與 `docs/design/components.html` `:root` 一致；
`:root[data-theme="dark"]` 包含所有 19 個 `--color-*` 的 dark 值，與 `docs/design/dark/_dark.css` 一致；
`data-theme="dark"` 下 `--color-bg` 為 `#161826`、`--color-primary` 為 `#9184d9`（代表性驗證）。

**TRACE**
- SRS: `FR-TOKEN-001`, `FR-TOKEN-002`
- SDS: `SDS-DES-001`
- CAS: `CAS-FE-MOD-001`, `CAS-FE-CON-001`
- CIS: `DC-STYLE-001`
- CSS: `FL-FE-STYLE-001`, `PK-FE-STYLE-001`

---

#### STS-TC-UNIT-012

**標題**
System mode dark token via prefers-color-scheme 規格

**LAYER**
UNIT - 驗證 isolated CSS media query 驅動的 system mode behavior。

**描述**
驗證在 `<html>` 上無 `data-theme` attribute 且 `@media (prefers-color-scheme: dark)` 媒體查詢為 true 時，`:root:not([data-theme="light"])` + `@media (prefers-color-scheme: dark)` 的 dark token 覆寫自動生效；在 `data-theme="light"` 存在時，dark media query 不影響 token（light 優先）；在 `data-theme="dark"` 存在時，dark token 生效但不依賴 media query。

**GIVEN / 前置條件**
存在 Token Repository CSS 樣式表；可模擬 `prefers-color-scheme: dark` 媒體查詢（true/false）；可設定或移除 `document.documentElement.dataset.theme`。

**WHEN / 測試動作**
組合三種 `data-theme` 狀態（無 attribute、`"light"`、`"dark"`）× 兩種 `prefers-color-scheme` 值（`light`、`dark`），觀察計算後的 `--color-bg` token 值。

**THEN / 預期結果**
無 `data-theme` + `prefers-color-scheme: dark` → dark token 生效（`--color-bg: #161826`）；
`data-theme="light"` + `prefers-color-scheme: dark` → light token 生效（`--color-bg: #f4f1ec`）；
`data-theme="dark"` + 任意 `prefers-color-scheme` → dark token 生效；
`data-theme` 切換後 token 即時變更，無需頁面重整。

**TRACE**
- SRS: `FR-TOKEN-003`, `FR-TOGGLE-003`
- SDS: `SDS-FLOW-002`, `SDS-FLOW-003`
- CAS: `CAS-FE-CON-003`, `CAS-FE-CON-004`
- CIS: `DC-STYLE-002`
- CSS: `FL-FE-STYLE-001`, `FL-FE-STYLE-002`

---

#### STS-TC-UNIT-013

**標題**
`LocaleManager` locale-to-dir mapping 與 CJK 通知規格

**LAYER**
UNIT - 驗證 isolated locale → dir + CJK font requirement 映射 behavior。

**描述**
驗證 `LocaleManager` 持有正確的 locale → dir / CJK 字型需求靜態 map：`ar` 映射至 `dir="rtl"` 且不需 CJK；`zh-TW`、`zh-CN`、`ja`、`ko` 映射至 `dir="ltr"` 且各需對應 Noto Sans 字型；`en`、`es`、`fr`、`ru` 映射至 `dir="ltr"` 且不需 CJK；語系切換時 `document.documentElement` 的 `dir` attribute 即時更新；CJK 語系觸發 FontLoader 通知介面，非 CJK 語系不觸發。

**GIVEN / 前置條件**
存在 9 個語系（en / zh-TW / zh-CN / ja / ko / ar / es / fr / ru）的 mock locale 輸入；存在可觀察的 `document.documentElement.dir` 狀態與 FontLoader 通知 stub。

**WHEN / 測試動作**
依序將 LocaleManager 設定為每個語系，觀察 `document.documentElement.getAttribute("dir")` 與 FontLoader stub 的呼叫情況。

**THEN / 預期結果**
`ar` → `dir="rtl"`、FontLoader 通知不含 CJK 參數；
`zh-TW` → `dir="ltr"`、FontLoader 收到 `"zh-TW"` 通知；
`zh-CN` → `dir="ltr"`、FontLoader 收到 `"zh-CN"` 通知；
`ja` → `dir="ltr"`、FontLoader 收到 `"ja"` 通知；
`ko` → `dir="ltr"`、FontLoader 收到 `"ko"` 通知；
`en`/`es`/`fr`/`ru` → `dir="ltr"`、FontLoader 不收到 CJK 通知。

**TRACE**
- SRS: `FR-RTL-001`, `FR-FONT-002`, `FR-FONT-003`, `FR-LOCALE-001`
- SDS: `SDS-DES-003`, `SDS-XCUT-003`
- CAS: `CAS-FE-MOD-003`, `CAS-FE-CON-002`, `CAS-FE-INT-003`
- CIS: `DC-STYLE-003`
- CSS: `CL-STYLE-002`, `FL-FE-STYLE-003`

---

#### STS-TC-UNIT-014

**標題**
`loadCJKFont()` 冪等 CDN link injection 規格

**LAYER**
UNIT - 驗證 isolated CJK CDN link injection 冪等性 behavior。

**描述**
驗證 `loadCJKFont(locale)` 為各 CJK 語系（`"zh-TW"` / `"zh-CN"` / `"ja"` / `"ko"`）正確注入指向 Google Fonts CDN 的 `<link rel="stylesheet">` 元素至 `<head>`；連續兩次以相同語系呼叫不重複注入（冪等保護）；不同語系的 CDN URL 各自獨立（zh-TW 取 Noto Sans TC、zh-CN 取 Noto Sans SC 等）；注入後 DOM 中 `<link>` 的 `href` 包含正確的 Google Fonts 域名（`fonts.googleapis.com`）。

**GIVEN / 前置條件**
存在可觀察的 `document.head` DOM；FontLoader module 或等效 function 可被單獨呼叫；無預存的 CJK CDN `<link>` 元素。

**WHEN / 測試動作**
對 `loadCJKFont("zh-TW")` 呼叫兩次；對 `loadCJKFont("ja")` 呼叫一次；對 `loadCJKFont("en")` 呼叫（或等效非 CJK 路徑）。

**THEN / 預期結果**
`zh-TW` 兩次呼叫後 `<head>` 中僅存在一個 Noto Sans TC 的 CDN `<link>`；
`ja` 呼叫後存在 Noto Sans JP 的 CDN `<link>`；
非 CJK 呼叫不注入任何 `<link>`；
所有注入的 `<link>` href 包含 `fonts.googleapis.com`（符合 NFR-CSP-001）。

**TRACE**
- SRS: `FR-FONT-002`, `NFR-CSP-001`
- SDS: `SDS-OPS-001`, `SDS-OPS-002`
- CAS: `CAS-FE-MOD-004`, `CAS-FE-CON-005`
- CIS: `DC-STYLE-004`
- CSS: `FN-STYLE-002`, `CL-STYLE-003`, `FL-FE-STYLE-004`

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

#### STS-TC-INT-012

**標題**
Frontend Style Bootstrap 初始化序列 integration 規格

**LAYER**
INTEGRATION - 驗證 Token Repository → ThemeManager → React mount → LocaleManager → FontLoader 的完整初始化序列互動。

**描述**
驗證前端樣式系統的四模組初始化序列能正確整合：Token Repository CSS 在 React 掛載前可用（`<head>` 中有效的 CSS token bundle）；`initTheme()` 在 React root mount 之前完成 `data-theme` 設定（或 system mode 下留空），使首次渲染無主題閃爍；React mount 後 `LocaleManager` 更新 `dir` attribute；FontLoader 在 CJK 語系下非同步注入 CDN `<link>`，且注入發生在 LocaleManager 通知之後。

**GIVEN / 前置條件**
存在 Token Repository CSS bundle（包含 `:root` light token + `:root[data-theme="dark"]` dark token）；存在可觀察的 `document.documentElement` attribute 狀態；存在 mock `localStorage`（預設語系為 `zh-TW`、主題為 `"dark"`）；React 應用可在受控環境掛載；FontLoader stub 可記錄呼叫時序。

**WHEN / 測試動作**
模擬完整頁面載入序列：載入 Token CSS → 執行 `initTheme()` → 掛載 React root → 初始化 LocaleManager（`zh-TW`） → FontLoader 被通知。

**THEN / 預期結果**
React 首次渲染前：`data-theme="dark"` 已在 `<html>` 上；`--color-bg` 計算值為 `#161826`（dark token）；
React 掛載後：`<html dir="ltr">` 已設定（zh-TW）；
FontLoader 注入發生在 LocaleManager 初始化之後，`<head>` 中存在 Noto Sans TC CDN link；
整個序列中無例外拋出。

**TRACE**
- SRS: `FR-TOKEN-001`, `FR-TOKEN-002`, `FR-STORE-001`, `FR-RTL-001`
- SDS: `SDS-FLOW-001`, `SDS-FLOW-003`, `SDS-FLOW-004`
- CAS: `CAS-FE-MOD-001`, `CAS-FE-MOD-002`, `CAS-FE-MOD-003`, `CAS-FE-MOD-004`, `CAS-FE-CON-006`
- CIS: `DC-STYLE-005`
- CSS: `FL-FE-STYLE-001`, `FL-FE-STYLE-002`, `FL-FE-STYLE-003`, `FL-FE-STYLE-004`, `FN-STYLE-001`

---

#### STS-TC-INT-013

**標題**
`useTheme` hook localStorage 持久化與 data-theme 同步 integration 規格

**LAYER**
INTEGRATION - 驗證 useTheme hook、localStorage 邊界與 document.documentElement 的完整整合。

**描述**
驗證 `useTheme` hook 能讀取初始主題狀態（來自 localStorage）、正確切換三種模式（light / dark / system），並確保每次切換都同步更新 `document.documentElement.setAttribute("data-theme", ...)` 或移除 attribute（system mode），同時寫入 `localStorage["theme"]`；在 localStorage 拋出例外時靜默降級至 system mode；在 system mode 下訂閱 `prefers-color-scheme` 媒體查詢變化事件。

**GIVEN / 前置條件**
存在可觀察的 `document.documentElement` attribute 狀態與 `localStorage` mock（可切換成功/拋出例外）；React testing environment 可掛載 `useTheme` hook；mock `matchMedia`（可模擬 `prefers-color-scheme`）。

**WHEN / 測試動作**
呼叫 useTheme 的主題更新介面，依序設定 `"light"` → `"dark"` → `"system"`；模擬 localStorage 拋出例外後重試；模擬 system mode 下 `prefers-color-scheme` 由 light 切換至 dark。

**THEN / 預期結果**
`"light"` → `data-theme="light"` 設定 + `localStorage["theme"] === "light"`；
`"dark"` → `data-theme="dark"` 設定 + `localStorage["theme"] === "dark"`；
`"system"` → `data-theme` attribute 不存在（或動態跟隨 media query）+ `localStorage["theme"] === "system"`；
localStorage 例外 → `data-theme` 不存在、hook 不拋出例外；
system mode 下 `prefers-color-scheme` 切換 → `data-theme` 即時更新（或 CSS media query 接管，hook 不需手動設定）。

**TRACE**
- SRS: `FR-TOGGLE-001`, `FR-TOGGLE-002`, `FR-TOGGLE-003`, `FR-STORE-001`, `FR-STORE-002`
- SDS: `SDS-INT-002`, `SDS-FLOW-002`
- CAS: `CAS-FE-MOD-002`, `CAS-FE-CON-003`, `CAS-FE-CON-004`, `CAS-FE-CON-006`
- CIS: `DC-STYLE-002`
- CSS: `CL-STYLE-001`, `FL-FE-STYLE-002`

---

#### STS-TC-INT-014

**標題**
hex 色彩 grep 掃描 — PR-blocking 零命中驗收規格

**LAYER**
INTEGRATION - 驗證 frontend/src/ CSS 輸出符合 CON-CSS-001 / NFR-MAINT-001 的無硬編碼色彩約束。

**描述**
驗證在完整的 `frontend/src/` 目錄（含 CSS Modules、global stylesheets、inline styles）下，執行下列 grep 掃描後零命中：（1）hex 色彩值（`#[0-9a-fA-F]{3,8}` 正規表達式）；（2）`rgba?(` 函數呼叫（非透過 `var()` 包裝的具體色值）；（3）`hsla?(` 函數呼叫。例外允許：`transparent`、`currentColor`、`inherit`。此驗收條件屬於 PR-blocking：合規掃描不通過，相關 PR 不得合入。

**GIVEN / 前置條件**
`frontend/src/` 目錄包含實作完成的樣式檔案；Token Repository CSS 已定義所有 `--color-*` token；所有元件 CSS 改用 `var(--color-*)` 引用色彩。

**WHEN / 測試動作**
執行 `grep -rE "#[0-9a-fA-F]{3,8}" frontend/src/`；執行 `grep -rE "rgba?\(" frontend/src/`；執行 `grep -rE "hsla?\(" frontend/src/`，排除合法例外。

**THEN / 預期結果**
所有三條 grep 指令均零命中（不含合法例外）；PR review 過程中此掃描可自動執行並在有命中時阻斷合入。

**TRACE**
- SRS: `CON-CSS-001`, `NFR-MAINT-001`
- SDS: `SDS-XCUT-001`
- CAS: `CAS-FE-ASSURE-001`
- CIS: `DC-STYLE-001`, `DC-STYLE-006`
- CSS: `FL-FE-STYLE-001`, `PK-FE-STYLE-001`

---

#### STS-TC-INT-015

**標題**
邏輯屬性 grep 掃描 — PR-blocking 零命中驗收規格

**LAYER**
INTEGRATION - 驗證 frontend/src/ CSS 輸出符合 CON-LOGIC-001 / NFR-MAINT-002 的無方向性水平屬性約束。

**描述**
驗證在完整的 `frontend/src/` 目錄下，執行 grep 掃描後零命中：`padding-left`、`padding-right`、`margin-left`、`margin-right`、`border-left`、`border-right` 等方向性水平 CSS 屬性（不含 `border-left-radius` 等已被 `border-radius` 或 `border-start-start-radius` 等邏輯屬性替代的情況）。RTL 相關佈局中亦不使用定位用的 `left:` / `right:` 屬性。此驗收條件屬於 PR-blocking。

**GIVEN / 前置條件**
`frontend/src/` 目錄包含實作完成的樣式檔案；所有水平間距、邊框改用 CSS 邏輯屬性（`padding-inline-*`、`margin-inline-*`、`border-inline-*`）。

**WHEN / 測試動作**
執行 `grep -rE "\b(padding|margin|border)-(left|right)\s*:" frontend/src/`；執行 `grep -rE "\bleft\s*:|\bright\s*:" frontend/src/`（排除 `border-left-radius`、`border-right-radius` 等非方向性例外），或由 code review 人工核查定位用 `left:` / `right:` 屬性。

**THEN / 預期結果**
grep 指令零命中（方向性水平屬性）；ar 語系 RTL layout 由 `dir="rtl"` + 邏輯屬性自動產生，無需額外 RTL 覆寫規則；PR review 中此掃描自動執行並在有命中時阻斷合入。

**TRACE**
- SRS: `CON-LOGIC-001`, `NFR-MAINT-002`, `FR-RTL-001`, `FR-RTL-002`
- SDS: `SDS-XCUT-003`
- CAS: `CAS-FE-ASSURE-001`, `CAS-FE-CON-002`
- CIS: `DC-STYLE-006`
- CSS: `FL-FE-STYLE-001`, `CL-STYLE-002`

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

#### STS-TC-E2E-009

**標題**
Theme toggle 與跨頁面重整主題持久化 workflow

**LAYER**
E2E - 驗證 Personal Settings 主題切換與 localStorage 持久化完整使用者流程。

**描述**
驗證使用者可在 Personal Settings 的 Theme segmented control 選擇 Light / Dark / System，整個 SPA 即時反映新主題；重整頁面後主題持續保持；在 System 模式下主題跟隨 `prefers-color-scheme`；`localStorage["theme"]` 在切換後可觀察到對應值。

**GIVEN / 前置條件**
存在 authenticated user；Personal Settings 畫面（`docs/design/personal_settings.html`）可存取；SPA 主題系統（Token Repository CSS + ThemeManager）已初始化。

**WHEN / 測試動作**
進入 Personal Settings → 選擇 Dark → 觀察即時主題切換 → 重整頁面 → 觀察 Dark 主題保持 → 返回 Personal Settings → 選擇 System → 模擬 OS 深色偏好 → 觀察主題跟隨變化。

**THEN / 預期結果**
選擇 Dark 後：全頁面色彩立即切換為 Nocturne DS token；`<html data-theme="dark">` 可觀察；重整後 Dark 主題仍保持；`localStorage.getItem("theme")` 返回 `"dark"`；選擇 System + OS 深色偏好 → dark token 套用；選擇 System + OS 淺色偏好 → light token 套用；整個切換過程無 FOIT 或 FOUT。

**TRACE**
- SRS: `FR-TOGGLE-001`, `FR-TOGGLE-002`, `FR-TOGGLE-003`, `FR-STORE-001`, `FR-STORE-002`, `FR-DARK-002`
- SDS: `SDS-COMP-002`, `SDS-FLOW-002`, `SDS-FLOW-003`
- CAS: `CAS-FE-MOD-002`, `CAS-FE-CON-003`, `CAS-FE-CON-004`, `CAS-FE-CON-006`
- CIS: `DC-STYLE-002`
- CSS: `CL-STYLE-001`, `FL-FE-STYLE-002`

---

#### STS-TC-E2E-010

**標題**
Light theme 16 個畫面視覺符合 workflow（桌面 viewport + 4 響應式斷點）

**LAYER**
E2E - 驗證 light theme 視覺合規完整 workflow。

**描述**
驗證 16 個畫面（Auth 4、App 5、Admin 4、User 1、Reference 1、Index 1）在 light theme 下，於 1280px 桌面 viewport 及 1040px / 820px / 720px / 520px 四個響應式斷點的視覺呈現，與對應的 `docs/design/*.html` 設計規格一致（色彩、字型、間距、元件外觀）；body 無水平捲軸；寬度超出的內容在自身容器內捲動。設計契約（`docs/design/`）為唯一真實來源，與現有前端實作不一致時以設計為準。

**GIVEN / 前置條件**
SPA 在 light theme 下可存取所有 16 個畫面（需有效 authenticated session）；Token Repository CSS 的 light token 已載入；`docs/design/*.html` 各頁面可供對照。

**WHEN / 測試動作**
在 1280px viewport 下逐一瀏覽 16 個畫面，對照 `docs/design/` 設計頁面目視確認色彩、字型、間距、元件外觀；在 1040 / 820 / 720 / 520px 各斷點重複確認 layout 結構符合設計 `@media` 規則。

**THEN / 預期結果**
16 個畫面在 1280px 下，色彩（背景 `#f4f1ec`、主色 `#4a6fa5` 等）、字型（DM Sans，基準 14px）、間距（0.7× density）、元件外觀與 `docs/design/*.html` 目視一致；4 個響應式斷點下 layout 結構符合設計 `@media` 規則；body 無水平捲軸；table 等寬內容在容器內捲動；無任何硬編碼 hex 色值出現在計算樣式中。

**TRACE**
- SRS: `FR-LIGHT-001`, `FR-LIGHT-002`, `FR-TOKEN-001`, `CON-DESIGN-001`, `BA-CONTRACT-001`
- SDS: `SDS-DES-001`, `SDS-DES-002`, `SDS-DES-004`
- CAS: `CAS-FE-MOD-001`, `CAS-FE-INT-001`
- CIS: `DC-STYLE-001`, `DC-STYLE-006`
- CSS: `FL-FE-STYLE-001`, `PK-FE-STYLE-001`

---

#### STS-TC-E2E-011

**標題**
Dark theme 16 個畫面視覺符合 workflow（Nocturne DS）

**LAYER**
E2E - 驗證 dark theme 視覺合規完整 workflow。

**描述**
驗證同 16 個畫面在 dark theme 啟用下（`data-theme="dark"`），視覺呈現與 `docs/design/dark/` 下對應設計頁面一致，色彩使用 Nocturne DS token 值（背景 `#161826`、主色 `#9184d9` 等）；間距、字型、元件結構與 light theme 相同（僅色彩 token 替換）；主題切換（light ↔ dark）為即時生效，無 FOIT。

**GIVEN / 前置條件**
SPA 主題已切換至 Dark（`data-theme="dark"` 可觀察於 `<html>`）；Token Repository CSS 的 dark token 已覆寫生效；16 個畫面皆可存取；`docs/design/dark/*.html` 各頁面可供對照。

**WHEN / 測試動作**
在 `data-theme="dark"` 條件下逐一瀏覽 16 個畫面，對照 `docs/design/dark/` 設計頁面目視確認 Nocturne DS 色彩；在 light / dark 間切換，觀察即時更新與 FOIT 情況。

**THEN / 預期結果**
16 個畫面在 dark theme 下，背景色、文字色、邊框色、surface、card 均使用 Nocturne DS token 值；與 `docs/design/dark/` 目視一致；切換主題後色彩即時更新，文字始終可見（無 FOIT）；間距、字型、元件結構與 light theme 版本相同。

**TRACE**
- SRS: `FR-DARK-001`, `FR-DARK-002`, `FR-TOKEN-002`, `CON-DESIGN-001`, `BA-CONTRACT-001`
- SDS: `SDS-DES-001`, `SDS-DES-002`
- CAS: `CAS-FE-MOD-001`, `CAS-FE-INT-001`
- CIS: `DC-STYLE-001`, `DC-STYLE-006`
- CSS: `FL-FE-STYLE-001`, `PK-FE-STYLE-001`

---

#### STS-TC-E2E-012

**標題**
ar 語系 RTL layout 16 個畫面視覺符合 workflow（light + dark）

**LAYER**
E2E - 驗證 ar 語系 RTL 雙向 layout 完整 workflow。

**描述**
驗證切換至 `ar` 語系後，`<html dir="rtl">` 可觀察；16 個畫面在 light + dark 兩主題下，版面配置與 `docs/design/ar/` 及 `docs/design/dark/ar/` 對應設計頁面一致（側邊欄位置鏡像、表格欄位順序、icon 方向、導覽結構）；切換回非 ar 語系後 `dir` 恢復 `"ltr"`；RTL 行為由 `dir="rtl"` + CSS 邏輯屬性自動產生，無需額外覆寫規則。

**GIVEN / 前置條件**
SPA 語系切換功能可用；`ar` 語系資源（翻譯字串）已載入；`docs/design/ar/*.html` 及 `docs/design/dark/ar/*.html` 各頁面可供對照；全域 CSS 使用邏輯屬性（CON-LOGIC-001 已實作）。

**WHEN / 測試動作**
切換語系為 `ar` → 確認 `<html dir="rtl">` → 逐一瀏覽 16 個畫面（light theme），對照 `docs/design/ar/` → 切換至 dark theme，對照 `docs/design/dark/ar/` → 切換回 `en` 語系，確認 `dir` 恢復。

**THEN / 預期結果**
`ar` 語系：`document.documentElement.getAttribute("dir") === "rtl"` 可觀察；
側邊欄、topline、workspace 等主要佈局元素的水平位置與 `docs/design/ar/` 一致（鏡像）；
表格欄位順序、返回箭頭方向等 RTL 視覺細節正確；
Light + dark 兩主題均符合對應設計頁面；
切換回 `en` 後 `dir === "ltr"` 可觀察。

**TRACE**
- SRS: `FR-RTL-001`, `FR-RTL-002`, `FR-LOCALE-001`, `CON-LOGIC-001`, `CON-DESIGN-001`
- SDS: `SDS-DES-003`, `SDS-XCUT-003`
- CAS: `CAS-FE-MOD-003`, `CAS-FE-CON-002`
- CIS: `DC-STYLE-003`, `DC-STYLE-006`
- CSS: `CL-STYLE-002`, `FL-FE-STYLE-003`

---

#### STS-TC-E2E-013

**標題**
9 語系多語字型與 CJK CDN 載入 workflow

**LAYER**
E2E - 驗證所有 9 語系的字型正確呈現與 CDN 載入完整 workflow。

**描述**
驗證 en 語系使用 DM Sans（self-hosted，無外部 CDN 請求）；zh-TW / zh-CN / ja / ko 各語系觸發對應的 Noto Sans Google Fonts CDN 請求（僅在語系啟動時）且無重複請求；ar 語系阿拉伯文字元以系統字型呈現，無字型 404 請求；es / fr / ru 語系拉丁 / Cyrillic 字元正確顯示；9 語系在 light + dark 兩主題下均無缺字（tofu 方塊）。DM Sans 在正常網路條件下首次渲染前即可用（無 FOUT）；CSP 不阻擋 `fonts.googleapis.com` 與 `fonts.gstatic.com` 的請求。

**GIVEN / 前置條件**
SPA 語系切換功能可用；DM Sans 已納入 self-hosted bundle；Noto Sans 各語系 CDN 端點可達；CSP 已在 `font-src` 放行 Google Fonts 域名；各語系包含足夠的測試文字（含 CJK 字元、阿拉伯文字元、Cyrillic 字元）。

**WHEN / 測試動作**
依序切換至 9 個語系，監測網路請求；在 CJK 語系下觀察 Noto Sans CDN `<link>` 注入情況；重複切換至同一 CJK 語系，觀察是否重複請求；在 ar 語系觀察字型請求情況；在 light + dark 兩主題下觀察各語系文字呈現。

**THEN / 預期結果**
en：主要文字以 DM Sans 呈現，無 Google Fonts DM Sans 請求；
zh-TW → Noto Sans TC CDN 請求出現（僅一次）；zh-CN → Noto Sans SC；ja → Noto Sans JP；ko → Noto Sans KR；
ar：無字型 CDN 請求，阿拉伯文字元正確顯示（系統字型）；
es / fr / ru：字元正確顯示，無缺字；
CSP console 無字型阻擋錯誤；Noto Sans CDN 請求回應 200；
9 語系在 light + dark 兩主題下均無 tofu 方塊。

**TRACE**
- SRS: `FR-FONT-001`, `FR-FONT-002`, `FR-FONT-003`, `FR-LOCALE-001`, `NFR-PERF-001`, `NFR-CSP-001`
- SDS: `SDS-OPS-001`, `SDS-OPS-002`
- CAS: `CAS-FE-MOD-004`, `CAS-FE-CON-005`, `CAS-FE-INT-004`
- CIS: `DC-STYLE-004`
- CSS: `CL-STYLE-003`, `FN-STYLE-002`, `FL-FE-STYLE-004`

---

#### STS-TC-E2E-014

**標題**
元件狀態與 focus-visible 鍵盤可及性 workflow

**LAYER**
E2E - 驗證互動元件狀態與焦點可及性完整 workflow。

**描述**
驗證所有互動元件（按鈕、連結、輸入框、選取控制項）的 `:hover`、`:active`（pressed）、`[disabled]`、`:focus-visible` 視覺狀態符合 `docs/design/components.html` 設計規格；skeleton 與 spinner loading 狀態、error / success / warning callout 狀態、表單驗證錯誤狀態在 light + dark 兩主題下均正確呈現；所有互動元素在鍵盤 Tab 導覽時顯示可見焦點環（`outline: 2px solid var(--color-primary); outline-offset: 2px`，light theme 主色 `#4a6fa5`、dark theme 主色 `#9184d9`）；無元件全域套用 `outline: none` 而未提供 `:focus-visible` 替代。

**GIVEN / 前置條件**
SPA 在 light + dark 兩主題下可存取元件展示頁或含豐富元件的功能畫面；`docs/design/components.html` 可供對照；鍵盤操作可用（Tab 鍵導覽測試）。

**WHEN / 測試動作**
在 light theme 下，對按鈕 hover / click / focus / disabled 等狀態逐一觸發並觀察；顯示 skeleton、spinner、error callout、success callout、warning callout 狀態；觸發表單驗證錯誤；使用 Tab 鍵逐一導覽互動元素；切換至 dark theme，重複上述觀察。

**THEN / 預期結果**
Hover：按鈕背景色符合 `docs/design/components.html` 設計；
Active/pressed：視覺反饋符合設計規格；
Disabled：opacity 降低或使用 muted 色彩，游標 `not-allowed`；
`:focus-visible`：所有互動元素顯示 2px solid `--color-primary` 焦點環（light: `#4a6fa5`、dark: `#9184d9`）；
Skeleton：動畫色彩使用 design token；Spinner：尺寸與動畫符合規格；
Error callout：使用 `--color-danger` 與 `--color-danger-soft`；Success：`--color-success`；Warning：`--color-warning`；
表單驗證錯誤：輸入框邊框 `--color-danger`，錯誤訊息顯示於下方；
Light + dark 兩主題下上述狀態均正確呈現。

**TRACE**
- SRS: `FR-COMP-001`, `FR-COMP-002`, `FR-COMP-003`, `FR-COMP-004`, `NFR-A11Y-001`
- SDS: `SDS-COMP-005`, `SDS-COMP-006`, `SDS-XCUT-002`, `SDS-XCUT-004`
- CAS: `CAS-FE-CON-007`, `CAS-FE-ASSURE-001`
- CIS: `DC-STYLE-006`
- CSS: `PK-FE-STYLE-001`, `FL-FE-STYLE-001`

---

## Appendix A. Traceability Policy (Informative)

### A.1 Trace Enablement

每個 `STS-TC-*` item 都包含 SRS、SDS、CAS、CIS、CSS trace。後續 test-code generation 應保留 STS test case ID，並把 executable tests 的 evidence 回寫到對應 test report 或 evidence artifact。

### A.2 Trace Scope

STS 覆蓋 selected `srs` baseline 與目前完整 specification graph（含 o00 b00/b01 範圍與 o01 b02 amendment）。若任一 upstream spec item retired、split、merged 或改寫，相關 test cases 必須 review。o01 amendment 的 STS-TC-UNIT-010～014、STS-TC-INT-012～015、STS-TC-E2E-009～014 追溯至 SRS v1.0.0（o01）、CAS v0.3.0 §7 與 CSS v0.3.0 §4。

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
