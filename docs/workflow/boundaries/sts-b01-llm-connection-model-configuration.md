---
meta:
  type: boundary
  id: "sts-b01-llm-connection-model-configuration"
  target: "sts"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "srs"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "confirmed"
  creation_method: "plan"
  author: human user
  generate: AI Model
  owner_role: "test-analyst"
  created: "2026-08-31"
  updated: "2026-08-31"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/specs/sts.md"
  requirements_baseline: "docs/specs/srs.md"
  interview: "docs/workflow/interviews/sts-i01-llm-connection-model-configuration.md"
  impact_report: null
  upstream:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/css-b01-llm-connection-model-configuration.md"
  source_artifacts: []
  primary: "docs/specs/srs.md"
  related:
    - "docs/workflow/boundaries/sts-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/sds-i01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/cas-i01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/cis-i01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/css-i01-llm-connection-model-configuration.md"
    - "docs/design/llm_settings.html"
    - "docs/design/zh-tw/llm_settings.html"
relations:
  depends_on:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/specs/css.md"
    - "docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/css-b01-llm-connection-model-configuration.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "STS-TC-UNIT-007"
    - "STS-TC-UNIT-008"
    - "STS-TC-UNIT-009"
    - "STS-TC-INT-009"
    - "STS-TC-INT-010"
    - "STS-TC-INT-011"
    - "STS-TC-E2E-007"
    - "STS-TC-E2E-008"
---

# 邊界：STS（LLM 連線與模型設定）

> 檔案名稱：`docs/workflow/boundaries/sts-b01-llm-connection-model-configuration.md`

## 1. 目的

本邊界控制 `docs/specs/sts.md` 針對 Objective `o01-llm-connection-model-configuration` 的
**修訂**（revision，而非新檔案）：把已 confirmed 的 `srs-b01`/`sds-b01`/`cas-b01`/`cis-b01`/
`css-b01`（LLM 連線與模型設定的完整 specification graph）轉換為 unit、integration 與 E2E
test specifications，併入既有的 consolidated STS baseline。

本邊界與 `sts-b00-software-issue-assistant-product-baseline` 平行、互補：`sts-b00` 覆蓋原始
產品基線；`sts-b01` 覆蓋本次新增的 LLM 連線與模型設定測試範圍。兩者共同治理同一份
`docs/specs/sts.md`。requirements baseline 路線固定為 consolidated `srs`（與既有 `sts-b00`
一致），change-impact 來源是 `srs-b01`/`sds-b01`/`cas-b01`/`cis-b01`/`css-b01` 五個上游
Boundary 各自變更的 Trace ID。

## 2. 範圍

### 範圍內

* 新增 3 個 unit test specifications，涵蓋 LLM provider/model configuration 狀態模型
  （provider family、generation/embedding model 分離、model list）、save/test-connection
  分離、secret 保護的 isolation-level 行為，以及 `CL-LLM-002`（LLMConnectionMonitor）
  runtime connection state 記錄的 isolation-level 行為（訪談 `sts-i01` 確認：與既有「每個
  CSS class 至少一個 unit test」慣例保持一致）。
* 新增 3 個 integration test specifications，涵蓋 LLM admin configuration adapter
  整合（save/test-connection、admin 授權）、LLM-dependent workflow blocking（upload/search
  在無有效設定時整體 blocked，恢復後 unblocked）與 runtime connection state
  可觀察性（與 test connection 診斷結果分開）。
* 新增 2 個 E2E test specifications，涵蓋 admin LLM settings 完整操作流程（引用
  `docs/design/llm_settings.html`）與使用者端 blocked workflow 體驗（無有效 LLM 設定時
  upload/search 顯示 blocked 狀態與原因）。
* 對既有 `sts-b00` 擁有、且其測試描述明確提及「OpenAI API」而受多 provider 擴充影響的
  test case 做「純增量」延伸：
  * `STS-TC-INT-007`（自主託管、local-first infrastructure boundary integration）：描述
    明確提及「OpenAI API adapter」，需泛化為可設定的多 provider adapter，並新增
    `CON-LLM-001` trace。

### 範圍外

* 不修改或重寫 `sts-b00` 已核准範圍內的既有 Trace ID 描述本體（僅限 `STS-TC-INT-007` 的
  純增量延伸，且延伸幅度不得移除既有語意）。
* 不產生 source code、test code、fixture files、automation scripts、implementation tasks
  或 evidence。
* 不選擇 test framework、runner、CI command 或 concrete tooling。
* 不檢查尚不存在的 source code。
* 不重新定義 `srs-b01`/`sds-b01`/`cas-b01`/`cis-b01`/`css-b01` 的既有內容。
* 依照既有已確認的分離決策（`sds-i01`/`cas-i01`/`cis-i01`），LLM admin configuration 相關
  test case 與既有引用 runtime AI adapter 的 test case（`STS-TC-UNIT-006`、
  `STS-TC-INT-004`、`STS-TC-INT-005`、`STS-TC-E2E-005`、`STS-TC-E2E-006`，其引用的
  `CAS-INT-002` 僅為 trace 層次延伸）保持分開，不合併、不延伸這些既有 items（沿用 CIS/CSS
  審查階段已建立的「trace-only、無功能性影響則略過」判斷原則）。

