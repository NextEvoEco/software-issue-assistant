---
meta:
  type: boundary
  id: "srs-b01-llm-connection-model-configuration"
  target: "srs"
  operation: "specification"
  requirements_baseline: "srs"
  input_requirements_baseline: "not_applicable"
  output_requirements_baseline: "srs"
  phase: "specification"
  status: "confirmed"
  creation_method: "plan"
  author: human user
  generate: AI Model
  owner_role: "system-analyst"
  created: "2026-08-31"
  updated: "2026-08-31"
refs:
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  artifact: "docs/specs/srs.md"
  interview: "docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md"
  impact_report: null
  upstream:
    - "docs/formulation/goals/g00-product-goals-roadmap.md"
    - "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md"
  source_artifacts: []
  primary: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  related:
    - "docs/specs/srs.md"
    - "docs/workflow/boundaries/srs-b00-software-issue-assistant-product-baseline.md"
    - "docs/design/llm_settings.html"
    - "docs/design/zh-tw/llm_settings.html"
relations:
  depends_on:
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  supersedes: []
  superseded_by: null
  derived_from: []
  merged_from: []
trace_ids:
  expected:
    - "FR-LLM-001"
    - "FR-LLM-002"
    - "FR-LLM-003"
    - "FR-LLM-004"
    - "FR-LLM-005"
    - "FR-LLM-006"
    - "FR-LLM-007"
    - "FR-LLM-008"
    - "FR-LLM-009"
    - "NFR-LLM-001"
    - "BA-LLM-001"
    - "CON-LLM-001"
---

# 邊界：SRS（LLM 連線與模型設定）

> 檔案名稱：`docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md`

## 1. 目的

本邊界控制 `docs/specs/srs.md` 針對 Objective `o01-llm-connection-model-configuration` 的
**修訂**（revision，而非新檔案）：把 LLM 連線與模型設定的產品範圍，從已 confirmed 的
`o01` 轉換成可追溯、solution-neutral 的需求，併入既有的 consolidated SRS baseline。

本邊界與 `srs-b00-software-issue-assistant-product-baseline` 平行、互補：`srs-b00` 控制 Auth/
Settings/Files/Search/Feedback 的原始產品基線範圍；`srs-b01` 控制本次新增的 LLM 連線與模型設定
範圍。兩者共同治理同一份 `docs/specs/srs.md`，各自的 Trace ID 前綴不得互相覆蓋。

## 2. 範圍

### 範圍內

* 產生涵蓋 admin-only 全域 LLM provider/model 設定的 functional requirements。
* 涵蓋三個初始 provider families：OpenAI、Claude、Ollama。
* 涵蓋 generation model 與 embedding model 分離設定。
* 涵蓋 per-provider model list / allowlist 管理（static defaults、admin-maintained entries、
  provider discovery、Ollama local discovery 四種來源）。
* 涵蓋 `.env` secret configuration 讀取需求，以及 admin UI 不顯示/不可編輯 secret 原文的限制。
* 涵蓋 save configuration 與 test connection 的分離操作行為。
* 涵蓋 test connection state（診斷用）與 configure state（不保存）的區別。
* 涵蓋 runtime connection state log 的可觀察需求。
* 涵蓋 LLM-dependent workflows（upload/search 等）在無有效 LLM 設定時整體 blocked 的行為，以及
  blocked/unblocked 的判定基礎（active provider/model、`.env` secret 可讀性、runtime connection
  state）。
* 保留 `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html` 作為 UI 設計
  契約引用。
* 定義由 Objective `o01` 與其上游 artifact（`g01`、`i01`、`i02`–`i04`）直接支持的 functional
  requirements、business rule、interface requirement 與 constraint。

### 範圍外

* 不修改或重寫 `srs-b00` 已核准範圍內的既有 Trace ID（`FR-AUTH-*`、`FR-SETTINGS-*`、
  `FR-FILES-*`、`FR-SEARCH-*`、`FR-FEEDBACK-*` 等）。
* 不產生 SDS、CAS、CIS、CSS、STS、source code、test code、task decomposition 或 evidence。
* 不定義具體 provider client 實作、API endpoint path、database schema 或 model list 儲存 schema。
* 不固定 OpenAI、Claude、Ollama 的精確 model allowlist 內容或更新排程——只定義「系統必須支援
  管理這些清單」的能力需求。
* 不決定 runtime connection log 的資料保留政策或索引策略（留給後續 SDS/CAS）。
* 不把 role-split SFR/SNFR/SBA artifact 當成隱含上游輸入。

## 3. 約束

| 類型                                                     | 約束                                                                                                      |
| -------------------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| Baseline                                                 | 產生的 requirements baseline 必須是 `srs`，併入既有 `docs/specs/srs.md`，不建立新檔案。                   |
| Trace ID 命名空間                                        | 新增 Trace ID 使用 `FR-LLM-*`、`NFR-LLM-*`、`BA-LLM-*`、`CON-LLM-*` 前綴，不得與 `srs-b00` 既有 ID 衝突。 |
| Provider                                                 | 初始 provider families 必須包含 OpenAI、Claude、Ollama（`i02` Q1 已核准，擴充自                           |
| `CON-STACK-001`/`CAS-CON-001` 原先只列 OpenAI 的範圍）。 |
| Authorization                                            | LLM provider/model 設定為 admin-only；一般 user 不可選擇模型。                                            |
| Secret                                                   | Secret configuration 保存於 `.env`；SRS 需求不得要求 admin UI 顯示或編輯 secret 明文。                    |
| State                                                    | 系統不保存 configure state；test connection state 只作為診斷用途。                                        |
| Blocking                                                 | 沒有有效 LLM configuration 時，LLM-dependent workflows 需求須明確定義為整體 blocked。                     |
| UI                                                       | UI 行為與驗收條件必須在適用處引用 `docs/design/llm_settings.html` 與                                      |
  `docs/design/zh-tw/llm_settings.html`；既有 `FR-UI-001` 應延伸列入這兩個畫面，而非另立新
  UI-only Trace ID。 |

