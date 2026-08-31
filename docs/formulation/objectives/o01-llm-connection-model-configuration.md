---
meta:
  type: objective
  id: "o01-llm-connection-model-configuration"
  title: "LLM 連線與模型設定"
  track: "requirement"
  status: "confirmed"
  author: human user
  generate: AI Model
  owner_role: "product-manager"
  source: "clarified objective interview"
  created: "2026-08-31"
  updated: "2026-08-31"
refs:
  goal: "docs/formulation/goals/g01-llm-connection-model-configuration.md"
  intent: "docs/formulation/intents/i01-llm-connection-model-configuration.md"
  interview: "docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md"
  primary: "docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md"
  related:
    - "docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md"
    - "docs/design/llm_settings.html"
    - "docs/design/zh-tw/llm_settings.html"
    - "docs/design/zh-tw/smtp_settings.html"
relations:
  supersedes: []
  superseded_by: null
---

# Objective: LLM 連線與模型設定

---

## 1. Goal

交付一個可被規格化與驗收的 LLM 連線與模型設定範圍：admin 可管理全域 LLM provider、generation model、embedding model 與 per-provider model list / allowlist；系統可分離保存設定與測試連線、讀取 `.env` secret、記錄 runtime connection state log，並在缺少可用 LLM 連線時整體阻擋 LLM-dependent workflows。

---

## 2. Background

`g01-llm-connection-model-configuration` 已 confirmed，確認系統需要補上 LLM connection setup、supported models 與 connection method。`i01-llm-connection-model-configuration` 已 confirmed，確認初始 provider families 為 OpenAI、Claude、Ollama，模型設定由 admin 全域管理，一般 user 不可選擇模型，且 generation model 與 embedding model 必須分開設定。

此 objective 由 `docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md` 產生，並於 `/adc-review objective o01`（approved、無 finding）後由使用者明確指示標記為 `confirmed`。

---

## 3. Scope

### In Scope

* Admin-facing LLM settings UI/API 行為。
* 從 `.env` 讀取 provider secret configuration 的需求。
* OpenAI、Claude、Ollama 三個初始 provider families 的全域設定能力。
* Generation model 與 embedding model 的分離設定。
* Per-provider model list / allowlist 管理能力。
* Model list / allowlist 來源需涵蓋 static defaults、admin-maintained entries、provider discovery，以及 Ollama local discovery。
* Save configuration 與 test connection 作為分離操作。
* Test connection state 作為診斷狀態，不作為 configure state。
* Runtime connection state log，用於記錄實際 upload/search/feedback 等 runtime provider 呼叫結果。
* LLM-dependent workflows 的 blocked/unblocked 行為，主要依據 active provider/model、`.env` secret 可讀性與 runtime connection state。
* UI design reference 以 `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html` 為主。

### Out of Scope

* 不在 objective 階段拆分 implementation tasks。
* 不直接修改 source code、test code、API schema 或 database schema。
* 不在 objective 階段實作 provider client。
* 不在 objective 階段固定 OpenAI、Claude、Ollama 的完整精確模型名稱清單。
* 不在 objective 階段定義 model list 更新排程、cache policy 或 provider discovery protocol 細節。
* 不在 objective 階段定義 runtime connection log 的資料表 schema、retention policy 或索引策略。
* 不將一般 user model selection 納入範圍。

---

## 4. Constraints

| Type | Constraint |
| ---- | ---------- |
| Traceability | 此 objective 必須維持 `g01` -> `i01` -> `o01` 的單一 artifact chain。 |
| Status | 已於 2026-08-31 由使用者明確指示標記為 `confirmed`；原先「等待其他模型 review」的前提條件已由使用者主動解除，不再適用。 |
| Provider | 初始 provider families 必須包含 OpenAI、Claude、Ollama。 |
| Authorization | LLM provider/model 設定為 admin-only global configuration；一般 user 不可選擇模型。 |
| Model Separation | Generation model 與 embedding model 必須分開設定。 |
| Model List | Per-provider model list / allowlist 管理在範圍內，且需支援 static defaults、admin-maintained entries、provider discovery、Ollama local discovery。 |
| Secret Handling | Provider secret configuration 保存在 `.env`；admin UI 不應顯示或編輯 secret 原文。 |
| Configuration | Save configuration 與 test connection 是分離操作；provider 無法連線時仍可保存 configuration。 |
| State | 系統不保存 configure state；未測試或測試失敗只代表 test connection state。 |
| Runtime Logging | 系統需要 runtime connection state log，因為 test connection 成功後 runtime connection 仍可能失敗。 |
| Blocking | 沒有有效 LLM configuration 時，upload/search workflows 與其他 LLM-dependent workflows 應整體 blocked。 |
| Blocking Basis | Blocked/unblocked 主要依據 active provider/model、`.env` secret 可讀性與 runtime connection state。 |
| UI | `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html` 是主要 UI design reference。 |
| UI Reference | `docs/design/zh-tw/smtp_settings.html` 只作為 admin connection settings / test connection 的次要相近模式參考。 |

---

## 5. Success Criteria

* [ ] Specification 能追溯到 `g01`、`i01`、`i04` objective interview，以及 `i02` Q1 的 provider expansion approval。
* [ ] SRS 明確定義 admin-only 全域 LLM settings，且一般 user 不可選擇 provider 或 model。
* [ ] SRS 明確區分 generation model 與 embedding model configuration。
* [ ] SRS 明確定義 OpenAI、Claude、Ollama 三個初始 provider families。
* [ ] SRS 明確定義 `.env` secret configuration 的需求與 admin UI 不顯示 secret 原文的限制。
* [ ] SRS 明確定義 save configuration 與 test connection 是分離操作，且無法連線時仍可保存 configuration。
* [ ] SRS 明確定義 test connection state 只作為診斷狀態，不作為 configure state。
* [ ] SRS 明確定義 runtime connection state log 的使用情境與可觀察行為。
* [ ] SRS 明確定義 LLM-dependent workflows blocked/unblocked 的行為與判定基礎。
* [ ] SRS/SDS/CAS/CIS/CSS/STS 能以此 objective 作為共同上游，不需要重新定義 objective 範圍。
* [ ] UI 規格與後續實作能對齊 `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html`，或在 specification 中明確記錄設計差異。
* [x] 後續 task splitting 前，本 objective 已完成 review（`/adc-review objective o01`，approved），並由使用者決定改為 `confirmed`。

---

## 6. Open Questions

| # | Question | Owner | Status |
| --- | -------- | ----- | ------ |
| 1 | 其他模型 review 是否接受此 draft objective，或需要調整 scope/constraints/success criteria？ | Human / reviewer model | resolved（`/adc-review objective o01` 已 approved、無 finding；使用者其後表示不再等待此條件） |
| 2 | Objective review 後是否將 `o01` 從 `draft` 更新為 `confirmed`？ | Human | resolved（使用者已明確指示標記為 confirmed，見 §7） |

---

## 7. Confirmation

**Confirmed by:** user
**Confirmed at:** 2026-08-31

> Signature: 使用者於 `/adc-review objective o01`（approved, no findings）之後明確指示直接標記為
> `confirmed`，並表示不再等待 §4/§6 原先記錄的「其他模型 review」條件。此決定解除本文件
> §6 Open Question #1 與 #2。
