---
meta:
  type: boundary
  id: "css-b01-llm-connection-model-configuration"
  target: "css"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "confirmed"
  creation_method: "plan"
  author: human user
  generate: AI Model
  owner_role: "structure-designer"
  created: "2026-08-31"
  updated: "2026-08-31"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/specs/css.md"
  interview: "docs/workflow/interviews/css-i01-llm-connection-model-configuration.md"
  impact_report: null
  upstream:
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md"
  source_artifacts: []
  primary: "docs/specs/cis.md"
  related:
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/workflow/boundaries/css-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/cas-i01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/cis-i01-llm-connection-model-configuration.md"
relations:
  depends_on:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/cas.md"
    - "docs/specs/cis.md"
    - "docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "CL-LLM-001"
    - "CL-LLM-002"
    - "FN-LLM-001"
    - "FN-LLM-002"
---

# 邊界：CSS（LLM 連線與模型設定）

> 檔案名稱：`docs/workflow/boundaries/css-b01-llm-connection-model-configuration.md`

## 1. 目的

本邊界控制 `docs/specs/css.md` 針對 Objective `o01-llm-connection-model-configuration` 的
**修訂**（revision，而非新檔案）：把已 confirmed 的 `cas-b01`（`docs/specs/cas.md` v0.2.0）
與 `cis-b01`（`docs/specs/cis.md` v0.2.0）的 LLM 連線與模型設定架構護欄與概念實作指引，轉換
成 planned code structure blueprint，併入既有的 consolidated CSS baseline。

本邊界與 `css-b00-software-issue-assistant-product-baseline` 平行、互補：`css-b00` 控制原始
產品基線的 structure blueprint；`css-b01` 控制本次新增的 LLM 連線與模型設定 structure 範圍。
兩者共同治理同一份 `docs/specs/css.md`。CSS 的 change-impact 來源是 `cas-b01`/`cis-b01` 兩個
上游 Boundary 各自變更的 Trace ID。

> **注意**：既有 `docs/specs/css.md`（v0.1.1）目前仍使用 `frontend/`/`backend/` 平行 source
> root 慣例（未套用先前 session 曾規劃、但因外部 git reset 而遺失的 `src/frontend/`/
> `src/backend/` 統一 root 決策）。本邊界比照 `css-b00` 既有的 `frontend/`/`backend/` 慣例，
> 不在本次修訂中重新引入 `src/` 重構；如需恢復該決策，應另外處理，不與本次 LLM 功能修訂
> 混合。

## 2. 範圍

### 範圍內

* 新增 planned class/function structural elements，說明如何在 `PK-BE-003`/`PK-BE-004` 既有
  package 範圍內，為 `CAS-MOD-008`（LLM 設定 module）、`CAS-INT-005`（admin configuration
  adapter）建立對應的 class 與 public function shape，包括 save configuration 與 test
  connection 的分離操作（`DC-LLM-002`）。訪談 `css-i01` 已確認：LLM 設定 class 拆分為
  `CL-LLM-001`（LLMConfigurationService：設定讀寫、save/test-connection）與 `CL-LLM-002`
  （LLMConnectionMonitor：runtime connection state 觀察），不合併為單一 class，因為
  「設定變更」與「唯讀觀察」是兩種不同的責任邊界。
* 對既有 `css-b00` 擁有、且已引用本次變更之上游 Trace ID、且內容確實受多 provider 擴充影響
  的 structural items 做「純增量」延伸：
  * `PK-BE-004`/`FL-BE-004`（backend adapter/persistence package/path）：內容明確提及
    「OpenAI API」，需泛化為可設定的多 provider adapter，並納入新的 admin configuration
    adapter（`CAS-INT-005`、`CAS-CON-006`）。
  * `PK-BE-003`/`FL-BE-003`（backend service package/path）：需納入 LLM 設定 service
    boundary（`CAS-MOD-008`、`DC-LLM-001`、`DC-LLM-002`）。
  * `FL-BE-002`（backend domain root）：已引用 `CAS-ASSURE-001`（延伸），需納入 LLM 設定與
    runtime connection state 的 domain record 存在性（`DC-LLM-003`）。
  * `PK-FE-002`/`FL-FE-002`（frontend feature package/path）：既有 `admin/` substructure
    已可承載 LLM settings 畫面，只需新增 trace 引用（`DC-LLM-001`），不需新增 substructure。

### 範圍外

* 不修改或重寫 `css-b00` 已核准範圍內的既有 Trace ID 描述本體（僅限上述五個 structural
  item 的純增量延伸，且延伸幅度不得移除既有語意）。
