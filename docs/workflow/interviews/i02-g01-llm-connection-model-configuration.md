---
meta:
  type: interview
  id: "i02-g01-llm-connection-model-configuration"
  title: "LLM Connection And Model Configuration Goal"
  category: "interview-goal"
  target: "goal"
  requirements_baseline: "srs"
  track: "requirement"
  status: "clarified"
  source: "prompt"
  author: human user
  generate: AI Model
  created: "2026-08-31"
  updated: "2026-08-31"
  owner_role: "requirements-facilitator"
refs:
  target: "docs/formulation/goals/g01-llm-connection-model-configuration.md"
  boundary: ""
  primary: "User prompt: currently the system has no setting for how to connect to an LLM, which models can be connected, or how to connect them."
  related:
    - "docs/formulation/goals/g00-product-goals-roadmap.md"
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/srs.md"
    - "docs/specs/cas.md"
relations:
  supersedes: []
  superseded_by: null
---

# 訪談：LLM 連線與模型設定目標

---

## 1. 本次訪談目標

釐清新的 `g01` 目標，明確定義 LLM 連線能力：Software Issue Assistant 如何連接 AI
供應商、支援哪些模型選項、系統管理者要在哪裡設定，以及當設定缺失或無效時系統應如何處理。

---

## 2. 背景

既有產品基線指出 OpenAI API 是預設的 LLM 與 embedding 供應商，但新的來源提示指出一個缺口：
系統尚未清楚定義連線設定、支援模型選項，或足以讓系統管理者與後續實作依循的連線流程。

初步解讀：

- 建議目標標題：LLM Connection And Model Configuration
- 建議目標 ID：`g01-llm-connection-model-configuration`
- 建議 track：`requirement`
- 來源類型：prompt
- 預期 artifact chain：one goal -> one intent -> one objective
- 目的：建立明確的產品與營運需求，用於設定並驗證 LLM 供應商連線。
- 可能涵蓋範圍：供應商連線設定、模型選擇、embedding 模型選擇、設定 UI/API 期望、
  驗證/test connection、secret 處理，以及未設定 LLM 時的 fallback 行為。
- 可能排除範圍：實作供應商 client、改變 retrieval architecture、加入無關的外部服務，
  或在後續 design/spec 前決定精確 UI layout。

---

## 3. 問題與回答

### Q1：供應商範圍

**建議：** 先只支援 OpenAI-compatible providers，以 OpenAI 作為預設，並提供可選的 custom
base URL 給相容 endpoint 使用。

**理由：** 目前基線已明確列出 OpenAI API。若在 goal 階段就加入泛用 provider marketplace，
會在核心設定問題尚未定義前擴大範圍。

**影響評估：** 可以讓第一個目標維持窄範圍，保留與既有基線的可追溯性，並讓後續目標在需要時再加入
Anthropic、Gemini、Azure OpenAI、本機 Ollama，或其他供應商特定行為。

**問題：** `g01` 現階段應只涵蓋 OpenAI/OpenAI-compatible providers，還是從一開始就明確包含多個
provider families？

**回答：** `g01` 一開始應定義三個 provider families：OpenAI、Claude、Ollama。
Ollama 視為使用者回答「Ollma」的正規化拼法。

**回答者：** user

**狀態：** answered

---

### Q2：模型選擇責任

**建議：** 由系統管理者設定啟用中的 chat/answer model 與 embedding model，一般使用者只使用已設定的預設值。

**理由：** 模型選擇會影響成本、品質、延遲與資料路由政策。在 self-hosted support system 中，
這是 operator/admin 的責任。

**影響評估：** 這會加入清楚的 admin-facing requirements，並避免每位使用者各自偏移模型設定。
後續 specs 仍可決定未來是否允許 per-request override。

**問題：** 模型選擇應是 admin-only global configuration、每次搜尋由使用者選擇，
或是 admin defaults 加上有限 user overrides 的 hybrid？

**回答：** 模型選擇是 admin-only global configuration。一般使用者不能選擇模型。

**回答者：** user

**狀態：** answered

---

### Q3：必要模型類別