## 4. 輸入

| Artifact                       | 必要用途                                                                                |
| ------------------------------ | --------------------------------------------------------------------------------------- |
| Objective (`o01`)              | 定義 outcome、in-scope 能力、out-of-scope 限制、constraints 與 success criteria。       |
| Goal (`g01`)                   | 提供 provider family 擴充與 admin-only 決策的原始核准來源。                             |
| Intent (`i01`)                 | 提供已澄清的 LLM 連線與模型設定 intent 邊界。                                           |
| Objective interview (`i04`)    | 提供 blocked/unblocked 判定基礎、model list 來源、design reference 權威性的已解決問題。 |
| 既有 SRS (`docs/specs/srs.md`) | 併入目標；必須保留其既有內容與 Trace ID，只新增本邊界範圍內容。                         |
| `srs-b00` Boundary             | 參照既有 Trace ID 命名慣例與章節結構，避免重複或衝突。                                  |
| Impact report                  | 不適用；目前沒有 impact report。                                                        |

## 5. 預期輸出

| 輸出                        | 路徑                | Trace IDs                                                           | 驗收條件                                                                                                                                                       |
| --------------------------- | ------------------- | ------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 軟體需求規格書（SRS，修訂） | `docs/specs/srs.md` | 本 Boundary 列出的 `FR-LLM-*`、`NFR-LLM-*`、`BA-LLM-*`、`CON-LLM-*` | SRS 保留既有 `srs-b00` 內容與 Trace ID 不變，新增本 Boundary 列出的所有 Trace ID，遵循 template structure，並在既有 `FR-UI-001` 中納入 LLM settings 畫面引用。 |

## 6. 追溯規則

* 保留 `refs.objective`（`o01`）。
* 保留既有 `docs/specs/srs.md` 內容與 `srs-b00` 範圍內的全部 Trace ID，不得刪除或改寫。
* 每個新增 `FR-*`、`NFR-*`、`BA-*`、`CON-*` item 都必須有來源與 Objective `o01` 的追溯。
* 新增需求須 solution-neutral、testable、非重複，並區分已確認事實與 assumption/open question。
* 不得導入 SDS、CAS、CIS、CSS、STS、source code、test code、task 或 execution-boundary 內容。
* 修訂時保留 template-defined sections 與既有 requirement ID。
* 若 `g01`、`i01` 或本 Boundary 上游來源的 Trace ID 有變更，相關 SRS items 必須同步更新。

### 6.1 預期 Trace IDs

* `FR-LLM-001`：admin-only 全域 LLM provider/model 設定（一般 user 不可選擇）。
* `FR-LLM-002`：generation model 與 embedding model 分離設定。
* `FR-LLM-003`：初始 provider families（OpenAI、Claude、Ollama）。
* `FR-LLM-004`：`.env` secret configuration 讀取，admin UI 不顯示/編輯 secret 原文。
* `FR-LLM-005`：save configuration 與 test connection 分離操作；無法連線時仍可保存。
* `FR-LLM-006`：test connection state 為診斷用途，非 configure state；系統不保存 configure state。
* `FR-LLM-007`：runtime connection state log。
* `FR-LLM-008`：無有效 LLM configuration 時，LLM-dependent workflows 整體 blocked。
* `FR-LLM-009`：per-provider model list / allowlist 管理（static defaults、admin-maintained、
  provider discovery、Ollama local discovery）。
* `NFR-LLM-001`：secret 保護——任何讀取路徑都不得回傳 provider secret 明文。
* `BA-LLM-001`：blocked/unblocked 判定基礎（active provider/model、`.env` secret 可讀性、
  runtime connection state）。
* `CON-LLM-001`：provider family 擴充約束，延伸並取代 `CON-STACK-001` 原先僅列 OpenAI 的 LLM
  provider 範圍（來源：`i02` Q1 使用者核准）。

## 7. 未決問題

| #   | 問題                                                                                                                                                                                                                                                                     | Owner      | 狀態     |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------- | -------- |
| 1   | 無。Objective `o01` 與其上游 interview 沒有阻擋 SRS boundary 規劃的 unknown；`o01` 自身保留的 unknown（精確 model allowlist、runtime log schema/retention、`.env` 與 admin-editable 設定的責任邊界）留給 SRS 需求文字以「留待後續 SDS/CAS」方式承接，不阻擋本 Boundary。 | Human / AI | resolved |

## 8. 確認

**Confirmed by:** user
**Confirmed at:** 2026-08-31

> Signature: Boundary confirmed by human user (status field set directly on disk) prior to
> `/adc-generate srs`. Scope, constraints, and expected Trace IDs unchanged from the draft
> produced by `/adc-plan srs`.

## 9. 變更控制

若 Objective `o01`、`g01`、`i01`，或既有 `docs/specs/srs.md`/`srs-b00` 範圍有影響本 Boundary 的
變更，必須將本 Boundary 標記為需要 review。