* 不產生 STS、source code、tests、task decomposition 或 evidence。
* 不定義 function body、algorithm、control flow 或 concrete database/vector schema 細節。
* 不重寫 SRS、SDS、CAS、CIS 的既有內容；只把 `cas-b01`/`cis-b01` 轉換成 structure blueprint。
* 不在本次修訂中處理 `frontend/`/`backend/` 到 `src/frontend/`/`src/backend/` 的 source
  root 重構（見上方注意事項）。
* 依照 `cas-i01`/`cis-i01` 已確認的分離決策，LLM admin configuration 的 class/function
  （`CL-LLM-001` 等）與既有 runtime AI adapter 相關 structural items（`CL-SEARCH-001`、
  `FN-SEARCH-001`、`CL-FEEDBACK-001`、`FN-FEEDBACK-001`，其引用的 `CAS-INT-002` 僅為
  trace 層次延伸）保持分開，不合併、不延伸這些既有 items。
* 不新增獨立的頂層 package（`PK-BE-005` 等）——訪談 `css-i01` 已確認 LLM 設定 class/
  function 納入既有 `PK-BE-003`/`PK-BE-004` package 範圍內，不建立新 package。

## 3. 約束

| 類型         | 約束                                                                                             |
| ------------ | ---------------------------------------------------------------------------------------------------- |
| Dependency   | CSS 依賴 `CAS + CIS`（含 `cas-b01`/`cis-b01`），不依賴 STS、source code 或 test code。             |
| Behavior     | 新 structural items 不得定義 algorithm、control flow 或 concrete schema 細節。                     |
| Traceability | 每個新 structural item 必須 trace 到 `cas-b01`/`cis-b01` 列出的 CAS/CIS Trace ID。                 |
| Structure    | 沿用既有 `frontend/`/`backend/` source root 慣例，不在本次修訂中變更 root 結構。                    |
| Interface 分離 | LLM admin configuration 相關 class/function 與既有引用 `CAS-INT-002`/`DC-SEARCH-002`/`DC-FEEDBACK-001` 的 structural items 保持分開，比照 `cas-i01`/`cis-i01` 已確認的介面分離決策。 |
| Extension discipline | 對 `css-b00` 既有 item 的延伸僅限新增描述文字，不得刪除既有句子或既有 Trace 對應。            |

## 4. 輸入

| Artifact                       | 必要用途                                                                                     |
| -------------------------------- | ------------------------------------------------------------------------------------------------ |
| Objective (`o01`)               | 保留 end-to-end traceability 與 LLM 連線/模型設定範圍。                                        |
| CAS（`cas-b01` 範圍）           | 定義 CSS 必須遵守的架構護欄：`CAS-MOD-008`、`CAS-CON-006`、`CAS-CON-007`、`CAS-INT-005`，以及延伸的 `CAS-ARCH-001`/`CAS-INT-002`/`CAS-ASSURE-001`。 |
| CIS（`cis-b01` 範圍）           | 定義 CSS 要落實的概念實作指引：`DC-LLM-001`、`DC-LLM-002`、`DC-LLM-003`，以及延伸的 `DC-FOUND-002`/`DC-AUTH-001`/`DC-OPS-001`。 |
| `cas-i01`/`cis-i01` interviews  | 提供 interface 分離、guidance 合併等已確認決策的 related clarification context。               |
| 既有 CSS (`docs/specs/css.md`) | 併入目標；必須保留其既有內容與 Trace ID，只新增/延伸本邊界範圍內容。                            |
| Impact report                   | 不適用；目前沒有 impact report。                                                                |

## 5. 預期輸出

| 輸出                                    | 路徑                | Trace IDs                                                                    | 驗收條件                                                                                                                              |
| ---------------------------------------- | ------------------- | ----------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Coding Structure Specification（修訂）  | `docs/specs/css.md` | 新增：`CL-LLM-001`、`CL-LLM-002`、`FN-LLM-001`、`FN-LLM-002`；延伸：`PK-BE-003`、`PK-BE-004`、`PK-FE-002`、`FL-BE-002`、`FL-BE-003`、`FL-BE-004`、`FL-FE-002` | CSS 保留既有 `css-b00` 內容與 Trace ID 不變，新增本 Boundary 列出的所有 Trace ID 並完整追溯到 `cas-b01`/`cis-b01`，遵循既有 template 結構。 |

## 6. 追溯規則

* 保留 `refs.objective`（`o00` 為 CSS 主要歷史 Objective，`o01` 透過本 Boundary 額外記錄，
  比照 `sds.md`/`cas.md`/`cis.md` 的既有處理方式）。