**建議：** 至少定義兩種模型類別：一個 generation model 用於 clarification/answer/self-evaluation，
一個 embedding model 用於 indexing/retrieval。

**理由：** 目前產品同時使用 retrieval 與 AI answer/evaluation 概念。Generation 與 embedding
models 具有不同 API、成本與相容性限制。

**影響評估：** 可避免後續實作把「model」當成單一欄位，因為系統需要分別設定答案品質與 vector
retrieval 相容性。

**問題：** `g01` 是否需要要求 generation models 與 embedding models 分開設定？

**回答：** 需要。`g01` 必須要求 generation models 與 embedding models 分開設定。

**回答者：** user

**狀態：** answered

---

### Q4：連線驗證

**建議：** 要求提供 admin 的「test connection」功能，在儲存或啟用設定前驗證 credentials、
base URL、選定的 generation model 與選定的 embedding model。

**理由：** 否則 LLM 設定錯誤會在後續以 search 失敗、upload indexing 失敗或 feedback evaluation
失敗的形式出現，operator 較難診斷。

**影響評估：** 這會加入具體成功條件與可能的 API requirement，但實作細節仍留給後續 objective/spec 工作。

**問題：** 系統是否應在 LLM connection test 通過前阻擋啟用，或允許儲存 draft/invalid configuration
並顯示明確警示？

**回答：** 系統必須提供 test connection 功能，但儲存與測試必須是分離操作。即使目前無法連線到供應商，
也可以儲存設定。設定值輸入或儲存後，test connection 都可以隨時執行。

**回答者：** user

**狀態：** answered

---

### Q5：缺少 LLM 設定時的行為

**建議：** 在可行範圍內保留 local-only 行為，並清楚標示 AI-dependent features 尚未設定，
而不是阻止整個應用程式執行。

**理由：** 專案是 local-first 且 self-hosted。即使未設定 LLM，file storage、account management
與部分 lexical retrieval 仍可能有用。

**影響評估：** 可定義 graceful degradation requirements，並為缺少 API keys 或 provider 不可用時的
後續測試提供明確預期行為。

**問題：** 當沒有有效 LLM 設定時，app 應只停用 AI-dependent actions，還是應整體阻擋 upload/search workflows？

**回答：** 當沒有有效 LLM 設定時，upload/search workflows 與其他 LLM-dependent workflows 應整體 blocked。

**回答者：** user

**狀態：** answered

---

## 4. 已確認事實

- 來源需求指出目前產品缺口：LLM 連線設定、支援模型與連線方式尚未充分定義。
- 既有基線文件將 OpenAI API 列為預設 LLM 與 embedding provider。
- 此目標應維持在單一 artifact chain：一個 `g01` goal、一個下游 intent、一個下游 objective。
- 初始 provider families 為 OpenAI、Claude、Ollama。
- Admins 設定全域 generation 與 embedding model；一般使用者不能選擇模型。
- Generation model configuration 與 embedding model configuration 是分開的。
- 儲存 LLM 設定與測試 provider connectivity 是分開操作。
- 即使 connection test 目前會失敗，仍可儲存 LLM configuration。
- 只要 configuration values 已可用，就能隨時執行 test connection。
- 若沒有有效 LLM configuration，LLM-dependent workflows 會整體 blocked。

---

## 5. 尚未確定事項

- OpenAI、Claude、Ollama 的精確 model allowlists。
- Provider credentials/base URLs 應只存於 environment variables、只存於 admin settings，
  或採用 environment-plus-admin-settings 的組合模式。
- 已儲存但尚未測試的 configuration 是否可以標記為 active，或 activation 是否需要先有成功的
  test connection。

---

## 6. 結果

**Result:** ready_for_intent

此 goal interview 已釐清到足以產生
`docs/formulation/goals/g01-llm-connection-model-configuration.md`。尚未確定事項應在下游
intent/objective/specification chain 中處理，不阻擋 goal creation。

---

## 7. 備註

此 interview 釐清後，建議下一個 artifact：

- `docs/formulation/goals/g01-llm-connection-model-configuration.md`

建議下游 chain：

```text
g01-llm-connection-model-configuration
-> i02-llm-connection-model-configuration
-> o01-llm-connection-model-configuration
```
