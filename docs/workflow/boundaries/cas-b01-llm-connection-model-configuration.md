---
meta:
  type: boundary
  id: "cas-b01-llm-connection-model-configuration"
  target: "cas"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "not_applicable"
  phase: "specification"
  status: "confirmed"
  creation_method: "plan"
  author: human user
  generate: AI Model
  owner_role: "coding-architect"
  created: "2026-08-31"
  updated: "2026-08-31"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/specs/cas.md"
  interview: "docs/workflow/interviews/cas-i01-llm-connection-model-configuration.md"
  impact_report: null
  upstream:
    - "docs/specs/cas.md"
  source_artifacts: []
  primary: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  related:
    - "docs/workflow/boundaries/cas-b00-software-issue-assistant-product-baseline.md"
    - "docs/specs/srs.md"
    - "docs/specs/sds.md"
    - "docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md"
    - "docs/workflow/boundaries/sds-b01-llm-connection-model-configuration.md"
relations:
  depends_on:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/cas.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "CAS-MOD-008"
    - "CAS-CON-006"
    - "CAS-CON-007"
    - "CAS-INT-005"
---

# 邊界：CAS（LLM 連線與模型設定）

> 檔案名稱：`docs/workflow/boundaries/cas-b01-llm-connection-model-configuration.md`

## 1. 目的

本邊界控制 `docs/specs/cas.md` 針對 Objective `o01-llm-connection-model-configuration` 的
**修訂**（revision，而非新檔案）：把 `o01` 已確認的 LLM 連線與模型設定技術方向，轉換成
coding architecture constraints、logical module boundary 與 integration contract，併入既有
的 consolidated CAS baseline。

本邊界與 `cas-b00-software-issue-assistant-product-baseline` 平行、互補：`cas-b00` 控制原始
產品基線的 architecture guardrails；`cas-b01` 控制本次新增的 LLM 連線與模型設定 architecture
範圍。兩者共同治理同一份 `docs/specs/cas.md`。CAS 沒有上游 specification Boundary，其
change-impact 來源是 Objective `o01` 本身；`docs/specs/srs.md`/`docs/specs/sds.md`
（含 `srs-b01`/`sds-b01`）僅作為 related context，不作為隱含依賴。

## 2. 範圍

### 範圍內

* 新增一個 logical module boundary，描述 admin-only LLM provider/model configuration module
  （provider family 選擇、generation/embedding model 分離、model list 管理、與既有
  identity/account/audit module 及既有 consultation/file-ingestion module 的依賴方向）。
* 新增一個 architectural constraint，描述 multi-provider LLM adapter 架構（OpenAI、Claude、
  Ollama 三個初始 provider families 可設定、secret 保存於 `.env`、任何讀取路徑不得回傳
  secret 明文）。
* 新增一個 architectural constraint，描述 LLM-dependent workflow blocking 的架構級判定基礎
  （active provider/model、secret 可讀性、runtime connection state），以及此判定邏輯如何
  橫跨既有 file-ingestion module 與 consultation module 被共用，而非各自實作。
* 新增一個 interface architecture item，描述 LLM admin configuration adapter contract
  （讀取/保存設定、save 與 test connection 分離操作），與既有 `CAS-INT-002`（runtime AI
  adapter contract：extraction、clarification、answer generation、embedding、
  self-evaluation）分開，比照 `sds-b01`/`sds-i01` 已確認的 `SDS-INT-005` 與 `SDS-INT-003`
  分離模式。
