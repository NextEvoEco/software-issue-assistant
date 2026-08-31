---
meta:
  type: goal
  id: "g01-llm-connection-model-configuration"
  title: "LLM 連線與模型設定"
  track: "requirement"
  status: "confirmed"
  author: human user
  generate: AI Model
  owner_role: "project-manager"
  source: "clarified interview"
  created: "2026-08-31"
  updated: "2026-08-31"
refs:
  intent: "docs/formulation/intents/i01-llm-connection-model-configuration.md"
  objective: "docs/formulation/objectives/o01-llm-connection-model-configuration.md"
  primary: "docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md"
  related:
    - "docs/formulation/goals/g00-product-goals-roadmap.md"
    - "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
    - "docs/specs/srs.md"
    - "docs/specs/cas.md"
relations:
  supersedes: []
  superseded_by: null
---

# Goal: LLM 連線與模型設定

---

## 1. Purpose

建立 Software Issue Assistant 的 LLM 連線與模型設定產品目標，讓系統明確支援由 admin 設定全域 AI provider、generation model 與 embedding model，並定義設定儲存、連線測試，以及未具備有效 LLM 設定時的阻擋行為。

---

## 2. Scope

### Covers

* 定義系統一開始支援的 LLM provider families：OpenAI、Claude、Ollama。
* 定義 admin-only global configuration：由 admin 設定全域模型，一般 user 不可自行選擇模型。
* 定義 generation model 與 embedding model 必須分開設定。
* 定義 test connection 功能，讓 admin 可測試 provider connectivity。
* 定義儲存設定與 test connection 是分離操作。
* 定義即使目前無法連線到 provider，也可以保存 LLM configuration。
* 定義沒有有效 LLM configuration 時，LLM-dependent workflows 需整體 blocked。

### Does Not Cover

* 不直接產生 intent、objective、task、source code、spec 或 evidence artifact。
* 不在 goal 階段決定 OpenAI、Claude、Ollama 的精確 model allowlists。
* 不在 goal 階段決定 provider credentials/base URLs 的最終儲存機制。
* 不在 goal 階段決定 saved-but-untested configuration 是否可標記為 active。
* 不在 goal 階段實作 provider client、admin settings UI、API schema 或資料庫 schema。

---

## 3. Confirmed Decisions

* 系統必須補上 LLM connection setup、supported models 與 connection method 的明確設定目標。
* 初始 provider families 為 OpenAI、Claude、Ollama。
* 模型設定由 admin 以全域設定管理；一般 user 不可選擇模型。
* Generation model configuration 與 embedding model configuration 必須分開。
* 系統必須提供 test connection 功能，讓 admin 可隨時測試目前輸入或已保存的設定。
* Save configuration 與 test connection 是兩個分離操作。
* Configuration 可以在 provider 目前無法連線時保存。
* 沒有有效 LLM configuration 時，upload/search workflows 與其他 LLM-dependent workflows 應整體 blocked。
* 此 goal 來自 clarified interview，後續仍應維持 one goal -> one intent -> one objective 的單一 formulation chain。

---

## 4. Artifact Chain

| Stage         | Artifact                             | Path or Status                                                          |
| ------------- | ------------------------------------ | ----------------------------------------------------------------------- |
| Formulation   | Goal                                 | `docs/formulation/goals/g01-llm-connection-model-configuration.md`      |
| Formulation   | Intent                               | `docs/formulation/intents/i01-llm-connection-model-configuration.md`    |
| Formulation   | Objective                            | `docs/formulation/objectives/o01-llm-connection-model-configuration.md` |
| Specification | Functional Requirements              | not yet created                                                         |
| Specification | Functional Requirements Boundary     | not yet created                                                         |
| Specification | Non-Functional Requirements          | not yet created                                                         |
| Specification | Non-Functional Requirements Boundary | not yet created                                                         |
| Specification | Business Analysis                    | not yet created                                                         |
| Specification | Business Analysis Boundary           | not yet created                                                         |
| Specification | SRS                                  | not yet created                                                         |
| Specification | SRS Boundary                         | not yet created                                                         |
| Specification | SDS                                  | not yet created                                                         |
| Specification | SDS Boundary                         | not yet created                                                         |
| Specification | CAS                                  | not yet created                                                         |
| Specification | CAS Boundary                         | not yet created                                                         |
| Specification | CIS                                  | not yet created                                                         |
| Specification | CIS Boundary                         | not yet created                                                         |
| Specification | CSS                                  | not yet created                                                         |
| Specification | CSS Boundary                         | not yet created                                                         |
| Specification | STS                                  | not yet created                                                         |
| Specification | STS Boundary                         | not yet created                                                         |
| Execution     | Tasks                                | not yet created                                                         |
| Execution     | Source Code                          | not yet created                                                         |
| Execution     | Test Code                            | not yet created                                                         |
| Verification  | Test Run                             | not yet recorded                                                        |

---

## 5. Success Condition

* [ ] 系統有明確的 admin-only LLM provider 與模型設定需求。
* [ ] OpenAI、Claude、Ollama 作為初始 provider families 被納入 downstream intent/objective/spec。
* [ ] Generation model 與 embedding model 的設定責任與行為被分開定義。
* [ ] Save configuration 與 test connection 分離的產品行為被規格化。
* [ ] 無有效 LLM configuration 時，LLM-dependent workflows 整體 blocked 的行為被規格化並可測試。
* [ ] 下游 intent 與 objective 仍維持單一 artifact chain，沒有在 goal 產生階段建立 objective。

---

## 6. Notes

本 goal 由 `docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md` 產生。使用者原始回答中的 `Ollma` 已在 interview 中正規化為 `Ollama`。

尚未確定事項保留給後續 intent/objective/specification chain：精確 model allowlists、provider credentials/base URLs 的儲存模式，以及 saved-but-untested configuration 是否可標記為 active。
