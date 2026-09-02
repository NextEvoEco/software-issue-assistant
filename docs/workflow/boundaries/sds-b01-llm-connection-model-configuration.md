---
meta:
  type: boundary
  id: "sds-b01-llm-connection-model-configuration"
  target: "sds"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "srs"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "confirmed"
  creation_method: "plan"
  author: human user
  generate: AI Model
  owner_role: "system-designer"
  created: "2026-08-31"
  updated: "2026-08-31"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/specs/sds.md"
  interview: "docs/workflow/interviews/sds-i01-llm-connection-model-configuration.md"
  impact_report: null
  upstream:
    - "docs/specs/srs.md"
    - "docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md"
  source_artifacts: []
  primary: "docs/specs/srs.md"
  related:
    - "docs/specs/sds.md"
    - "docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md"
    - "docs/design/llm_settings.html"
    - "docs/design/zh-tw/llm_settings.html"
relations:
  depends_on:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/srs.md"
    - "docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "SDS-CMP-010"
    - "SDS-FLOW-006"
    - "SDS-FLOW-007"
    - "SDS-INT-005"
    - "SDS-OPS-003"
---

# 邊界：SDS（LLM 連線與模型設定）

> 檔案名稱：`docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md`

## 1. 目的

本邊界控制 `docs/specs/sds.md` 針對 Objective `o01-llm-connection-model-configuration` 的
**修訂**（revision，而非新檔案）：把已 confirmed 的 `docs/specs/srs.md` v0.2.0 中
`srs-b01` 範圍的 LLM 連線與模型設定需求（`FR-LLM-*`、`NFR-LLM-001`、`BA-LLM-001`、
`CON-LLM-001`），轉換成 abstract system design，併入既有的 consolidated SDS baseline。

本邊界與 `sds-b00-software-issue-assistant-product-baseline` 平行、互補：`sds-b00` 控制
Auth/Settings/Files/Search/Feedback 的原始產品設計基線；`sds-b01` 控制本次新增的 LLM 連線與
模型設定設計範圍。兩者共同治理同一份 `docs/specs/sds.md`。與 `srs-b01` 的做法不同，SDS 的
ID 分類（`SDS-DES-*`、`SDS-CMP-*`、`SDS-FLOW-*`、`SDS-INT-*`、`SDS-XCUT-*`、`SDS-ERR-*`、
`SDS-OPS-*`）是結構性分類而非 feature-specific 前綴，因此本邊界的新 Trace ID 延續既有分類的
下一個可用序號，而非另立新前綴。

## 2. 範圍

### 範圍內

* 新增一個 abstract design component，描述 admin-only 全域 LLM provider/model 設定
  （provider family 選擇、generation/embedding model 分離、per-provider model list 管理、
  `.env` secret 讀取、secret 不可於 UI 顯示/編輯）。
* 新增一個 flow，描述 save configuration 與 test connection 的分離操作，以及
  test-connection-state（診斷用、不保存）與 configure-state 的區別。
* 新增一個 flow，描述無有效 LLM configuration 時 LLM-dependent workflows（upload/search 等）
  的 blocked/unblocked 判定與整體阻擋行為。
* 新增一個 operational design item，描述 runtime connection state log 的可觀察性需求。
* 新增一個獨立 interface item，描述 admin configuration adapter（`.env` secret 讀取、
  save/test connection、model list 管理），與既有 `SDS-INT-003`（runtime AI service
  adapter：field extraction、答案生成、embedding、self-evaluation）語意分開，不合併進同一
  item（訪談 `sds-i01` Q1 已確認：兩者生命週期與呼叫時機不同，合併會混淆 admin 設定行為與
  runtime AI 呼叫行為）。
* 對既有 `sds-b00` 擁有的 umbrella design items 做「純增量」延伸，使其涵蓋多 provider
  family 情境，且不刪除或改寫既有描述的既有語意：
  * `SDS-OPS-001`（Deployment & operational design）：延伸「OpenAI API adapter」措辭為
    「可設定的 AI provider adapter（OpenAI/Claude/Ollama）」，與 `srs.md` 中
    `CON-STACK-001`/`CON-LLM-001` 的既有調和保持一致。
  * `SDS-XCUT-001`（Security concern）：延伸涵蓋 LLM provider secret 保護
    （對應 `NFR-LLM-001`）。
