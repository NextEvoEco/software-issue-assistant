---
meta:
  type: interview
  id: "i03-i01-llm-connection-model-configuration"
  title: "LLM 連線與模型設定 Intent"
  category: "interview-intent"
  target: "intent"
  requirements_baseline: "srs"
  track: "requirement"
  status: "clarified"
  source: "goal artifact + user command"
  author: human user
  generate: AI Model
  created: "2026-08-31"
  updated: "2026-08-31"
  owner_role: "requirements-facilitator"
refs:
  target: "docs/formulation/intents/i01-llm-connection-model-configuration.md"
  boundary: ""
  primary: "docs/formulation/goals/g01-llm-connection-model-configuration.md"
  related:
    - "docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md"
    - "docs/design/zh-tw/smtp_settings.html"
    - "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
relations:
  supersedes: []
  superseded_by: null
---

# 訪談：LLM 連線與模型設定 Intent

---

## 1. 本次訪談目標

釐清 `g01-llm-connection-model-configuration` 下游唯一 intent `i01` 的產品意圖、邊界與約束，讓後續可以產生單一 intent artifact，並再交接給單一 objective，而不在 intent 訪談階段直接產生 objective 或 implementation plan。

---

## 2. 背景

`g01` 已確認 Software Issue Assistant 需要明確的 LLM connection setup、supported models 與 connection method。既有產品基線只提到 OpenAI API 作為預設 LLM 與 embedding provider；`g01` 將範圍擴充為 OpenAI、Claude、Ollama 三個初始 provider families，並確認模型設定由 admin 以全域方式管理，一般 user 不可自行選擇模型。

初步 intent 解讀：

- 建議 intent title：LLM 連線與模型設定
- 建議 intent ID：`i01-llm-connection-model-configuration`
- 所屬 goal：`docs/formulation/goals/g01-llm-connection-model-configuration.md`
- 預期 objective：尚未建立，應在 intent 產生後再建立單一 objective
- track：`requirement`
- 期望 outcome：admin 可以設定與保存全域 LLM provider、generation model、embedding model，並可隨時執行 test connection；沒有有效 LLM configuration 時，LLM-dependent workflows 會整體 blocked。
- 可能涵蓋範圍：admin 設定責任、provider/model configuration、save/test 分離、connection status、blocked workflow 行為。
- 可能排除範圍：具體 provider client 實作、API schema、資料庫 schema、UI layout 細節、完整 model allowlist。
- 相關設計參考：目前沒有 LLM settings 設計稿；`docs/design/zh-tw/smtp_settings.html` 可作為 admin connection settings 與 test connection 的相近模式參考，但不直接成為 LLM 規格。

---

## 3. 問題與回答

### Q1：設定儲存模式

**建議：** 採用 hybrid 模式：admin settings 保存可操作的 provider/model configuration 與狀態；敏感 secret 可由部署環境或安全儲存機制提供，後續 objective/spec 再決定具體機制。

**理由：** `g01` 已確認 admin 需要保存設定，若只允許 environment variables，會削弱 admin settings 的產品價值；但若在 intent 階段指定 secret 儲存技術，會過早進入實作細節。

**影響評估：** 這會讓 intent 明確包含「admin 可管理設定」的產品結果，同時把 credential encryption、secret backend 與 environment override 留到 objective/spec。

**問題：** `i01` 的 intent 是否採用 hybrid 儲存方向，也就是 admin 可保存 provider/model 設定，但 secret 的實際儲存與覆寫策略保留到後續 objective/spec？

**回答：** Secret 將以 configuration 的形式保存在 `.env`。

**回答者：** user

**狀態：** answered

---

### Q2：Active 與有效設定的判定

**建議：** 允許保存未測試或測試失敗的 configuration，但只有通過 test connection 的 configuration 才能被視為有效並解除 LLM-dependent workflows 的 blocked 狀態。

**理由：** 使用者已確認 save 與 test connection 必須分離，也確認無有效 LLM configuration 時 workflows 整體 blocked。需要補上「有效」如何判定，否則後續 objective 無法定義 blocked/unblocked 行為。

**影響評估：** 這會讓系統可在離線或 provider 暫不可用時保存草稿設定，但仍避免未驗證設定被用於 upload/search 等 LLM-dependent workflows。