* 對既有 `cas-b00` 擁有的 umbrella architecture items 做「純增量」延伸，使其涵蓋多 provider
  family 情境，且不刪除或改寫既有描述的既有語意：
  * `CAS-ARCH-001`（Context overview）：延伸「OpenAI API adapter」措辭為「可設定的 AI
    provider adapter（OpenAI/Claude/Ollama）」。
  * `CAS-INT-002`（AI adapter contract）：延伸 Objective 註記與 TRACE，納入
    `CON-LLM-001`，但維持其原有 runtime-call-only 範圍（不納入 admin 設定行為）。
  * `CAS-ASSURE-001`（Architecture verification criteria）：延伸驗證範圍，納入 LLM admin
    configuration adapter 與 runtime AI adapter 的隔離檢查，以及 blocking 邏輯的可驗證性。

### 範圍外

* 不修改或重寫 `cas-b00` 已核准範圍內的既有 Trace ID 描述本體（僅限上述三個 umbrella item
  的純增量延伸，且延伸幅度不得移除既有語意）。
* 不產生 SRS、SDS、CIS、CSS、STS、source code、tests、task decomposition 或 evidence。
* 不定義具體 package/class/function/file structure、endpoint path、database schema 或
  model list 儲存 schema（留給後續 CIS/CSS）。
* 不固定 OpenAI、Claude、Ollama 的精確 model allowlist 內容或 provider client 實作。
* 不把 `docs/specs/srs.md`/`docs/specs/sds.md` 當成隱含 generation dependency；僅作為
  related context 保留 trace awareness。

## 3. 約束

| 類型         | 約束                                                                                                      |
| ------------ | ----------------------------------------------------------------------------------------------------------- |
| Role         | 本 artifact owner 是 `coding-architect`。                                                                   |
| Traceability | 每個新 CAS item 必須 trace 到 Objective `o01`；可附帶 `srs-b01`/`sds-b01` 的 related trace。                |
| Stack        | CAS 必須保留已確認 stack；provider family 擴充必須與 `CON-LLM-001` 一致，不得引入未核准 infrastructure。   |
| Abstraction  | 新 CAS item 可定義 programming architecture guardrails，但不得落到 detailed file-level CSS 內容。           |
| Secret       | 架構約束不得允許任何路徑回傳或記錄 LLM provider secret 明文，對應 `NFR-LLM-001`。                           |
| Interface 分離 | LLM admin configuration adapter 與既有 runtime AI adapter（`CAS-INT-002`）必須分別以獨立 item 描述，不得合併，比照 `sds-b01` 已確認的處理方式。 |
| Extension discipline | 對 `cas-b00` 既有 item 的延伸僅限新增描述文字，不得刪除既有句子或既有 Trace 對應。                    |

## 4. 輸入

| Artifact                      | 必要用途                                                                                     |
| ------------------------------ | ---------------------------------------------------------------------------------------------- |
| Objective (`o01`)             | 主要 outcome boundary 與已確認的 LLM 連線/模型設定技術方向；本邊界的唯一 change-impact 來源。 |
| `cas-b00` Boundary             | 參照既有 Trace ID 命名慣例、章節結構與既有 umbrella item 的既有語意邊界。                     |
| 既有 CAS (`docs/specs/cas.md`) | 併入目標；必須保留其既有內容與 Trace ID，只新增/延伸本邊界範圍內容。                          |
| SRS（related，`srs-b01`）      | Related context；提供 `FR-LLM-*`/`NFR-LLM-001`/`BA-LLM-001`/`CON-LLM-001` trace awareness。   |
| SDS（related，`sds-b01`）      | Related context；提供 `SDS-CMP-010`/`SDS-FLOW-006`/`SDS-FLOW-007`/`SDS-INT-005`/`SDS-OPS-003` trace awareness，並延續其 interface 分離決策。 |
| Impact report                  | 不適用；目前沒有 impact report。                                                              |

## 5. 預期輸出

| 輸出                                    | 路徑                | Trace IDs                                                                    | 驗收條件                                                                                                                              |
| ---------------------------------------- | ------------------- | ------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Coding Architecture Specification（修訂）| `docs/specs/cas.md` | 新增：`CAS-MOD-008`、`CAS-CON-006`、`CAS-CON-007`、`CAS-INT-005`；延伸：`CAS-ARCH-001`、`CAS-INT-002`、`CAS-ASSURE-001` | CAS 保留既有 `cas-b00` 內容與 Trace ID 不變，新增本 Boundary 列出的所有 Trace ID，遵循既有 template 結構，並完整追溯到 Objective `o01`。 |