* 保留 `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html` 作為 UI
  設計契約引用。

### 範圍外

* 不修改或重寫 `sds-b00` 已核准範圍內的既有 Trace ID 描述本體（僅限上述三個 umbrella item
  的純增量延伸，且延伸幅度不得移除既有語意）。
* 不產生 CAS、CIS、CSS、STS、source code、test code、task decomposition 或 evidence。
* 不定義具體 provider client 實作、API endpoint path、database schema、model list 儲存
  schema 或 runtime connection log schema/保留政策（留給後續 CAS/CIS）。
* 不固定 OpenAI、Claude、Ollama 的精確 model allowlist 內容。
* 不把 role-split SFR/SNFR/SBA artifact 當成隱含上游輸入；requirements baseline 路線固定為
  consolidated `srs`。

## 3. 約束

| 類型                | 約束                                                                                                   |
| ------------------- | ------------------------------------------------------------------------------------------------------ |
| Baseline            | 產生的設計必須併入既有 `docs/specs/sds.md`，不建立新檔案，且以 confirmed `docs/specs/srs.md` v0.2.0 為唯一 requirements baseline。 |
| Trace ID 序號        | 新增 `SDS-CMP-010`、`SDS-FLOW-006`、`SDS-FLOW-007`、`SDS-INT-005`、`SDS-OPS-003`，延續既有分類的下一個可用序號，不建立新前綴。 |
| Interface 分離      | LLM admin configuration adapter 與既有 runtime AI service adapter（`SDS-INT-003`）必須分別以獨立 item 描述，不得合併（訪談 `sds-i01` 確認）。 |
| Abstraction level   | 維持 SDS 既有的 abstraction 邊界：不得包含 programming language、concrete algorithm、endpoint path 或 schema 細節。 |
| Provider            | 設計必須涵蓋 OpenAI、Claude、Ollama 三個 provider family，並與 `CON-LLM-001` 一致。                    |
| Secret              | 設計不得允許任何路徑回傳或顯示 provider secret 明文，對應 `NFR-LLM-001`。                              |
| Extension discipline | 對 `sds-b00` 既有 item 的延伸僅限新增描述文字，不得刪除既有句子或既有 Trace 對應。                     |
| UI                  | 新 design item 適用處必須引用 `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html`。 |

## 4. 輸入

| Artifact                            | 必要用途                                                                          |
| ------------------------------------ | ---------------------------------------------------------------------------------- |
| Objective (`o01`)                   | 定義 outcome、in-scope 能力、成功標準。                                            |
| 已確認 SRS (`docs/specs/srs.md` v0.2.0) | 提供本邊界唯一的 requirements baseline，特別是 `srs-b01` 範圍的 12 個 Trace ID。   |
| `srs-b01` Boundary                  | 提供 SRS 端的範圍界定與約束，作為 SDS 設計轉換的來源依據。                          |
| 既有 SDS (`docs/specs/sds.md`)      | 併入目標；必須保留其既有內容與 Trace ID，只新增/延伸本邊界範圍內容。               |
| `sds-b00` Boundary                  | 參照既有 Trace ID 命名慣例、章節結構與既有 umbrella item 的既有語意邊界。          |
| Design references                   | `docs/design/llm_settings.html`、`docs/design/zh-tw/llm_settings.html`。          |
| Impact report                       | 不適用；目前沒有 impact report。                                                   |

## 5. 預期輸出

| 輸出                        | 路徑                | Trace IDs                                                                              | 驗收條件                                                                                                                                    |
| --------------------------- | ------------------- | ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| 軟體設計規格書（SDS，修訂） | `docs/specs/sds.md` | 新增：`SDS-CMP-010`、`SDS-FLOW-006`、`SDS-FLOW-007`、`SDS-INT-005`、`SDS-OPS-003`；延伸：`SDS-OPS-001`、`SDS-XCUT-001` | SDS 保留既有 `sds-b00` 內容與 Trace ID 不變，新增本 Boundary 列出的所有 Trace ID 並完整追溯到 `srs-b01` 的 12 個 Trace ID，遵循既有 template 結構。 |

