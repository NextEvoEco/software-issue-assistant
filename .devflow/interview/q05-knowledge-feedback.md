# Interview：知識回饋

**識別碼：** q05-knowledge-feedback
**Intent 參考：** `.devflow/intent/i05-knowledge-feedback.md`
**Goal 參考：** `.devflow/goal/g05-knowledge-feedback.md`
**日期：** 2026-07-30
**狀態：** confirmed

---

## 1. 訪談目標

確認回饋出現條件、輸入限制、AI 自評時機、資料追溯、New Issue 快照內容與
不自動學習的邊界，使需求可直接形成 Objective 與 Tasks。

本紀錄由已確認 Goal、指定 UI design 及使用者要求直接產生完整 artifacts 的指示
整理，不增加來源未支持的產品能力。

## 2. 問題與答案

### Q1：哪些回答顯示 Rating panel？

- **原因：** 避免在不適用狀態收集誤導回饋。
- **狀態：** resolved
- **答案：** 只顯示於 supported Issue Trace Answer；clarifying 與 no-results
  不顯示。
- **來源：** Goal 與 UI design

### Q2：使用者能提交哪些回饋？

- **原因：** 定義資料與驗證契約。
- **狀態：** resolved
- **答案：** 1–10 分（由五顆星的 half-star hit zones 映射）、六種快速標籤及
  最多 500 字的選填評論。
- **來源：** UI design

### Q3：什麼時候可以提交？

- **原因：** 避免沒有品質訊號的空回饋。
- **狀態：** resolved
- **答案：** 至少選擇一個 rating 後才啟用 Submit Feedback；提交後顯示
  thank-you state。
- **來源：** Goal 與 UI design

### Q4：AI self-assessment 何時產生？

- **原因：** 避免拖慢主要回答流程。
- **狀態：** resolved
- **答案：** 使用者成功提交回饋後非同步觸發，不在主要 answer generation
  critical path 上執行。
- **來源：** Goal

### Q5：AI self-assessment 包含什麼？

- **原因：** 固定品質模型與 UI contract。
- **狀態：** resolved
- **答案：** overall score、relevance、accuracy、completeness、traceability、
  actionability，以及可顯示的 rating notes。
- **來源：** Goal 與 UI design

### Q6：回饋如何追溯？

- **原因：** 支援稽核、資料權限與後續人工分析。
- **狀態：** resolved
- **答案：** 保存 user、answer/query reference、rating、tags、comment、
  self-assessment result/status、created/updated timestamps。
- **來源：** Goal

### Q7：是否允許重複提交？

- **原因：** 避免雙擊或 retry 建立重複品質訊號。
- **狀態：** resolved
- **答案：** 同一使用者對同一 answer 只保留一筆有效回饋；重送須具冪等性，
  UI 提交後進入已提交狀態。
- **來源：** Goal 的可稽核要求與 UI thank-you state

### Q8：何時可以建立 New Issue？

- **原因：** 定義 modal 入口及 source context。
- **狀態：** resolved
- **答案：** supported Issue Trace Answer 可開啟 New Issue modal；建立來源是
  當前 query、answer 與 matched evidence。
- **來源：** Goal 與 UI design

### Q9：New Issue 保存哪些內容？

- **原因：** 確保未解案例可以後續處理。
- **狀態：** resolved
- **答案：** title、type、severity、status、read-only source、固定 13 個
  Problem Trace fields、原 query/answer reference 與 evidence links。
- **來源：** Goal 與 UI design

### Q10：預填欄位是否可以編輯？

- **原因：** UI mockup 顯示表單，需要明確互動。
- **狀態：** resolved
- **答案：** metadata 與 13 fields 可由使用者檢閱及調整；source reference
  read-only，evidence links 不得因文字編輯而失去。
- **來源：** UI design

### Q11：Issue 建立成功如何回應？

- **原因：** 定義成功狀態與追蹤 ID。
- **狀態：** resolved
- **答案：** 回傳穩定 issue identifier（例如 `ISS-…`），關閉 modal，顯示
  created-and-added-to-log toast，並保留對原 answer/evidence 的連結。
- **來源：** Goal 與 UI design

### Q12：回饋是否自動改變 retrieval？

- **原因：** 防止未經治理的自我學習。
- **狀態：** resolved
- **答案：** 不會；本版本只收集與保存訊號，不調整 weights、ranking 或
  knowledge content。
- **來源：** Goal

### Q13：資料權限為何？

- **原因：** 回饋、答案及 issue 含使用者上下文。
- **狀態：** resolved
- **答案：** 僅 answer owner 可提交或查看其 feedback 並由該 answer 建立 issue；
  evidence 權限沿用來源文件 ownership，管理權限另依既有 RBAC。
- **來源：** Goal 與既有安全基線

### Q14：是否重新實作 g04 對話流程？

- **原因：** 防止 scope 重複。
- **狀態：** resolved
- **答案：** 不重新定義；g05 只擴充 supported answer 的 feedback、
  self-assessment 與 New Issue。
- **來源：** Goal

## 3. 已釐清限制

- frontend 不自行產生 AI assessment；只顯示 backend result/status。
- feedback submission 與 issue creation 必須冪等且可稽核。
- comment 長度與 tags 需前後端一致驗證。
- Issue 保存當下的結構化快照與 evidence links，不反向改寫原 answer。
- 自評失敗不得使已成功保存的使用者回饋遺失；應呈現可恢復狀態。
- UI 必須完整支援 modal focus trap、Esc、keyboard、contrast 與 responsive。

## 4. 剩餘未知

目前沒有 product-level unknown。背景工作 transport、provider retry 及資料庫細節
若現有 technical context 未涵蓋，應另開 `a{NN}` technical interview。

## 5. 訪談結論

需求已足夠明確，可以建立 confirmed Objective 並進行 task splitting。使用者指定
Goal、UI 設計及完整輸出清單，視為對本來源式訪談結論的確認。
