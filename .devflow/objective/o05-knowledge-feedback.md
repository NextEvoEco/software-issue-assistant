# Objective：知識回饋

**識別碼：** o05-knowledge-feedback
**版本：** V5
**日期：** 2026-07-30
**狀態：** needs-follow-up
**Interview 參考：** `.devflow/interview/q05-knowledge-feedback.md`
**UI 設計參考：**

- `.devflow/design/README.md`
- `.devflow/design/Issue Trace Search.html`

---

## 1. 目標

在 g04 supported Issue Trace Answer 上加入可稽核的知識回饋流程：使用者提交
rating、tags 與選填 comment 後，系統非同步產生多維度 AI self-assessment；
使用者亦可將當前 query、answer、固定 Problem Trace fields 與 evidence links
轉成可追蹤的結構化 Issue。所有訊號只保存供後續人工分析，不自動改變 retrieval。

## 2. 背景

g04 解決 grounded conversation 與 Trace Answer；g05 承接其刻意排除的品質回饋、
AI 自評與 New Issue。此版本建立 knowledge gap 的收集與追溯能力，但不建立
自動學習或企業審批流程。

## 3. 範圍

### 範圍內

- supported answer 專用 Rating panel；clarifying/no-results 不顯示。
- 五顆星 half-star 操作映射 1–10 分。
- 六種 feedback tags、最多 500 字 comment、Submit disabled/processing/error/
  thank-you states。
- owner-scoped feedback persistence、answer/query reference、timestamps 與 audit。
- feedback 成功後非同步觸發 AI self-assessment。
- overall、relevance、accuracy、completeness、traceability、actionability 與 notes。
- self-assessment pending/success/failure/retry presentation。
- New Issue 入口及 640px dialog。
- metadata：title、type、severity、status、read-only source。
- 固定 13 個 Problem Trace fields 預填、檢閱及調整。
- query/answer snapshot、evidence links、stable issue ID 與 success toast。
- light/dark、responsive、Chrome/Edge、keyboard、focus trap 與 WCAG 2.1 AA。

### 範圍外

- 重新實作 g04 chat、clarification、retrieval 或 Trace tree。
- 檔案 ingestion/list。
- feedback-driven weight/ranking adjustment。
- adaptive learning、human-confirmed learning loop、issue approval workflow。
- enterprise ticket-system integration。
- 修改原始 answer、segments、evidence 或 knowledge index。

## 4. 限制

| 類型          | 限制                                                                  |
| ------------- | --------------------------------------------------------------------- |
| 前置功能      | `o04/t10-conversation-validation` completed                           |
| 顯示條件      | Rating/New Issue 僅適用 supported answer                              |
| Rating        | 1–10；未選擇前不可提交                                                |
| Comment       | 選填，最多 500 字；前後端一致驗證                                     |
| AI assessment | feedback 保存後才非同步執行，不阻塞主要回答                           |
| Traceability  | feedback/issue 保存 answer、query、user、evidence 及 audit references |
| Learning      | 僅收集訊號，不自動調整 retrieval 或知識                               |
| Security      | owner-only access；evidence 權限沿用來源 ownership/RBAC               |
| UI Design     | `.devflow/design/README.md` 與 `Issue Trace Search.html`              |
| 文件語言      | `.devflow/` 使用繁體中文，status 使用 English；`docs/` 使用 English   |

## 5. 成功標準

- [x] Rating panel 只出現在 supported answer，且未選 rating 無法提交。
- [x] 1–10 rating、六種 tags、500 字 comment 與所有驗證狀態正確。
- [x] 重複點擊或 retry 不產生多筆有效 feedback。
- [x] feedback 保存後才觸發 AI assessment，assessment 失敗不遺失 user feedback。
- [x] overall 與五個固定品質維度、notes 可持久化並正確顯示。
- [x] feedback 與 assessment 可追溯至 owner、query、answer、evidence 與 timestamps。
- [x] New Issue 可預填並保存 metadata、13 fields、source snapshot 與 evidence links。
- [x] issue 建立具冪等性、stable ID、成功 toast 與原 answer navigation reference。
- [x] 跨使用者無法讀寫 feedback、assessment、issue 或 evidence。
- [x] feedback 不會改變 retrieval weights、ranking、segments 或原答案。
- [ ] Rating、assessment、modal、toast 的 light/dark、responsive、Chrome/Edge、
      keyboard、focus、contrast 與 WCAG 2.1 AA 驗證通過。
- [ ] deterministic backend、frontend 與 E2E quality gates 全部通過。

## 6. 開放問題

| #   | 問題                                                             | 負責人    | 狀態                                                 |
| --- | ---------------------------------------------------------------- | --------- | ---------------------------------------------------- |
| 1   | self-assessment background transport/provider 是否已有技術決策？ | Architect | resolved：沿用技術基線；若缺少則另開 technical round |

## 7. 確認

**確認者：** 使用者
**確認時間：** 2026-07-30

> Signature：使用者指定 Goal 與 UI 設計並要求直接產生完整 Intent、Interview、
> Objective 與 Tasks。