**問題：** 是否同意：保存可以成功，但只有最近一次對目前 active configuration 的 test connection 成功後，該 configuration 才算 valid，並解除 LLM-dependent workflows 的 blocked？

**回答：** 未測試或測試失敗只代表 test connection state，不代表 configure state。系統不需要保存 configure state；但需要 runtime connection state log，因為 configuration test OK 後，實際 runtime connection state 仍可能失敗，保存 configure state 沒有意義。

**回答者：** user

**狀態：** answered

---

### Q3：模型選單與自訂模型 ID

**建議：** Intent 階段只要求每個 provider 提供 generation model 與 embedding model 欄位，並允許 admin 輸入或選擇 model ID；精確 allowlist 與預設推薦值留到 objective/spec。

**理由：** OpenAI、Claude、Ollama 的可用模型會變動，且 Ollama 常依本機安裝模型決定。若 intent 直接寫死完整 model list，後續容易過期。

**影響評估：** 這能讓後續設計同時支援 provider presets、custom model ID 與 Ollama local models，而不把 intent 變成易過期的模型清單。

**問題：** `i01` 是否只要求 model ID 的選擇/輸入能力，不在 intent 階段指定完整 model allowlist？

**回答：** 不同意只在 intent 階段要求 model ID 的選擇/輸入能力。

**回答者：** user

**狀態：** answered

---

### Q4：模型清單的 intent 層級

**建議：** 在 intent 階段明確要求系統提供 per-provider model list configuration，但不要在 intent artifact 寫死 2026-08-31 當下的完整模型名稱；實際預設模型、allowlist 來源與更新策略交給 objective/spec 定義。

**理由：** 你已不同意只要求 model ID 輸入，表示 intent 應包含「可連接哪些模型」這個產品能力；但模型清單會隨 provider 快速變動，若 intent 直接固定清單，文件容易過期。

**影響評估：** 這會把「模型清單必須被系統管理」放進 intent 範圍，同時避免在 intent 階段混入易變的實作細節。後續 objective/spec 可再決定是靜態 allowlist、provider API discovery、Ollama local model discovery，或 admin-maintained list。

**問題：** 你的「不同意」是否表示：`i01` 必須包含 per-provider model list configuration / allowlist 管理能力，但精確模型名稱與更新策略可以留到 objective/spec？

**回答：** 是。`i01` 必須包含 per-provider model list configuration / allowlist 管理能力，但精確模型名稱與更新策略可以留到 objective/spec。

**回答者：** user

**狀態：** answered

---

## 4. 已確認事實

- `i01` 屬於 `g01-llm-connection-model-configuration` 的下游唯一 intent。
- 此 intent 是 requirement track。
- 初始 provider families 為 OpenAI、Claude、Ollama。
- 模型設定由 admin 以全域方式管理，一般 user 不可選擇模型。
- Generation model 與 embedding model 必須分開設定。
- Save configuration 與 test connection 必須是分離操作。
- Configuration 可以在 provider 目前無法連線時保存。
- Secret configuration 保存在 `.env`。
- 未測試或測試失敗只代表 test connection state，不代表 configure state。
- 系統不需要保存 configure state。
- 系統需要 runtime connection state log，因為 test connection 成功後，實際 runtime connection 仍可能失敗。
- 沒有有效 LLM configuration 時，LLM-dependent workflows 需整體 blocked。
- 目前沒有專屬 LLM settings 設計稿；`docs/design/zh-tw/smtp_settings.html` 只作為相近 admin connection settings 參考。

---

## 5. 尚未確定事項

- 沒有 configure state 的前提下，「有效 LLM configuration」與 LLM-dependent workflows blocked/unblocked 的判定語意仍需在下游 objective/spec 明確化。

---

## 6. 結果

**Result:** ready_for_intent

此 intent interview 已釐清完成，可以產生
`docs/formulation/intents/i01-llm-connection-model-configuration.md`。後續 objective/spec 應明確定義 model list 來源、更新策略，以及沒有 configure state 時的 blocked/unblocked 判定語意。

---

## 7. 備註

本訪談只釐清 intent boundary，不產生 objective、task、source code、spec 或 evidence。
