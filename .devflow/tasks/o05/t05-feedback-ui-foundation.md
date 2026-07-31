# 任務：建立 Feedback UI Foundation

**識別碼：** o05/t05-feedback-ui-foundation
**檔案：** `.devflow/tasks/o05/t05-feedback-ui-foundation.md`
**Objective 參考：** `.devflow/objective/o05-knowledge-feedback.md`
**相依任務：** `o05/t02-feedback-api`, `o05/t03-ai-self-assessment`, `o05/t04-structured-issue-api`
**複雜度：** M
**預估時間：** 1 天
**狀態：** completed
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

建立 feedback、assessment 與 issue preview/create 的 TypeScript contracts、
API clients、state hooks、error mapping 及 supported-answer eligibility integration。

## 2. 邊界

### 範圍內

- rating/comment/tags state、assessment status、modal draft 與 idempotent requests。
- API lifecycle cleanup、retry 及 g04 answer integration point。

### 範圍外

- Rating panel、assessment visualization 與 modal final layout。

## 3. 必須／不得

### 必須

- UI eligibility 依 backend answer type；clarifying/no-results 不建立 feedback state。
- constants、validation 與 enums 集中定義並與 backend contract 一致。

### 不得

- frontend 自行產生 assessment 或信任可竄改的 evidence refs。
- 讓 feedback state 改變 g04 answer/trace payload。

## 4. 輸入

| 工件               | 來源                |
| ------------------ | ------------------- |
| Backend APIs       | `o05/t02`–`o05/t04` |
| Existing answer UI | o04                 |

## 5. 輸出

| 工件                | 路徑            |
| ------------------- | --------------- |
| Types/clients/hooks | `src/frontend/` |
| Unit tests          | `src/frontend/` |

## 6. 驗收標準

- [x] typed state 涵蓋 idle/editing/submitting/submitted/error 與 assessment lifecycle。
- [x] 1–10、tags、500 字與 issue draft validation 有單元測試。
- [x] retry、duplicate click、unmount cleanup 與 answer-type eligibility 通過。

## 7. 測試計畫

```text
npm test -- feedback-foundation
npm run lint
npm run build
```

已驗證：

```text
npm.cmd test -- feedback-foundation useAnswerFeedback
npm.cmd run build
```

2026-08-01 複核：

| 檢核項目                                                | 結果    | 備註                                                                                                                                                                  |
| ------------------------------------------------------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `npm.cmd test -- feedback-foundation useAnswerFeedback` | PASS    | 2 files / 4 tests passed；覆蓋 validation、issue draft validation、answer eligibility、duplicate submit 與 unmount cleanup。                                          |
| `npm.cmd run build`                                     | PASS    | TypeScript build 與 Vite production build completed。                                                                                                                 |
| `npm.cmd run lint`                                      | BLOCKED | ESLint 無法找到 frontend configuration file；不是 t05 測試失敗。                                                                                                      |
| Foundation 實作檢查                                     | PASS    | `useAnswerFeedback`、`useIssueDraft`、typed API client、constants 與 validation helpers 都集中在 `src/frontend/src/`，eligibility 依 backend `answerId`/answer type。 |

Evidence：`.devflow/evidence/o05/e05-feedback-ui-foundation.md`

## 8. 備註

本任務只建立共用 state/client，不修改設計 layout。