## 6. 追溯規則

* 保留 `refs.objective`（`o01`，做為此次修訂的驅動來源；既有 `refs.objective` 主值仍可保留
  `o00` 作為歷史主要 Objective，比照 `srs.md` 的既有處理方式）。
* 保留既有 `docs/specs/sds.md` 內容與 `sds-b00` 範圍內的全部 Trace ID，不得刪除或改寫。
* 每個新增 `SDS-*` item 都必須有明確來源，並追溯到 `srs-b01` 的 `FR-LLM-*`/`NFR-LLM-001`/
  `BA-LLM-001`/`CON-LLM-001`。
* 對既有 umbrella item（`SDS-INT-003`、`SDS-OPS-001`、`SDS-XCUT-001`）的延伸必須是純增量，
  且延伸後仍完整保留其原有 Trace 對應。
* 不得導入 CAS、CIS、CSS、STS、source code、test code、task 或 execution-boundary 內容。
* 若 `srs-b01` 或本 Boundary 上游來源的 Trace ID 有變更，相關 SDS items 必須同步更新。

### 6.1 預期 Trace IDs

* `SDS-CMP-010`：LLM provider/model configuration component（admin-only 全域設定、
  generation/embedding model 分離、per-provider model list 管理）。對應
  `FR-LLM-001`、`FR-LLM-002`、`FR-LLM-003`、`FR-LLM-009`、`CON-LLM-001`。
* `SDS-FLOW-006`：LLM configuration save/test-connection flow（分離操作、
  test-connection-state 為診斷用途、不保存 configure state）。對應
  `FR-LLM-004`、`FR-LLM-005`、`FR-LLM-006`。
* `SDS-FLOW-007`：LLM-dependent workflow blocked/unblocked flow（active provider/model、
  `.env` secret 可讀性、runtime connection state 三者作為判定基礎）。對應
  `FR-LLM-008`、`BA-LLM-001`。
* `SDS-OPS-003`：LLM runtime connection state observability。對應
  `FR-LLM-007`、`NFR-LLM-001`。
* `SDS-INT-005`：LLM admin configuration adapter interface（獨立於既有
  `SDS-INT-003` runtime AI service adapter；涵蓋 provider family 選擇、
  generation/embedding model 分離、`.env` secret 讀取、save/test connection 分離、
  model list 管理）。對應 `FR-LLM-001`、`FR-LLM-002`、`FR-LLM-003`、`FR-LLM-004`、
  `FR-LLM-005`、`FR-LLM-009`、`CON-LLM-001`。
* `SDS-OPS-001`（延伸既有 item）：涵蓋可設定的 AI provider adapter（非僅 OpenAI）。對應
  `CON-LLM-001`。
* `SDS-XCUT-001`（延伸既有 item）：涵蓋 LLM provider secret 保護。對應
  `NFR-LLM-001`、`FR-LLM-004`。

## 7. 未決問題

| #   | 問題                                                                                     | Owner      | 狀態     |
| --- | ------------------------------------------------------------------------------------------ | ---------- | -------- |
| 1   | 無。`srs-b01`/`docs/specs/srs.md` v0.2.0 已 confirmed，沒有阻擋 SDS boundary 規劃的 unknown。 | Human / AI | resolved |

## 8. 確認

**Confirmed by:** user
**Confirmed at:** 2026-08-31

> Signature: Boundary confirmed by human user by directly invoking `/adc-generate sds`
> after reviewing scope, constraints, and expected Trace IDs produced by `/adc-plan sds`
> and clarified by `sds-i01-llm-connection-model-configuration`.

## 9. 變更控制

若 Objective `o01`、`docs/specs/srs.md`/`srs-b01`，或既有 `docs/specs/sds.md`/`sds-b00` 範圍有
影響本 Boundary 的變更，必須將本 Boundary 標記為需要 review。
