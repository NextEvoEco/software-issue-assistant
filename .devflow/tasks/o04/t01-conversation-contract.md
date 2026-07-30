# 任務：建立對話與回答契約

**識別碼：** o04/t01-conversation-contract
**檔案：** `.devflow/tasks/o04/t01-conversation-contract.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o03/t10-file-feature-validation`
**複雜度：** L
**預估時間：** 1 天
**狀態：** pending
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

- [ ] 四種 response variants 可由明確 discriminator 驗證。
- [ ] 固定三群、13 欄位、citation、confidence、similarity 與 empty state 完整表達。
- [ ] contract tests 證明 g05 欄位不存在，且 frontend/backend enum 無漂移。

## 7. 測試計畫

```text
run backend schema tests
run frontend contract tests and typecheck
```

## 8. 備註

o03 完成前不得開始本 Objective 的執行。
