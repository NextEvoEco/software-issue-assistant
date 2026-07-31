# Objective：Issue Trace 問答對話

**識別碼：** o04-issue-trace-conversation
**版本：** V4
**日期：** 2026-07-30
**狀態：** 進行中（t01-t10 QA 複驗均有未達項目）
**Interview 參考：** `.devflow/interview/q04-issue-trace-conversation.md`
**UI 設計參考：**

- `.devflow/design/README.md`
- `.devflow/design/Issue Trace Search.html`

---

## 1. 目標

讓已登入使用者能在 Issue Trace Search 以對話方式描述支援問題；系統先判定問題
上下文是否足夠，必要時提出澄清，足夠時檢索已解析及索引的文件，回傳具有固定
Trace tree、來源 evidence、citation、confidence 與 similarity 的結構化答案，
並以安全方式處理低信心、缺少欄位及無結果情境。

## 2. 背景

此 Objective 依賴 `g03-file-upload-and-list` 建立的文件、segments 與索引。它把
Problem Trace 方法落實為使用者可操作的對話流程，但不包含 `g05-knowledge-feedback`
負責的 rating、AI self-assessment、feedback persistence 及 New Issue。

## 3. 範圍

### 範圍內

- private `/` Issue Trace Search route、app shell、sticky header/chat/composer。
- frontend session 內的 messages 與對話上下文組裝。
- problem determination 與最小問題上下文判斷。
- 有針對性的 `clarifying` response 與後續回答流程。
- 已索引 Software Issue segments 的 evidence-first retrieval。
- `clarifying`、正常答案、`lowConfidence`、`no_results` response contract。
- 固定 Trace tree：
  - `RESOLUTION`：solution、workaround、verification、affected_version、fixed_version。
  - `DETERMINATION · Problem`：problem_description、observed_symptoms、
    special_environment、dependencies。
  - `DETERMINATION · Diagnosis`：problem_determination_method、candidate_causes、
    excluded_causes、confirmed_cause。
- 每項 evidence 的來源檔案、locator/citation、confidence 與 similarity 呈現。
- trace 展開／收合、低信心 warning、空欄位 placeholder。
- no-results 的 Upload files 與 Rephrase query actions。
- streaming、取消、錯誤與 retry 等對話基本狀態；實際 transport 沿用技術基線。
- light/dark、responsive、Chrome/Edge、鍵盤與 WCAG 2.1 AA 驗證。

### 範圍外

- 檔案上傳、解析、索引與列表。
- backend 持久化個人 conversation history。
- rating panel、AI self-assessment、feedback storage。
- New Issue modal 或 issue creation API。
- adaptive ranking、權重調整、自動學習及 multi-agent。
- unsupported claim、無 citation 合成與 frontend confidence 判定。

## 4. 限制

| 類型             | 限制                                                                                  |
| ---------------- | ------------------------------------------------------------------------------------- |
| 使用者           | 僅已登入使用者可存取；資料檢索遵守既有 ownership 規則                                 |
| 前置功能         | `g03-file-upload-and-list` 的成功解析與索引能力                                       |
| 對話狀態         | frontend 維護當前上下文；backend 預設無狀態                                           |
| Grounding        | 每項診斷資訊必須有 evidence/citation；缺少資訊必須明示                                |
| Response         | backend 決定 response type、confidence 與結果；frontend 只渲染                        |
| UI Design        | `.devflow/design/README.md` 與 `Issue Trace Search.html`；不得自行新增 pattern        |
| Scope precedence | Goal 對 rating、assessment、feedback、New Issue 的排除優先於 mockup                   |
| 文件語言         | `.devflow/` 工件使用繁體中文，`.devflow/status.md` 使用 English；`docs/` 使用 English |

## 5. 成功標準

- [ ] 已登入使用者可輸入、送出問題並看到 request/stream/error/cancel/retry 狀態。
- [ ] 資訊不足時只回傳有針對性的 clarification；足夠後才開始 retrieval。
- [ ] frontend 可把當前對話上下文送至 backend，backend 不持久化個人 history。
- [ ] 正常答案嚴格依固定三群、13 欄位順序呈現，空欄位有 placeholder。
- [ ] 每項非空答案均有 source、evidence locator/citation 與 confidence；retrieval
      結果包含 similarity。
- [ ] `lowConfidence` 由 backend 判定，UI 顯示 warning 且 trace 預設收合。
- [ ] `no_results` 不合成答案，並提供 Upload files 與 Rephrase query。
- [ ] 非 owner evidence 不會進入 retrieval、API response 或 UI。
- [ ] rating、AI self-assessment、feedback 與 New Issue 不會出現在此版本。
- [ ] light/dark、responsive、Chrome/Edge、keyboard、focus、contrast 與 WCAG 2.1 AA
      驗證通過，且符合兩份 UI 設計參考。
- [ ] deterministic backend、frontend 與 E2E quality gates 全部通過。

## 6. 開放問題

| #   | 問題                                                                                     | 負責人    | 狀態                                                                 |
| --- | ---------------------------------------------------------------------------------------- | --------- | -------------------------------------------------------------------- |
| 1   | 是否存在未定義的 transport/provider/retrieval architecture？若有，另開 technical round。 | Architect | resolved：實作前依 technical context 檢查，不在本 Objective 自行決定 |

## 7. 確認

**確認者：** 使用者
**確認時間：** 2026-07-30

> Signature：使用者指定 Goal 與 UI 設計並要求直接產生完整 Intent、Interview、
> Objective 與 Tasks。