## 3. 約束

| 類型             | 約束                                                                                                |
| ---------------- | ----------------------------------------------------------------------------------------------------- |
| Dependency       | 新 test case 必須依賴 `srs-b01 + sds-b01 + cas-b01 + cis-b01 + css-b01` 完整 specification graph。   |
| Baseline         | Requirements baseline 必須是 `docs/specs/srs.md`（consolidated `srs`），不得混用 role-split。       |
| Scope            | 新 test case 定義 test specification，不定義 executable tests。                                     |
| Traceability     | 每個新 `STS-TC-*` item 必須 trace 到 SRS、SDS、CAS、CIS、CSS 中至少一個適用的 `*-LLM-*` 或新 ID。   |
| Design reference | Admin LLM settings 相關 test case 必須引用 `docs/design/llm_settings.html`。                        |
| Extension discipline | 對 `sts-b00` 既有 item 的延伸僅限新增描述文字，不得刪除既有句子或既有 Trace 對應。               |
| Repository state | 目前 source code 與 test code 尚未存在；測試環境與工具選型留給後續 implementation/testing work。   |

## 4. 輸入

| Artifact                        | 必要用途                                                                                          |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Objective (`o01`)                 | 驗證 LLM 連線與模型設定 scope 與 success criteria coverage。                                        |
| SRS（`srs-b01` 範圍）             | 提供 `FR-LLM-001`–`009`、`NFR-LLM-001`、`BA-LLM-001`、`CON-LLM-001` 需求 trace。                    |
| SDS（`sds-b01` 範圍）             | 提供 `SDS-CMP-010`、`SDS-FLOW-006`、`SDS-FLOW-007`、`SDS-INT-005`、`SDS-OPS-003` 抽象設計 trace。   |
| CAS（`cas-b01` 範圍）             | 提供 `CAS-MOD-008`、`CAS-CON-006`、`CAS-CON-007`、`CAS-INT-005` 架構護欄 trace。                    |
| CIS（`cis-b01` 範圍）             | 提供 `DC-LLM-001`、`DC-LLM-002`、`DC-LLM-003` 概念實作 trace。                                      |
| CSS（`css-b01` 範圍）             | 提供 `CL-LLM-001`、`CL-LLM-002`、`FN-LLM-001`、`FN-LLM-002` 結構 trace。                            |
| Design references                 | `docs/design/llm_settings.html`、`docs/design/zh-tw/llm_settings.html`。                            |
| 既有 STS (`docs/specs/sts.md`)   | 併入目標；必須保留其既有內容與 Trace ID，只新增/延伸本邊界範圍內容。                                |
| Impact report                     | 不適用；目前沒有 impact report。                                                                    |

## 5. 預期輸出

| 輸出                        | 路徑                | Trace IDs                                                                                                              | 驗收條件                                                                                                                              |
| --------------------------- | ------------------- | -------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Software Test Specification（修訂） | `docs/specs/sts.md` | 新增：`STS-TC-UNIT-007`、`STS-TC-UNIT-008`、`STS-TC-UNIT-009`、`STS-TC-INT-009`、`STS-TC-INT-010`、`STS-TC-INT-011`、`STS-TC-E2E-007`、`STS-TC-E2E-008`；延伸：`STS-TC-INT-007` | STS 保留既有 `sts-b00` 內容與 Trace ID 不變，新增本 Boundary 列出的所有 Trace ID 並完整追溯到五個 `*-b01` Boundary，遵循既有 template 結構。 |

## 6. 追溯規則

* 保留 `refs.objective`（`o00` 為 STS 主要歷史 Objective，`o01` 透過本 Boundary 額外記錄，
  比照 `sds.md`/`cas.md`/`cis.md`/`css.md` 的既有處理方式）。
* 保留既有 `docs/specs/sts.md` 內容與 `sts-b00` 範圍內的全部 Trace ID，不得刪除或改寫。
* 每個新增 `STS-TC-*` item 必須包含 SRS、SDS、CAS、CIS、CSS 五層 trace（比照既有 test case
  的完整度）。
* 對 `STS-TC-INT-007` 的延伸必須是純增量，且延伸後仍完整保留其原有 Trace 對應。
* 不得產生沒有 Trace ID 的 test item。
* 不得導入 source code、test code、task 或 execution-boundary 內容。
* 若五個 `*-b01` Boundary 或本 Boundary 上游來源有變更，相關 STS items 必須同步更新。

### 6.1 預期 Trace IDs

