# Intent：知識回饋

**識別碼：** i05-knowledge-feedback
**日期：** 2026-07-30
**狀態：** clarified
**來源：** `.devflow/goal/g05-knowledge-feedback.md` 與使用者指定 UI 設計

---

## 1. 原始需求

> 依據 `goal/g05-knowledge-feedback.md` 與
> `design/Issue Trace Search.html`，建立 Intent、Interview、Objective 與完整 Tasks。

產品需求是讓使用者能針對支援的 Issue Trace Answer 提交評分、標籤及評論；
提交後系統產生可解釋的 AI 品質自評，並允許把弱答案或未解案例轉成保留查詢、
答案、Problem Trace 欄位與 evidence links 的結構化 Issue。

## 2. 動機

Issue Trace Conversation 能提供 grounded answer，但若缺少品質訊號與未解案例承接
機制，團隊無法辨識答案的實際價值，也難以把不足答案轉為可處理的知識缺口。
本需求要建立可稽核的回饋與 Issue capture，同時刻意不讓回饋自動改變 retrieval，
避免未經確認的學習污染結果。

## 3. 已知限制

- UI 以 `.devflow/design/README.md` 與
  `.devflow/design/Issue Trace Search.html` 為 authoritative contract。
- 本功能依賴 `g04-issue-trace-conversation` 的 supported Issue Trace Answer。
- Rating panel 不出現在 clarification 或 no-results。
- 使用者必須先選擇 rating 才能提交；comment 為選填且最多 500 字。
- 使用者提交後才觸發 AI self-assessment，不得拖慢主要回答。
- AI self-assessment 包含 overall 與 relevance、accuracy、completeness、
  traceability、actionability。
- feedback 與 issue 必須保存 ownership、answer/query reference、evidence links
  與 audit timestamps。
- 收集的品質訊號不得自動調整檢索權重或啟用 adaptive learning。

## 4. 待確認事項

目前沒有阻擋 Objective 或 task splitting 的產品問題。若 AI self-assessment 的
background execution、retry 或 provider 邊界未在技術基線定義，應另開 technical
round，不在本需求軌自行決定。

## 5. 備註

Interview 依使用者指定的編號規則使用 `q05`。本 Intent 不重新定義 g04 的聊天、
clarification、retrieval 或 Trace tree。