* 保留既有 `docs/specs/css.md` 內容與 `css-b00` 範圍內的全部 Trace ID，不得刪除或改寫。
* 每個新增 `CL-*`/`FN-*` item 必須同時包含 CAS 與 CIS trace。
* 對既有 structural item 的延伸必須是純增量，且延伸後仍完整保留其原有 Trace 對應。
* 不得產生沒有 Trace ID 的 structural item。
* 不得導入 SRS、SDS、CAS、CIS 的既有內容重寫、STS、source code、test code、task 或
  execution-boundary 內容。
* 若 `cas-b01`、`cis-b01` 或本 Boundary 上游來源有變更，相關 CSS items 必須同步更新。

### 6.1 預期 Trace IDs

* `CL-LLM-001`：LLMConfigurationService。代表 admin-only LLM provider/model configuration
  的設定讀寫與 save/test-connection 分離操作 structural boundary，涵蓋 provider family
  選擇、generation/embedding model 分離、model list 管理。追溯 `CAS-MOD-008`、
  `CAS-INT-005`、`CAS-CON-006`、`CAS-CON-007`；CIS `DC-LLM-001`、`DC-LLM-002`。
* `CL-LLM-002`：LLMConnectionMonitor。代表 runtime connection state 唯讀觀察的 structural
  boundary，與 `CL-LLM-001` 的設定變更責任分開（訪談 `css-i01` 確認）。追溯
  `CAS-ASSURE-001`；CIS `DC-LLM-003`。
* `FN-LLM-001`：`save_llm_configuration`——public service operation shape，儲存 provider/
  model 設定，不受連線成敗影響。屬於 `CL-LLM-001`。追溯 `CAS-MOD-008`、`CAS-INT-005`；
  CIS `DC-LLM-001`、`DC-LLM-002`。
* `FN-LLM-002`：`test_llm_connection`——public service operation shape，對目前輸入或已
  儲存設定執行診斷性連線測試，結果不落為 configure state。屬於 `CL-LLM-001`。追溯
  `CAS-INT-005`、`CAS-CON-007`；CIS `DC-LLM-002`。
* `PK-BE-003`（延伸既有 item）：backend service package 納入 LLM 設定 service boundary。
  追溯延伸後的 `CAS-MOD-008`；CIS `DC-LLM-001`、`DC-LLM-002`。
* `PK-BE-004`（延伸既有 item）：backend adapter/persistence package 措辭從單一 OpenAI
  API 擴為可設定的 multi-provider adapter，並納入 admin configuration adapter。追溯延伸後
  的 `CAS-INT-005`、`CAS-CON-006`；CIS `DC-LLM-001`、`DC-FOUND-002`。
* `PK-FE-002`（延伸既有 item）：既有 `admin/` feature substructure 納入 LLM settings 畫面
  引用。追溯延伸後的 CIS `DC-LLM-001`。
* `FL-BE-002`（延伸既有 item）：backend domain root 納入 LLM 設定與 runtime connection
  state 的 domain record。追溯延伸後的 `CAS-MOD-008`、`CAS-ASSURE-001`；CIS `DC-LLM-003`。
* `FL-BE-003`（延伸既有 item）：同 `PK-BE-003` 的延伸內容。
* `FL-BE-004`（延伸既有 item）：同 `PK-BE-004` 的延伸內容。
* `FL-FE-002`（延伸既有 item）：同 `PK-FE-002` 的延伸內容。

## 7. 未決問題

| #   | 問題                                                                                                                                          | Owner      | 狀態     |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------ | ---------- | -------- |
| 1   | `CL-LLM-001` 是否應拆分為多個 class。訪談 `css-i01` 已確認：拆分為 `CL-LLM-001`（LLMConfigurationService）與 `CL-LLM-002`（LLMConnectionMonitor）。 | Human / AI | resolved |
| 2   | LLM 設定 structure 是否應納入既有 `PK-BE-003`/`PK-BE-004` package，或需要獨立新 package。訪談 `css-i01` 已確認：納入既有 package，不建立新 package。 | Human / AI | resolved |

## 8. 確認

**Confirmed by:** user
**Confirmed at:** 2026-08-31

> Signature: Boundary confirmed by human user (explicit "confirmed" reply after reviewing the
> boundary's scope and expected Trace IDs) prior to `/adc-generate css`. Scope, constraints,
> and expected Trace IDs produced by `/adc-plan css` and clarified by
> `css-i01-llm-connection-model-configuration` (CL-LLM-001/CL-LLM-002 split; no new package).

## 9. 變更控制

若 Objective `o01`、`docs/specs/cas.md`/`cas-b01`、`docs/specs/cis.md`/`cis-b01`，或既有
`docs/specs/css.md`/`css-b00` 範圍有影響本 Boundary 的變更，必須將本 Boundary 標記為需要
review。
