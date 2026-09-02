---
meta:
  type: interview
  id: "i04-o01-llm-connection-model-configuration"
  title: "LLM 連線與模型設定 Objective"
  category: "interview-objective"
  target: "objective"
  requirements_baseline: "srs"
  track: "requirement"
  status: "clarified"
  source: "confirmed intent"
  author: human user
  generate: AI Model
  created: "2026-08-31"
  updated: "2026-08-31"
  owner_role: "product-manager"
refs:
  target: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  boundary: ""
  primary: "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
  related:
    - "docs/formulation/goals/g00-product-goals-roadmap.md"
    - "docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md"
    - "docs/design/llm_settings.html"
    - "docs/design/zh-tw/llm_settings.html"
    - "docs/design/zh-tw/smtp_settings.html"
relations:
  supersedes: []
  superseded_by: null
---

# 訪談：LLM 連線與模型設定 Objective

---

## 1. 本次訪談目標

釐清 `o01-llm-connection-model-configuration` 的交付邊界、驗收條件與仍需保留到 specification 的開放問題，讓後續可以產生單一 objective artifact，作為 SRS、SDS、STS、CAS、CIS、CSS boundary 的共同上游。

---

## 2. 背景

`g01` 已 confirmed，`i01` 也已建立並標示為 confirmed。此 objective 應把 LLM 連線與模型設定從 intent 層級推進成可規格化的交付範圍，但不能拆成 task plan，也不能直接決定 provider client、API schema、database schema 或程式實作。

初步 objective 解讀：

- 建議 objective title：LLM 連線與模型設定
- 建議 objective ID：`o01-llm-connection-model-configuration`
- track：`requirement`
- artifact chain：`g01-llm-connection-model-configuration` -> `i01-llm-connection-model-configuration` -> `o01-llm-connection-model-configuration`
- 具體交付 outcome：admin 可管理全域 LLM provider、generation model、embedding model、per-provider model list / allowlist，並可分離地保存設定與測試連線；系統保留 runtime connection state log，並在 LLM-dependent workflows 不可用時整體 blocked。
- 主要 UI 參考：`docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html`。
- 次要 UI 參考：`docs/design/zh-tw/smtp_settings.html`，僅作為 admin connection settings / test connection 類似模式參考。

---

## 3. 問題與回答

### Q1：Objective 的交付範圍

**建議：** `o01` 應涵蓋 admin LLM settings UI/API 行為、`.env` secret 讀取需求、provider/model 設定、test connection、runtime connection state log，以及 LLM-dependent workflows blocked 行為。

**理由：** 這些都是 `g01` 與 `i01` 已確認的使用者可觀察成果。若 objective 範圍只寫 UI 或只寫 backend config，後續 SRS/SDS/STS/CAS/CIS/CSS 會缺少共同交付邊界。

**影響評估：** 這會讓後續規格能同時覆蓋產品行為、UI 狀態、API 期待、資料記錄與測試驗收，但仍不進入實作拆工。

**問題：** 是否同意 `o01` 的交付範圍包含上述 UI/API/config/test/log/blocked workflow 行為？

**回答：** 是。`o01` 的交付範圍包含 admin LLM settings UI/API 行為、`.env` secret 讀取需求、provider/model 設定、test connection、runtime connection state log，以及 LLM-dependent workflows blocked 行為。

**回答者：** user

**狀態：** answered

---

### Q2：Blocked / Unblocked 判定

**建議：** 在 objective 層級定義 blocked 判定為「缺少可用的 active provider/model 設定、缺少必要 `.env` secret、或最近一次 runtime connection 對 active generation/embedding path 失敗」。Test connection 只提供診斷 state，不直接成為 configure state。

**理由：** 使用者已確認不保存 configure state，且 runtime connection 可能在 test OK 後失敗。Objective 必須給後續 specification 一個可測試的 blocked/unblocked 語意。

**影響評估：** 這能避免把「曾經 test OK」誤當成系統永遠可用，也能讓 upload/search 等 workflow 的 blocked banner 與 runtime log 有一致依據。

**問題：** 是否同意 `o01` 用 runtime connection state 加上 active provider/model 與 `.env` secret 可讀性，作為 LLM-dependent workflows blocked/unblocked 的主要判定基礎？

**回答：** 是。`o01` 使用 runtime connection state 加上 active provider/model 與 `.env` secret 可讀性，作為 LLM-dependent workflows blocked/unblocked 的主要判定基礎。

