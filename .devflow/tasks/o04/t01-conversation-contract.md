# 任務：建立對話與回答契約

**識別碼：** o04/t01-conversation-contract
**檔案：** `.devflow/tasks/o04/t01-conversation-contract.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o03/t10-file-feature-validation`
**複雜度：** L
**預估時間：** 1 天
**狀態：** 進行中（基礎契約已建立，discriminator、額外欄位拒絕與跨端防漂移待補）
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

建立 frontend/backend 共用的 conversation request、message、citation、Trace tree
與 discriminated response contracts，固定四種回答狀態及 13 欄位順序。

## 2. 邊界

### 範圍內

- `clarifying`、normal answer、`lowConfidence`、`no_results` schemas。
- frontend session context payload、sources、confidence、similarity 與 evidence locator。

### 範圍外

- retrieval、generation、API route 與 UI。

## 3. 必須／不得

### 必須

- backend 是 response type 與 confidence 的唯一判定來源。
- contract 能表達空欄位、partial evidence、stream event、cancel/error。

### 不得

- 加入 rating、assessment、feedback 或 issue creation 欄位。
- 在 backend conversation schema 建立個人 history persistence。

## 4. 輸入

| 工件                 | 來源                                                                   |
| -------------------- | ---------------------------------------------------------------------- |
| Objective            | `.devflow/objective/o04-issue-trace-conversation.md`                   |
| UI response contract | `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件                 | 路徑            |
| -------------------- | --------------- |
| Backend schemas      | `src/backend/`  |
| Frontend types/tests | `src/frontend/` |

## 6. 驗收標準

- [ ] 四種 response variants 可由明確 discriminator 驗證；目前只有
      `clarifying | Software Issue Assistant | no_results` 三種 `type`，
      `lowConfidence` 是 answer 內的 boolean flag，尚未由獨立 discriminator
      驗證。
- [x] 固定三群、13 欄位、citation、confidence、similarity 與 empty state
      可完整表達。
- [ ] contract tests 證明 g05 欄位不存在，且 frontend/backend enum 無漂移；
      目前 g05 拒絕依賴另行呼叫 helper，schema 本身會忽略額外欄位，且
      frontend 測試只檢查本地 hard-coded values，沒有與 backend contract
      自動比對。

## 7. 測試計畫

```text
run backend schema tests
run frontend contract tests and typecheck
```

## 8. 備註

o03 完成前不得開始本 Objective 的執行。

### 2026-07-31 驗收檢核

- 執行 `python -m pytest tests/unit/test_conversation_contract.py -q`：
  8 passed。
- 執行
  `npm.cmd test -- --run src/types/__tests__/conversationContract.test.ts`：
  5 passed。
- 執行 `npm.cmd run type-check`：通過。
- backend `ConversationResponse` 使用 `type` discriminator，但 union 僅有
  `ClarifyingResponse`、`AnswerResponse`、`NoResultsResponse`；低信心狀態由
  `AnswerResponse.lowConfidence` 表達。這符合 Objective 的 backend flag
  模型，但不符合本任務「四種 variants 由明確 discriminator 驗證」的字面標準。
- 固定三群與 13 欄位順序由 backend validator 強制；frontend 提供相同順序，
  citation、locator、excerpt、confidence、similarity、空欄位、partial evidence
  及 stream error/cancel event 均可表達。
- `assert_no_g05_fields`／`assertNoG05Fields` 能拒絕列舉的 g05 欄位，但 backend
  Pydantic models 未設定 `extra="forbid"`；若未先呼叫 helper，額外欄位會被
  schema 忽略，而不是由 contract 拒絕。
- frontend 的 enum alignment test 只驗證 TypeScript 檔案內自行列出的三個值，
  未讀取 backend schema 或共用產生物，無法防止日後跨端漂移。
- 實作證據：`.devflow/evidence/o04/e01-conversation-contract.md`。
