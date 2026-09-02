---
meta:
  type: boundary
  id: "cis-b01-llm-connection-model-configuration"
  target: "cis"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "confirmed"
  creation_method: "plan"
  author: human user
  generate: AI Model
  owner_role: "implementation-analyst"
  created: "2026-08-31"
  updated: "2026-08-31"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/specs/cis.md"
  interview: "docs/workflow/interviews/cis-i01-llm-connection-model-configuration.md"
  impact_report: null
  upstream:
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md"
  source_artifacts: []
  primary: "docs/specs/sds.md"
  related:
    - "docs/specs/srs.md"
    - "docs/workflow/boundaries/cis-b00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/sds-i01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/cas-i01-llm-connection-model-configuration.md"
relations:
  depends_on:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/sds.md"
    - "docs/specs/cas.md"
    - "docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "DC-LLM-001"
    - "DC-LLM-002"
    - "DC-LLM-003"
---

# 邊界：CIS（LLM 連線與模型設定）

> 檔案名稱：`docs/workflow/boundaries/cis-b01-llm-connection-model-configuration.md`

## 1. 目的

本邊界控制 `docs/specs/cis.md` 針對 Objective `o01-llm-connection-model-configuration` 的
**修訂**（revision，而非新檔案）：把已 confirmed 的 `sds-b01`（`docs/specs/sds.md` v0.2.0）
與 `cas-b01`（`docs/specs/cas.md` v0.2.0）的 LLM 連線與模型設定 abstract design/architecture
guardrails，轉換成 conceptual implementation guidance，併入既有的 consolidated CIS baseline。

本邊界與 `cis-b00-software-issue-assistant-product-baseline` 平行、互補：`cis-b00` 控制原始
產品基線的 conceptual implementation guidance；`cis-b01` 控制本次新增的 LLM 連線與模型設定
guidance 範圍。兩者共同治理同一份 `docs/specs/cis.md`。CIS 的 change-impact 來源是
`sds-b01`/`cas-b01` 兩個上游 Boundary 各自變更的 Trace ID。

## 2. 範圍

### 範圍內

* 新增一組 conceptual implementation guidance，說明如何在 `CAS-MOD-008`/`CAS-INT-005` 架構
  護欄內實作 `SDS-CMP-010`/`SDS-INT-005` 描述的 admin-only LLM provider/model configuration
  abstract design（provider family 選擇、generation/embedding model 分離、model list 管理、
  `.env` secret 讀取）。
* 新增一組 conceptual implementation guidance，說明 `SDS-FLOW-006`（save/test-connection 分離）
  與 `SDS-FLOW-007`/`CAS-CON-007`（LLM-dependent workflow blocking，橫跨 file ingestion 與
  consultation module 共用）如何被概念性實作。
* 新增一組 conceptual implementation guidance，說明 `SDS-OPS-003`（LLM runtime connection
  state 可觀察性）如何被概念性實作。
* 對既有 `cis-b00` 擁有、且已引用本次變更之上游 Trace ID 的 guidance items 做「純增量」延伸，
  補上多 provider / LLM 設定情境的概念性說明，不刪除或改寫既有描述：
  * `DC-FOUND-002`（self-hosted local-first infrastructure adapter interpretation）：已引用
    `SDS-OPS-001` 與 `CAS-INT-002`，兩者皆因 `sds-b01`/`cas-b01` 延伸為多 provider adapter。
  * `DC-AUTH-001`（identity/session/protected access）：已引用 `SDS-XCUT-001`（security
    concern），該 concern 因 `sds-b01` 延伸納入 LLM provider secret 保護。
  * `DC-OPS-001`（operational observability）：已引用 `CAS-ASSURE-001`，該 criteria 因
    `sds-b01`/`cas-b01` 延伸納入 LLM adapter 隔離與 blocking 邏輯可驗證性。

  訪談 `cis-i01` 已確認：`DC-SEARCH-002`（retrieval/answer assembly）與 `DC-FEEDBACK-001`
  （feedback/AI self-evaluation）雖然也引用 `CAS-INT-002`，但該項變更僅是 trace 層次的
  `CON-LLM-001`/`CAS-INT-005` 分工註記，對 retrieval/feedback 的實際 conceptual guidance
  無影響，因此**略過不延伸**，避免無意義的文字變動。

### 範圍外

