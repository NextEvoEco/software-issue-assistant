---
meta:
  type: objective
  id: "o00-software-issue-assistant-product-baseline"
  title: "Software Issue Assistant Product Baseline"
  track: "requirement"
  status: "confirmed"
  author: human user
  generate: AI Model
  owner_role: "product-manager"
  source: "goal + intent + interview"
  created: "2026-08-26"
  updated: "2026-09-02"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  intent: "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
  interview:
    - "docs/workflow/interviews/i01-i00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md"
  primary: "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
  related:
    - "docs/workflow/interviews/i00-g00-product-goals-roadmap.md"
    - "docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md"
    - "docs/design/login.html"
    - "docs/design/logout_confirmation.html"
    - "docs/design/account_locked.html"
    - "docs/design/forbidden.html"
    - "docs/design/user_management.html"
    - "docs/design/audit_log.html"
    - "docs/design/smtp_settings.html"
    - "docs/design/personal_settings.html"
    - "docs/design/file_upload.html"
    - "docs/design/file_list.html"
    - "docs/design/issue_trace_chat.html"
    - "docs/design/chat_history.html"
    - "docs/design/feedback_history.html"
    - "docs/design/components.html"
    - "docs/design/ui-components.md"
    - "docs/design/llm_settings.html"
    - "docs/design/zh-tw/llm_settings.html"
    - "docs/design/zh-tw/smtp_settings.html"
    - "docs/engineering/architecture.md"
    - "docs/engineering/stack.md"
    - "docs/engineering/api.md"
    - "docs/engineering/testing.md"
relations:
  supersedes:
    - "docs/formulation/objectives/o01-llm-connection-model-configuration.md"
  superseded_by: null
---

# Objective: Software Issue Assistant Product Baseline

---

## 1. Goal

交付 Software Issue Assistant 的完整產品需求基線，讓後續 SRS、SDS、STS、CAS、CIS、CSS、task decomposition、implementation 與 verification 都能追溯到同一個已澄清的產品版本範圍。

涵蓋 LLM 連線與模型設定範圍：admin 可管理全域 LLM provider、generation model、embedding model 與 per-provider model list / allowlist；系統可分離保存設定與測試連線、讀取 `.env` secret、記錄 runtime connection state log，並在缺少可用 LLM 連線時整體阻擋 LLM-dependent workflows。

此 objective 現在值得建立，因為 goal 與 intent 已確認產品方向、UI 契約、RAG 欄位模型、刪除保留政策、評分規則、LLM 設定需求與完整版本範圍；下一步需要一個可交接給 specification generation 的 objective 邊界。

---

## 2. Background

Software Issue Assistant 是面向 FAE、CTS 與技術支援工程師的 AI 輔助軟體支援諮詢系統。產品核心流程是上傳支援文件、解析並索引內容、以問題為中心進行多輪澄清與檢索、產生具來源追溯的結構化 Problem Trace Answer，並透過使用者回饋與 New Issue 補充資料持續改善知識庫。

本 objective 承接 `g00-product-goals-roadmap` 與 `i00-software-issue-assistant-product-baseline`。使用者已明確選擇完整產品版本作為下一個 requirement objective，implementation phases 則延後到 task decomposition 再拆分。

LLM 設定部分：`g01-llm-connection-model-configuration`（已合併進 g00）與 `i01-llm-connection-model-configuration`（已合併進 i00）已 confirmed，確認系統需要補上 LLM connection setup、supported models 與 connection method，初始 provider families 為 OpenAI、Claude、Ollama，模型設定由 admin 全域管理，generation model 與 embedding model 必須分開設定。此部分由 `docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md` 產生。

---

## 3. Scope

### In Scope