## 6. 追溯規則

* 保留 `refs.objective`（`o00` 為 CAS 主要歷史 Objective，`o01` 透過本 Boundary 的
  `refs.objective` 與 `docs/specs/cas.md` 的 `refs.related` 額外記錄，比照 `sds.md` 的既有
  處理方式）。
* 保留既有 `docs/specs/cas.md` 內容與 `cas-b00` 範圍內的全部 Trace ID，不得刪除或改寫。
* 每個新增 `CAS-*` item 都必須宣告 source trace（Objective，並可附帶 related SRS/SDS）。
* 對既有 umbrella item（`CAS-ARCH-001`、`CAS-INT-002`、`CAS-ASSURE-001`）的延伸必須是純
  增量，且延伸後仍完整保留其原有 Trace 對應。
* 不得產生沒有 Trace ID 的 architectural constraint。
* 不得導入 SRS、SDS、CIS、CSS、STS、source code、test code、task 或 execution-boundary 內容。
* 若 Objective `o01`、`srs-b01`、`sds-b01` 或本 Boundary 上游來源有變更，相關 CAS items 必須
  同步更新。

### 6.1 預期 Trace IDs

* `CAS-MOD-008`：LLM provider/model configuration module（admin-only、logical module
  boundary）。依賴 identity/authorization module（`CAS-MOD-004`）驗證權限，不直接依賴
  consultation UI state。
* `CAS-CON-006`：Multi-provider LLM adapter constraint（OpenAI/Claude/Ollama 可設定、secret
  保存於 `.env`、任何路徑不得回傳 secret 明文）。
* `CAS-CON-007`：LLM-dependent workflow blocking architectural constraint（blocked/unblocked
  判定基礎橫跨 file-ingestion module 與 consultation module 共用，非各自重複實作）。
* `CAS-INT-005`：LLM admin configuration adapter contract（獨立於既有 `CAS-INT-002` runtime
  AI adapter contract；涵蓋設定讀寫、save/test connection 分離）。
* `CAS-ARCH-001`（延伸既有 item）：AI/embedding adapter 措辭從單一 OpenAI 擴為可設定的
  multi-provider adapter。
* `CAS-INT-002`（延伸既有 item）：Objective 註記與 TRACE 納入 `CON-LLM-001`，維持
  runtime-call-only 範圍不變。
* `CAS-ASSURE-001`（延伸既有 item）：驗證範圍納入 LLM adapter 隔離與 blocking 邏輯可驗證性。

## 7. 未決問題

| #   | 問題                                                                                     | Owner      | 狀態     |
| --- | ------------------------------------------------------------------------------------------ | ---------- | -------- |
| 1   | 無。Objective `o01` 與已確認的 `srs-b01`/`sds-b01` 沒有阻擋 CAS boundary 規劃的 unknown。 | Human / AI | resolved |

## 8. 確認

**Confirmed by:** user
**Confirmed at:** 2026-08-31

> Signature: Boundary confirmed by human user (explicit "confirmed" reply) prior to
> `/adc-generate cas`. Scope, constraints, and expected Trace IDs produced by `/adc-plan cas`
> and clarified by `cas-i01-llm-connection-model-configuration` (all 3 architecture decisions
> confirmed unchanged from the draft).

## 9. 變更控制

若 Objective `o01`、`docs/specs/srs.md`/`srs-b01`、`docs/specs/sds.md`/`sds-b01`，或既有
`docs/specs/cas.md`/`cas-b00` 範圍有影響本 Boundary 的變更，必須將本 Boundary 標記為需要
review。