* `STS-TC-UNIT-007`：LLM provider/model configuration 狀態模型規格（provider family 選擇、
  generation/embedding model 分離、model list 四種來源）。追溯 `FR-LLM-001`、`FR-LLM-002`、
  `FR-LLM-003`、`FR-LLM-009`；`SDS-CMP-010`；`CAS-MOD-008`；`DC-LLM-001`；`CL-LLM-001`。
* `STS-TC-UNIT-008`：Save/test-connection 分離與 secret 保護規格（save 不受連線成敗影響、
  test connection 為診斷用途、secret 不回傳明文）。追溯 `FR-LLM-004`、`FR-LLM-005`、
  `FR-LLM-006`、`NFR-LLM-001`；`SDS-FLOW-006`；`CAS-INT-005`、`CAS-CON-006`；`DC-LLM-002`；
  `CL-LLM-001`、`FN-LLM-001`、`FN-LLM-002`。
* `STS-TC-UNIT-009`：`CL-LLM-002`（LLMConnectionMonitor）runtime connection state 記錄的
  isolation-level 規格（不同連線結果如何被正確記錄、不回傳 secret 明文、與 test connection
  診斷結果分開）。追溯 `FR-LLM-007`、`NFR-LLM-001`；`SDS-OPS-003`；`CAS-ASSURE-001`；
  `DC-LLM-003`；`CL-LLM-002`。
* `STS-TC-INT-009`：LLM admin configuration adapter 整合規格（admin-only 授權、設定讀寫、
  save/test-connection 分離操作經 adapter boundary 整合）。追溯 `FR-LLM-001`、`FR-LLM-004`、
  `FR-LLM-005`；`SDS-INT-005`；`CAS-INT-005`、`CAS-CON-006`；`DC-LLM-001`、`DC-LLM-002`；
  `CL-LLM-001`、`PK-BE-003`、`PK-BE-004`。
* `STS-TC-INT-010`：LLM-dependent workflow blocking 整合規格（無有效 LLM 設定時 upload/
  search 整體 blocked；恢復有效設定後 unblocked）。追溯 `FR-LLM-008`、`BA-LLM-001`；
  `SDS-FLOW-007`；`CAS-CON-007`；`DC-LLM-002`；`CL-LLM-001`。
* `STS-TC-INT-011`：Runtime connection state 可觀察性整合規格（實際 runtime AI 呼叫的連線
  結果與 test connection 診斷結果分開記錄）。追溯 `FR-LLM-007`、`NFR-LLM-001`；
  `SDS-OPS-003`；`CAS-ASSURE-001`；`DC-LLM-003`；`CL-LLM-002`。
* `STS-TC-E2E-007`：Admin LLM settings 完整操作 workflow（provider/model 選擇、save、test
  connection、model list 管理），引用 `docs/design/llm_settings.html`。追溯
  `FR-LLM-001`–`FR-LLM-006`、`FR-LLM-009`；`SDS-CMP-010`、`SDS-FLOW-006`；`CAS-MOD-008`；
  `DC-LLM-001`、`DC-LLM-002`；`PK-FE-002`、`CL-LLM-001`。
* `STS-TC-E2E-008`：使用者端 blocked workflow 體驗（無有效 LLM 設定時 upload/search 顯示
  blocked 狀態與原因；恢復後可重新使用）。追溯 `FR-LLM-008`、`BA-LLM-001`；
  `SDS-FLOW-007`；`CAS-CON-007`；`DC-LLM-002`；`PK-FE-002`。
* `STS-TC-INT-007`（延伸既有 item）：描述泛化為可設定的多 provider adapter，追溯延伸後的
  `CON-STACK-001`、新增 `CON-LLM-001`；`SDS-OPS-001`；`CAS-ARCH-001`；`DC-FOUND-002`；
  `PK-BE-004`、`FL-BE-004`。

## 7. 未決問題

| #   | 問題                                                                                     | Owner      | 狀態     |
| --- | ------------------------------------------------------------------------------------------ | ---------- | -------- |
| 1   | 無。已確認的 `srs-b01`/`sds-b01`/`cas-b01`/`cis-b01`/`css-b01` 沒有阻擋 STS boundary 規劃的 unknown。 | Human / AI | resolved |

## 8. 確認

**Confirmed by:** user
**Confirmed at:** 2026-08-31

> Signature: Boundary confirmed by human user by directly invoking `/adc-generate sts`
> after reviewing scope, constraints, and expected Trace IDs produced by `/adc-plan sts`
> and clarified by `sts-i01-llm-connection-model-configuration` (added `STS-TC-UNIT-009`).

## 9. 變更控制

若 Objective `o01`、任一 `srs-b01`/`sds-b01`/`cas-b01`/`cis-b01`/`css-b01`，或既有
`docs/specs/sts.md`/`sts-b00` 範圍有影響本 Boundary 的變更，必須將本 Boundary 標記為需要
review。