* 定義完整產品版本的需求交付邊界，涵蓋 Auth、Settings、Files、Search、Feedback 五大功能區。
* 保留 RAG 15 欄位模型與 `Problem Profile`、`Cause & Scope`、`Resolution` 三分類呈現規則。
* 要求檔案解析、Upload Ready、檔案詳情、Search Answer、New Issue、Feedback History 使用一致的欄位覆蓋度語意。
* 要求登入、登出確認、帳號鎖定、禁止存取、使用者管理、稽核日誌、SMTP 設定、個人設定、檔案上傳、檔案列表、Issue Trace Chat、Chat History、Feedback History 與共享元件遵循既有 `docs/design/` 契約。
* 定義 OSS 自主託管、本地優先、React + TypeScript SPA、FastAPI REST API、SQLite、ChromaDB、OpenAI API、JWT、使用者自配 SMTP 的產品約束。
* 要求後端對受保護 API 強制權限檢查，支援 `admin` 與 `user` 單一角色模型。
* 要求檔案刪除採軟刪除，提供 30 天可恢復窗口，並在 90 天後清除已刪除檔案的索引內容與檔案內容。
* 要求搜尋澄清流程不限制輪數，品質優先，且允許使用者跳過澄清。
* 要求答案信心度以檢索片段平均相似度與結果數量加權計算，平均相似度低於 `0.6` 顯示低信心警告。
* 要求使用者評分以 5 星半星輸入，內部換算為 10 分制；AI 自評各維度使用 0-10 分。
* 要求後續 specification 能從此 objective 產生 SRS，並可再展開 SFR、SNFR、SBA、SDS、CAS、CIS、CSS、STS。
* Admin-facing LLM settings UI/API 行為。
* 從 `.env` 讀取 provider secret configuration 的需求。
* OpenAI、Claude、Ollama 三個初始 provider families 的全域設定能力。
* Generation model 與 embedding model 的分離設定。
* Per-provider model list / allowlist 管理能力，需涵蓋 static defaults、admin-maintained entries、provider discovery 與 Ollama local discovery。
* Save configuration 與 test connection 作為分離操作。
* Test connection state 作為診斷狀態，不作為 configure state。
* Runtime connection state log，用於記錄實際 upload/search/feedback 等 runtime provider 呼叫結果。
* LLM-dependent workflows 的 blocked/unblocked 行為，主要依據 active provider/model、`.env` secret 可讀性與 runtime connection state。
* UI design reference 以 `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html` 為主。

### Out of Scope

* 不拆分 implementation phases；階段拆分保留給 task decomposition。
* 不建立 task、source code、test code 或 evidence。
* 不定義具體 API endpoint、資料表 schema、向量 collection schema 或元件實作方式。
* 不決定實際 dependency version、部署腳本、CI/CD 實作或 runtime configuration。
* 不擴充超出已確認 goal/intent 的新功能模組。
* 不取代 `docs/design/` 的視覺細節或 `docs/engineering/` 的工程文件。
* 不在 objective 階段固定 OpenAI、Claude、Ollama 的完整精確模型名稱清單。
* 不在 objective 階段定義 model list 更新排程、cache policy 或 provider discovery protocol 細節。
* 不在 objective 階段定義 runtime connection log 的資料表 schema、retention policy 或索引策略。
* 不將一般 user model selection 納入範圍。

---

## 4. Constraints

| Type         | Constraint                                                                                                           |
| ------------ | -------------------------------------------------------------------------------------------------------------------- |
| Product      | 產品必須服務 FAE、CTS 與技術支援工程師的支援診斷、知識檢索與回饋改善流程。                                           |
| Scope        | 本 objective 採完整產品版本範圍，phase split 只在 task decomposition 階段進行。                                      |
| Deployment   | 系統定位為 OSS 自主託管、本地優先，應避免引入非必要外部基礎設施。                                                    |
| Frontend     | 前端基線為 React + TypeScript SPA。                                                                                  |
| Backend      | 後端基線為 Python 3.12 + FastAPI REST API。                                                                          |
| Storage      | SQLite 保存結構化資料、工作階段、稽核日誌與應用資料；ChromaDB 保存向量檢索資料。                                     |
| AI           | OpenAI API 作為預設 LLM 與 embedding provider。                                                                      |
| Auth         | 工作階段使用 JWT；權限模型為單一角色 `admin` 或 `user`。                                                             |
| Security     | 所有受保護 API 必須在後端強制權限檢查。                                                                              |
| Email        | 郵件功能由使用者自行配置 SMTP，不依賴特定第三方郵件服務。                                                            |
| Retention    | 稽核日誌保留 90 天；已刪除檔案提供 30 天可恢復窗口，90 天後清除檔案內容與索引內容。                                  |
| UI           | UI 實作必須遵循 `docs/design/` 畫面與 `docs/design/ui-components.md` 的元件、狀態、互動、響應式與 WCAG 2.1 AA 要求。 |
| Conversation | 後端不保存使用者對話歷史；前端需在請求中提供足夠上下文。                                                             |
| LLM Provider | 初始 provider families 必須包含 OpenAI、Claude、Ollama。                                                              |
| LLM Auth     | LLM provider/model 設定為 admin-only global configuration；一般 user 不可選擇模型。                                   |
| LLM Model    | Generation model 與 embedding model 必須分開設定。                                                                    |
| LLM List     | Per-provider model list / allowlist 管理在範圍內，需支援 static defaults、admin-maintained entries、provider discovery、Ollama local discovery。 |
| LLM Secret   | Provider secret configuration 保存在 `.env`；admin UI 不應顯示或編輯 secret 原文。                                    |
| LLM Config   | Save configuration 與 test connection 是分離操作；provider 無法連線時仍可保存 configuration。                         |
| LLM State    | 系統不保存 configure state；未測試或測試失敗只代表 test connection state。                                             |
| LLM Logging  | 系統需要 runtime connection state log，因為 test connection 成功後 runtime connection 仍可能失敗。                     |
| LLM Blocking | 沒有有效 LLM configuration 時，upload/search workflows 與其他 LLM-dependent workflows 應整體 blocked。                |
| LLM Block Basis | Blocked/unblocked 主要依據 active provider/model、`.env` secret 可讀性與 runtime connection state。                |
| LLM UI       | `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html` 是主要 UI design reference；`docs/design/zh-tw/smtp_settings.html` 只作為次要相近模式參考。 |