* 不修改或重寫 `cis-b00` 已核准範圍內的既有 Trace ID 描述本體（僅限上述五個 guidance item
  的純增量延伸，且延伸幅度不得移除既有語意）。
* 不產生 SRS、SDS、CAS、CSS、STS、source code、tests、task decomposition 或 evidence。
* 不定義 algorithm、control flow、package/class/function/file structure。
* 不重新定義 `srs-b01`/`sds-b01`/`cas-b01` 的既有內容；只解釋如何在其範圍內實作。
* 依照 `sds-i01`/`cas-i01` 已確認的分離決策，LLM admin configuration adapter guidance
  （`DC-LLM-001`）與既有 runtime AI adapter guidance（`DC-SEARCH-002`/`DC-FEEDBACK-001` 所
  引用的 `CAS-INT-002`/`SDS-INT-003`）保持分開，不合併成單一 guidance item。
* Blocking guidance（`DC-LLM-002` 涵蓋部分）維持獨立，不折疊進 `DC-FILE-001`（upload
  lifecycle）或 `DC-SEARCH-001`（consultation），比照 SDS/CAS 層已確認的獨立決策。

## 3. 約束

| 類型         | 約束                                                                                          |
| ------------ | ----------------------------------------------------------------------------------------------- |
| Dependency   | CIS 依賴 `SDS + CAS`（含 `sds-b01`/`cas-b01`），不依賴 CSS、STS、source code 或 test code。     |
| Scope        | 新 guidance items 必須保持 conceptual implementation guidance，不落到 algorithm 或 file 結構。 |
| Traceability | 每個新 `DC-*` item 必須 trace 到 `sds-b01`/`cas-b01` 列出的 SDS/CAS Trace ID。                  |
| Baseline     | 保留 selected `srs` requirements baseline route，不混用 role-split artifacts。                 |
| Interface 分離 | `DC-LLM-001`（LLM admin configuration guidance）與既有引用 `CAS-INT-002`/`SDS-INT-003` 的 guidance items 保持分開，比照 `sds-i01`/`cas-i01` 已確認的介面分離決策。 |
| Extension discipline | 對 `cis-b00` 既有 item 的延伸僅限新增描述文字，不得刪除既有句子或既有 Trace 對應。       |

## 4. 輸入

| Artifact                       | 必要用途                                                                                     |
| -------------------------------- | ------------------------------------------------------------------------------------------------ |
| Objective (`o01`)               | 保留 end-to-end traceability 與 LLM 連線/模型設定範圍。                                        |
| SDS（`sds-b01` 範圍）           | 定義 CIS 要解釋與套用的 abstract design：`SDS-CMP-010`、`SDS-FLOW-006`、`SDS-FLOW-007`、`SDS-INT-005`、`SDS-OPS-003`，以及延伸的 `SDS-OPS-001`/`SDS-XCUT-001`。 |
| CAS（`cas-b01` 範圍）           | 定義 CIS 必須遵守的 coding architecture constraints：`CAS-MOD-008`、`CAS-CON-006`、`CAS-CON-007`、`CAS-INT-005`，以及延伸的 `CAS-ARCH-001`/`CAS-INT-002`/`CAS-ASSURE-001`。 |
| `sds-i01`/`cas-i01` interviews  | 提供 interface 分離、blocking 獨立性等已確認決策的 related clarification context。            |
| 既有 CIS (`docs/specs/cis.md`) | 併入目標；必須保留其既有內容與 Trace ID，只新增/延伸本邊界範圍內容。                          |
| Impact report                   | 不適用；目前沒有 impact report。                                                              |

## 5. 預期輸出

| 輸出                                        | 路徑                | Trace IDs                                                            | 驗收條件                                                                                                                              |
| -------------------------------------------- | ------------------- | ----------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Conceptual Implementation Specification（修訂）| `docs/specs/cis.md` | 新增：`DC-LLM-001`、`DC-LLM-002`、`DC-LLM-003`；延伸：`DC-FOUND-002`、`DC-AUTH-001`、`DC-OPS-001` | CIS 保留既有 `cis-b00` 內容與 Trace ID 不變，新增本 Boundary 列出的所有 Trace ID 並完整追溯到 `sds-b01`/`cas-b01`，遵循既有 template 結構。 |

## 6. 追溯規則

* 保留 `refs.objective`（`o00` 為 CIS 主要歷史 Objective，`o01` 透過本 Boundary 額外記錄，
  比照 `sds.md`/`cas.md` 的既有處理方式）。
