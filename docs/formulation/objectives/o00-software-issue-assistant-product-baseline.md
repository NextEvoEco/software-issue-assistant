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
  updated: "2026-08-27"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  intent: "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
  interview: "docs/workflow/interviews/i01-i00-software-issue-assistant-product-baseline.md"
  primary: "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
  related:
    - "docs/workflow/interviews/i00-g00-product-goals-roadmap.md"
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
    - "docs/engineering/architecture.md"
    - "docs/engineering/stack.md"
    - "docs/engineering/api.md"
    - "docs/engineering/testing.md"
relations:
  supersedes: []
  superseded_by: null
---

# Objective: Software Issue Assistant Product Baseline

---

## 1. Goal

交付 Software Issue Assistant 的完整產品需求基線，讓後續 SRS、SDS、STS、CAS、CIS、CSS、task decomposition、implementation 與 verification 都能追溯到同一個已澄清的產品版本範圍。

此 objective 現在值得建立，因為 goal 與 intent 已確認產品方向、UI 契約、RAG 欄位模型、刪除保留政策、評分規則與完整版本範圍；下一步需要一個可交接給 specification generation 的 objective 邊界。

---

## 2. Background

Software Issue Assistant 是面向 FAE、CTS 與技術支援工程師的 AI 輔助軟體支援諮詢系統。產品核心流程是上傳支援文件、解析並索引內容、以問題為中心進行多輪澄清與檢索、產生具來源追溯的結構化 Problem Trace Answer，並透過使用者回饋與 New Issue 補充資料持續改善知識庫。

本 objective 承接 `g00-product-goals-roadmap` 與 `i00-software-issue-assistant-product-baseline`。使用者已明確選擇完整產品版本作為下一個 requirement objective，implementation phases 則延後到 task decomposition 再拆分。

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

### Out of Scope

* 不拆分 implementation phases；階段拆分保留給 task decomposition。
* 不建立 task、source code、test code 或 evidence。
* 不定義具體 API endpoint、資料表 schema、向量 collection schema 或元件實作方式。
* 不決定實際 dependency version、部署腳本、CI/CD 實作或 runtime configuration。
* 不擴充超出已確認 goal/intent 的新功能模組。
* 不取代 `docs/design/` 的視覺細節或 `docs/engineering/` 的工程文件。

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

---

## 6. Open Questions

| #   | Question                                                                                                                | Owner      | Status   |
| --- | ----------------------------------------------------------------------------------------------------------------------- | ---------- | -------- |
| 1   | None. Intent unknowns were resolved by `docs/workflow/interviews/i01-i00-software-issue-assistant-product-baseline.md`. | Human / AI | resolved |

---

## 7. Confirmation

**Confirmed by:** user
**Confirmed at:** 2026-08-27

> Signature: Confirmed via explicit selection in interactive session — user approved this Objective as-is (full product baseline scope: Auth, Settings, Files, Search, Feedback; confirmed technical constraints; RAG 15-field model; retention/rating/AI-self-review policies), clearing the way for task execution to begin per `docs/workflow/tasks/o00/plan.md`.
