---
meta:
  type: intent
  id: "i00-software-issue-assistant-product-baseline"
  title: "Software Issue Assistant Product Baseline"
  track: "requirement"
  status: "draft"
  author: human user
  generate: AI Model
  owner_role: "product-manager"
  source: "goal + interview"
  created: "2026-08-26"
  updated: "2026-08-26"
refs:
  goal: "docs/formulation/goals/g00-product-goals-roadmap.md"
  interview: "docs/formulation/interviews/i01-i00-software-issue-assistant-product-baseline.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  design:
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
    - "docs/design/feedback_history.html"
    - "docs/design/components.html"
    - "docs/design/ui-components.md"
  tech:
    - "docs/engineering/architecture.md"
    - "docs/engineering/stack.md"
    - "docs/engineering/api.md"
    - "docs/engineering/testing.md"
relations:
  supersedes: []
  superseded_by: null
---

# Intent: Software Issue Assistant Product Baseline

---

## 1. Original Request

> 將已澄清的 Software Issue Assistant 產品願景、功能需求、技術堆疊、RAG 欄位模型、UI 設計契約與下游規劃整理成可延續的一條產品基線，作為後續 objective、specification 與 implementation 的共同來源。

---

## 2. Motivation

Software Issue Assistant 需要讓 FAE、CTS 與技術支援工程師能以問題為中心完成支援診斷：上傳文件、檢索相關案例、回答澄清問題、取得有來源支持的結構化答案，並透過回饋與補充票持續改善知識庫。

此 intent 的目的，是把 g00 中已確認的完整產品方向收斂為一個可往下產生 objective 的需求意圖，讓後續工作能依相同產品基線拆分、驗證與實作，而不在不同文件間重複解讀需求。

---

## 3. Known Constraints

- 系統定位為 OSS 自主託管產品，需維持本地優先與低部署複雜度。
- 前端技術方向為 React + TypeScript SPA。
- 後端技術方向為 Python 3.12 + FastAPI REST API。
- 結構化資料、工作階段、稽核日誌與應用資料使用 SQLite。
- 向量檢索使用 ChromaDB。
- AI 與 embedding 預設使用 OpenAI API。
- 工作階段使用 JWT，避免引入 Redis。
- 郵件服務由使用者自行設定 SMTP。
- 權限模型支援單一角色：`admin` 與 `user`。
- 所有受保護 API 必須在後端強制檢查權限，不能只依賴前端隱藏 UI。
- RAG 固定使用 15 個欄位，並依 `Problem Profile`、`Cause & Scope`、`Resolution` 三分類呈現。
- RAG 欄位覆蓋度在檔案詳情、Upload Ready、Search Answer、New Issue 與 Feedback History 中需使用一致的綠色/灰色狀態語意。
- 搜尋流程採多輪澄清，澄清深度不限制輪數，以補齊足夠 RAG 欄位為目標。
- 使用者可跳過澄清並直接搜尋。
- 答案信心度以檢索片段平均相似度與結果數量加權計算；平均相似度低於 `0.6` 時顯示低信心警告。
- 後端不保存使用者對話歷史；前端需隨請求帶入足夠對話上下文。
- 回饋與 New Issue 流程需保留來源查詢、答案、Problem Trace 與連結證據。
- 已確認 UI 設計契約位於 `docs/design/`，相關畫面與 shared token 文件需作為 UI 實作依據。
- 技術背景與寫作基線位於 `docs/engineering/`。
- 檔案刪除採軟刪除，提供 30 天可恢復窗口。
- 已刪除檔案的索引內容與檔案內容在 90 天後清除。
- 使用者評分以 5 星半星輸入，內部換算為 10 分制。
- AI 自評各維度採 0-10 分，Feedback History 與分析報表直接使用 10 分制平均。
- 下一個 requirement objective 採完整產品版本範圍，階段拆分延後到 task decomposition。

---

## 4. Unknowns

None.

---

## 5. Notes

本 intent 只描述產品基線意圖，不拆分版本、不制定任務、不決定 API 或資料表細節。後續 objective 應承接完整產品版本範圍，並將階段拆分留到 task decomposition。