---

## 5. Success Criteria

* [ ] Objective 可完整追溯到 `g00-product-goals-roadmap`、`i00-software-issue-assistant-product-baseline` 與 intent unknowns interview。
* [ ] 後續 SRS 可從本 objective 明確產生，不需要重新判定產品範圍。
* [ ] Auth、Settings、Files、Search、Feedback 五大功能區都有明確的 in-scope 邊界。
* [ ] RAG 15 欄位、三分類與欄位覆蓋度語意可被 SRS 與 UI 驗收條件引用。
* [ ] UI-related specification 可追溯到所有相關 `docs/design/` 畫面與 `docs/design/ui-components.md`。
* [ ] 已確認的刪除保留政策、評分換算規則、AI 自評規則與完整 objective 範圍都出現在 objective 中。
* [ ] 技術基線被記錄為約束，但 API、schema、元件實作與任務拆分仍留給後續 specification 與 task workflow。
* [ ] Open Questions 沒有阻塞 task splitting 的未決項目。
* [ ] SRS 明確定義 admin-only 全域 LLM settings，且一般 user 不可選擇 provider 或 model。
* [ ] SRS 明確區分 generation model 與 embedding model configuration。
* [ ] SRS 明確定義 OpenAI、Claude、Ollama 三個初始 provider families。
* [ ] SRS 明確定義 `.env` secret configuration 的需求與 admin UI 不顯示 secret 原文的限制。
* [ ] SRS 明確定義 save configuration 與 test connection 是分離操作，且無法連線時仍可保存 configuration。
* [ ] SRS 明確定義 test connection state 只作為診斷狀態，不作為 configure state。
* [ ] SRS 明確定義 runtime connection state log 的使用情境與可觀察行為。
* [ ] SRS 明確定義 LLM-dependent workflows blocked/unblocked 的行為與判定基礎。
* [ ] UI 規格與後續實作能對齊 `docs/design/llm_settings.html` 與 `docs/design/zh-tw/llm_settings.html`，或在 specification 中明確記錄設計差異。

---

## 6. Open Questions

| #   | Question                                                                                                                | Owner      | Status   |
| --- | ----------------------------------------------------------------------------------------------------------------------- | ---------- | -------- |
| 1   | None. Intent unknowns were resolved by `docs/workflow/interviews/i01-i00-software-issue-assistant-product-baseline.md`. | Human / AI | resolved |
| 2   | 其他模型 review 是否接受 LLM objective，或需要調整 scope/constraints/success criteria？ | Human / reviewer model | resolved（`/adc-review objective o01` 已 approved、無 finding；使用者其後表示不再等待此條件） |
| 3   | LLM objective review 後是否從 `draft` 更新為 `confirmed`？ | Human | resolved（使用者已明確指示標記為 confirmed） |

---

## 7. Confirmation

**Confirmed by:** spark.tsai@gmail.com
**Confirmed at:** 2026-08-31

> Signature: Confirmed by human user without a formal review pass, so task planning can proceed. Objective content unchanged from the drafted version generated from approved goal, clarified intent, and resolved intent interview.

---

## 8. 合併記錄

- 2026-09-02：將 `o01-llm-connection-model-configuration` 合併進本 objective，原 o01 檔案已刪除。o01 的 downstream specification boundaries、interviews、reviews 保留，其 objective 引用更新為指向本文件。LLM 設定部分的 confirmation 來自使用者於 2026-08-31 對 `/adc-review objective o01` 的 approved 結果後明確指示。
