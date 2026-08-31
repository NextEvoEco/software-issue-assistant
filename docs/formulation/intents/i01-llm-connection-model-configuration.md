---
meta:
  type: intent
  id: "i01-llm-connection-model-configuration"
  title: "LLM 連線與模型設定"
  track: "requirement"
  status: "confirmed"
  author: human user
  generate: AI Model
  owner_role: "product-manager"
  source: "clarified interview"
  created: "2026-08-31"
  updated: "2026-08-31"
refs:
  goal: "docs/formulation/goals/g01-llm-connection-model-configuration.md"
  interview: "docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md"
  objective: "docs/formulation/objectives/o01-llm-connection-model-configuration.md"
  design:
    - "docs/design/llm_settings.html"
    - "docs/design/zh-tw/llm_settings.html"
    - "docs/design/zh-tw/smtp_settings.html"
  tech: []
relations:
  supersedes: []
  superseded_by: null
---

# Intent: LLM 連線與模型設定

---

## 1. Original Request

使用者要求補上系統目前缺少的 LLM 連線與模型設定能力，並明確定義系統如何連接 LLM、可連接哪些 provider/model、由誰設定、如何測試連線，以及沒有可用 LLM 設定時系統要如何阻擋相關 workflow。

---

## 2. Motivation

目前產品基線只指出 OpenAI API 是預設 LLM 與 embedding provider，但沒有足夠明確的設定入口、模型管理、連線測試與 runtime 連線狀態要求。此 intent 的目標是讓 admin 能以全域方式管理 LLM provider 與模型設定，讓 upload/search 等 LLM-dependent workflows 在設定缺失或 runtime 連線不可用時有清楚且可追溯的行為。

---

## 3. Known Constraints

- 此 intent 屬於已 confirmed 的 `g01-llm-connection-model-configuration` 的唯一 downstream intent，後續應只映射到一個 objective。
- 初始 provider families 必須包含 OpenAI、Claude、Ollama。
- LLM provider 與模型設定由 admin 以全域方式管理；一般 user 不可選擇模型。
- Generation model 與 embedding model 必須分開設定。
- `i01` 必須包含 per-provider model list configuration / allowlist 管理能力。
- 精確模型名稱與 model list 更新策略留到 objective/spec 定義。
- Secret configuration 保存在 `.env`。
- Save configuration 與 test connection 是分離操作。
- Configuration 可以在 provider 目前無法連線時保存。
- 未測試或測試失敗只代表 test connection state，不代表 configure state。
- 系統不保存 configure state。
- 系統需要 runtime connection state log，因為 test connection 成功後，實際 runtime connection 仍可能失敗。
- 沒有有效 LLM configuration 時，upload/search workflows 與其他 LLM-dependent workflows 應整體 blocked。
- 已有一份專屬 LLM settings 設計稿 `docs/design/llm_settings.html`（及 zh-tw 版本），內容涵蓋 admin-only global configuration、per-provider model list 增刪、與 `i01` 本身互相參照的 draft-status 提示；此設計稿為 UI-draft 狀態、尚未經 spec 確認，但應作為下游 objective/spec 的主要設計參考。`docs/design/zh-tw/smtp_settings.html` 保留作為 admin connection settings 與 test connection 的次要相近模式參考。
- Goal review note：`docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md` 的 Q1 是使用者同意將 provider families 擴充為 OpenAI、Claude、Ollama 的人為確認來源，後續 objective/spec 應保留此 traceability。

---

## 4. Unknowns

- 在不保存 configure state 的前提下，「有效 LLM configuration」與 LLM-dependent workflows blocked/unblocked 的判定語意仍需在 objective/spec 明確化。
- Per-provider model list / allowlist 的來源仍需定義，例如 static defaults、provider API discovery、Ollama local model discovery、admin-maintained list，或混合模式。
- 精確 default models、model allowlist 更新策略、錯誤處理與 audit/log retention 規則仍需在 objective/spec 定義。
- `.env` secret configuration 與 admin UI/API 可編輯設定之間的責任邊界仍需在 objective/spec 定義。

---

## 5. Notes

此 intent 由 clarified intent interview `docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md` 產生，並繼承 goal interview `docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md` 的 provider、admin-only、save/test 分離與 blocked workflow 決策。

本文件不定義 objective、task、API schema、資料庫 schema、provider client 實作或 UI layout。下一步應產生單一 objective：`docs/formulation/objectives/o01-llm-connection-model-configuration.md`。
