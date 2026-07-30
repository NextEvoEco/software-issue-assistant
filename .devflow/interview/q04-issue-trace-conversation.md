# Interview：Issue Trace 問答對話

**識別碼：** q04-issue-trace-conversation
**Intent 參考：** `.devflow/intent/i04-issue-trace-conversation.md`
**Goal 參考：** `.devflow/goal/g04-issue-trace-conversation.md`
**日期：** 2026-07-30
**狀態：** confirmed

---

## 1. 訪談目標

確認 Issue Trace Conversation 的觸發條件、對話上下文、回答狀態、證據要求、
UI 範圍與明確排除項目，使 Objective 能直接拆分為可執行任務。

本紀錄由已確認 Goal、指定 UI 設計及使用者要求產生完整 artifacts 的指示整理，
不新增來源未支持的產品決策。

## 2. 問題與答案

### Q1：誰可以使用對話功能？

- **原因：** 決定 route guard 與資料存取邊界。
- **狀態：** resolved
- **答案：** 已登入使用者可以使用 private route 的 Issue Trace Search。
- **來源：** Goal 與 UI design

### Q2：什麼情況先澄清，而不是立即檢索？

- **原因：** 避免在問題資訊不足時猜測。
- **狀態：** resolved
- **答案：** 缺少最小問題層上下文時回傳有針對性的 `clarifying` 問題；取得足夠
  上下文後才觸發檢索。
- **來源：** Goal

### Q3：對話上下文由哪一端維護？

- **原因：** 影響 privacy、request contract 與 history lifecycle。
- **狀態：** resolved
- **答案：** frontend 維護當前對話上下文並隨請求送出；backend 預設無狀態，
  不持久化使用者特定對話歷史。
- **來源：** Goal

### Q4：回答有哪些主要狀態？

- **原因：** 決定 backend discriminated union 與 frontend templates。
- **狀態：** resolved
- **答案：** `clarifying`、正常 Software Issue Assistant answer、
  `lowConfidence` 與 `no_results`。
- **來源：** Goal 與 UI design

### Q5：正常回答應如何組織？

- **原因：** 避免退化成通用 RAG 段落。
- **狀態：** resolved
- **答案：** 以固定 Trace tree 呈現問題、診斷及處置欄位；每個可驗證項目包含
  source、evidence/citation、confidence，相關檢索結果另呈現 similarity。
- **來源：** Goal 與 UI design

### Q6：Trace tree 的欄位與順序是否固定？

- **原因：** 決定 API contract 與 UI component structure。
- **狀態：** resolved
- **答案：** 固定依設計分為 `RESOLUTION`、`DETERMINATION · Problem`、
  `DETERMINATION · Diagnosis`；空欄位顯示明確 placeholder，不得由 frontend
  任意重新分類。
- **來源：** UI design

### Q7：低信心答案如何處理？

- **原因：** 防止使用者誤把候選答案視為已確認結論。
- **狀態：** resolved
- **答案：** 顯示 warning，完整 trace 預設收合，仍保留 sources、confidence、
  similarity 與證據；信心判定由 backend 提供，frontend 不自行計算。
- **來源：** Goal 與 UI design

### Q8：無檢索結果如何處理？

- **原因：** 定義安全失敗與下一步。
- **狀態：** resolved
- **答案：** 回傳 `no_results`，不合成答案；UI 提供前往 `/files/upload` 與
  rephrase query 的動作。
- **來源：** Goal 與 UI design

### Q9：citation 最低要求是什麼？

- **原因：** 確保每項聲明可追溯。
- **狀態：** resolved
- **答案：** 每項回答資訊必須指向來源檔案與可定位 evidence；缺少 evidence 的
  欄位必須明示缺失，不得補寫似真內容。
- **來源：** Goal

### Q10：本版本是否包含回饋及 Issue 建立？

- **原因：** UI mockup 含有下游功能，需要排除 scope ambiguity。
- **狀態：** resolved
- **答案：** 不包含 rating panel、AI self-assessment、feedback storage 與
  New Issue modal；這些由 `g05-knowledge-feedback` 負責。
- **來源：** Goal（優先於 mockup 中的下游示意）

### Q11：本版本是否處理檔案 ingestion？

- **原因：** 保持 goal 邊界。
- **狀態：** resolved
- **答案：** 不處理；依賴 `g03-file-upload-and-list` 提供已解析、已索引文件。
- **來源：** Goal

### Q12：UI 是否可以偏離指定設計？

- **原因：** 明確設計驗收來源。
- **狀態：** resolved
- **答案：** 不可自行偏離；任何 intentional deviation 必須先記錄並由使用者確認。
- **來源：** AGENTS.md 與使用者指定

## 3. 已釐清限制

- 產品對外名稱為 `Software Issue Assistant`；Issue Trace 是功能與方法名稱。
- frontend 只選擇 backend 指定的 response template，不實作信心判定邏輯。
- composer、message stream、clarification、trace expand/collapse、no-results actions
  與 responsive/accessibility 行為皆屬本版本。
- conversation context 僅維持當前 frontend session；backend 不保存個人 history。
- evidence-first、no unsupported claim 與 honest missing fields 是硬性驗收條件。
- g05 的 feedback/new-issue UI 在本版本必須完全不出現。

## 4. 剩餘未知

目前沒有 product-level unknown。Provider/model selection、stream transport、
retrieval implementation 與 context window 策略若現有 technical context 未定義，
應建立新的 `a{NN}` technical interview。

## 5. 訪談結論

需求已足夠明確，可建立 confirmed Objective 並進行 task splitting。使用者要求
直接產生完整 artifacts，視為對上述來源式訪談結論的確認。