* 保留既有 `docs/specs/cis.md` 內容與 `cis-b00` 範圍內的全部 Trace ID，不得刪除或改寫。
* 每個新增 `DC-*` item 必須同時包含 SDS 與 CAS trace（可附帶 SRS trace awareness）。
* 對既有 guidance item（`DC-FOUND-002`、`DC-AUTH-001`、`DC-OPS-001`）的延伸必須是純增量，
  且延伸後仍完整保留其原有 Trace 對應。`DC-SEARCH-002`、`DC-FEEDBACK-001` 依訪談 `cis-i01`
  確認略過不延伸。
* 不得產生沒有 Trace ID 的 conceptual decision。
* 不得導入 SRS、SDS、CAS 的既有內容重寫、CSS、STS、source code、test code、task 或
  execution-boundary 內容。
* 若 `sds-b01`、`cas-b01` 或本 Boundary 上游來源有變更，相關 CIS items 必須同步更新。

### 6.1 預期 Trace IDs

* `DC-LLM-001`：LLM provider/model configuration 的概念實作（admin-only 設定讀寫、
  provider family 選擇、generation/embedding model 分離、model list 管理）。追溯
  `SDS-CMP-010`、`SDS-INT-005`、`CAS-MOD-008`、`CAS-INT-005`。
  SRS awareness: `FR-LLM-001`、`FR-LLM-002`、`FR-LLM-003`、`FR-LLM-004`、`FR-LLM-009`。
* `DC-LLM-002`：save/test-connection 分離與 LLM-dependent workflow blocking 的概念實作
  （blocked/unblocked 判定基礎橫跨 file ingestion 與 consultation module 共用）。追溯
  `SDS-FLOW-006`、`SDS-FLOW-007`、`CAS-CON-007`。
  SRS awareness: `FR-LLM-005`、`FR-LLM-006`、`FR-LLM-008`、`BA-LLM-001`。
* `DC-LLM-003`：LLM runtime connection state 可觀察性的概念實作（與 test connection 診斷
  結果分開）。追溯 `SDS-OPS-003`、`CAS-ASSURE-001`（延伸部分）。
  SRS awareness: `FR-LLM-007`、`NFR-LLM-001`。
* `DC-FOUND-002`（延伸既有 item）：infrastructure adapter 措辭從單一 OpenAI 擴為可設定的
  multi-provider adapter，追溯延伸後的 `SDS-OPS-001`、`CAS-INT-002`（含 `CON-LLM-001`）。
* `DC-AUTH-001`（延伸既有 item）：security concern 涵蓋範圍納入 LLM provider secret
  保護，追溯延伸後的 `SDS-XCUT-001`（含 `NFR-LLM-001`）。
* `DC-OPS-001`（延伸既有 item）：observability 涵蓋範圍納入 LLM runtime connection state
  log，追溯延伸後的 `CAS-ASSURE-001`。
* `DC-SEARCH-002`、`DC-FEEDBACK-001`：依訪談 `cis-i01` 確認**不延伸**——它們引用的
  `CAS-INT-002` 變更僅是 trace 層次的 `CON-LLM-001`/`CAS-INT-005` 分工註記，對 retrieval/
  feedback 的實際 conceptual guidance 無影響。

## 7. 未決問題

| #   | 問題                                                                                                     | Owner      | 狀態     |
| --- | ------------------------------------------------------------------------------------------------------------ | ---------- | -------- |
| 1   | 無。已確認的 `sds-b01`/`cas-b01` 沒有阻擋 CIS boundary 規劃的 unknown。                                       | Human / AI | resolved |

## 8. 確認

**Confirmed by:** user
**Confirmed at:** 2026-08-31

> Signature: Boundary confirmed by human user (explicit "confirmed" reply after reviewing the
> boundary's scope and expected Trace IDs) prior to `/adc-generate cis`. Scope, constraints,
> and expected Trace IDs produced by `/adc-plan cis` and clarified by
> `cis-i01-llm-connection-model-configuration` (DC-LLM-002 stays merged; DC-SEARCH-002/
> DC-FEEDBACK-001 skipped).

## 9. 變更控制

若 Objective `o01`、`docs/specs/sds.md`/`sds-b01`、`docs/specs/cas.md`/`cas-b01`，或既有
`docs/specs/cis.md`/`cis-b00` 範圍有影響本 Boundary 的變更，必須將本 Boundary 標記為需要
review。