**回答者：** user

**狀態：** answered

---

### Q3：Model List / Allowlist 來源

**建議：** `o01` 應要求三種 model list 來源：內建 static defaults、admin-maintained custom entries、以及 provider discovery（可用時）；Ollama 應支援 local model discovery。

**理由：** `i01` 已確認 per-provider model list / allowlist 管理在範圍內，且使用者不同意只做 model ID 輸入。Objective 需要決定 model list 的能力邊界，否則後續規格無法驗收「可連接哪些模型」。

**影響評估：** 這會讓系統可在 provider API 可用時自動探索，也可在離線、私有端點或 provider discovery 不可用時由 admin 維護清單。

**問題：** 是否同意 `o01` 要求 static defaults、admin-maintained entries、provider discovery，以及 Ollama local discovery 這四種 model list / allowlist 能力？

**回答：** 是。`o01` 要求 static defaults、admin-maintained entries、provider discovery，以及 Ollama local discovery 這四種 model list / allowlist 能力。

**回答者：** user

**狀態：** answered

---

### Q4：Design Reference 的權威性

**建議：** 將 `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html` 視為 `o01` 的主要 UI design reference，但保留它們在 specification 階段可被修正的空間。

**理由：** 現有 `i01` 已引用這兩份 LLM settings draft。Objective 若不指定 design reference，後續 UI 規格與實作容易與已建立的 admin settings 設計稿脫節。

**影響評估：** 這會讓 UI-related acceptance criteria 可追溯到設計檔，同時允許 SRS/SDS/STS 發現需求衝突時更新設計稿。

**問題：** 是否同意 `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html` 作為 `o01` 的主要 UI design reference？

**回答：** 是。`docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html` 作為 `o01` 的主要 UI design reference。

**回答者：** user

**狀態：** answered

---

### Q5：Objective Confirmation

**建議：** 先讓 `o01` objective 以 `draft` 產生，等上述 scope、blocked 判定、model list 來源與 design reference 都確認後，再由使用者明確標示 `confirmed`。

**理由：** Objective 是 specification generation 的上游邊界，若在仍有 open question 時直接 confirmed，後續 boundary 會把未確認內容當成基線。

**影響評估：** 這可保留 traceability，也避免 task split 太早開始。

**問題：** 若 Q1-Q4 你都同意，是否要讓後續產生的 `o01` objective 直接標示為 `confirmed`，還是先保持 `draft`？

**回答：** 後續產生的 `o01` objective 先保持 `draft`，等待其他模型 review 後再決定是否 confirmed。

**回答者：** user

**狀態：** answered

---

## 4. 已確認事實

- `o01` 屬於 `g01` -> `i01` -> `o01` 的單一 requirement-track artifact chain。
- `g01` 已 confirmed。
- `i01` 已建立並標示為 confirmed。
- 初始 provider families 為 OpenAI、Claude、Ollama。
- Admin 管理全域 LLM provider/model 設定；一般 user 不可選擇模型。
- Generation model 與 embedding model 必須分開設定。
- `i01` 必須包含 per-provider model list configuration / allowlist 管理能力。
- Secret configuration 保存在 `.env`。
- Save configuration 與 test connection 是分離操作。
- 未測試或測試失敗只代表 test connection state，不代表 configure state。
- 系統不保存 configure state。
- 系統需要 runtime connection state log。
- 沒有有效 LLM configuration 時，upload/search workflows 與其他 LLM-dependent workflows 應整體 blocked。
- `o01` 交付範圍包含 UI/API/config/test/log/blocked workflow 行為。
- Blocked/unblocked 以 active provider/model、`.env` secret 可讀性與 runtime connection state 作為主要判定基礎。
- Model list / allowlist 需支援 static defaults、admin-maintained entries、provider discovery 與 Ollama local discovery。
- `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html` 是 `o01` 的主要 UI design reference。
- 後續產生的 `o01` objective 應保持 `draft`，等待其他模型 review。

---

## 5. 尚未確定事項

- 無。

---

## 6. 結果

**Result:** ready_for_objective

此 objective interview 已釐清完成，可以產生
`docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`。後續產生的 objective 應維持
`draft`，等待其他模型 review 後再決定是否 confirmed。

---

## 7. 備註

本訪談只釐清 objective boundary，不產生 objective、task、source code、spec 或 evidence。
