# 任務：整合 Issue Trace Conversation

**識別碼：** o04/t09-conversation-integration
**檔案：** `.devflow/tasks/o04/t09-conversation-integration.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t05-conversation-api-streaming`, `o04/t07-clarifying-no-results-ui`, `o04/t08-trace-answer-ui`
**複雜度：** L
**預估時間：** 2 天
**狀態：** pending
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

以真實 local API、索引 fixtures 與 authenticated session 完成 clarification 到
retrieval/answer 的多輪流程及四種 UI 狀態整合。

## 2. 邊界

### 範圍內

- multi-turn context、stream/cancel/retry、owner isolation 與 route/session integration。
- normal、low-confidence、no-results、partial/empty fields。

### 範圍外

- paid provider evaluation、production deployment 與 g05 功能。

## 3. 必須／不得

### 必須

- E2E 使用 deterministic documents/segments 並驗證實際 citations。
- reload/new session 行為證明 backend 未保存個人 history。

### 不得

- 以 frontend mocks 取代必要的 backend integration。
- 為通過測試而放寬 evidence 或 ownership 規則。

## 4. 輸入

| 工件                 | 來源                                 |
| -------------------- | ------------------------------------ |
| Backend conversation | `o04/t05-conversation-api-streaming` |
| Response UIs         | `o04/t07`, `o04/t08`                 |
| Indexed fixtures     | o03                                  |

## 5. 輸出

| 工件                  | 路徑                                      |
| --------------------- | ----------------------------------------- |
| Integration/E2E tests | `src/backend/`, `src/frontend/`, `tests/` |
| Fixtures              | `tests/data/`                             |

## 6. 驗收標準

- [ ] incomplete query → clarification → sufficient context → grounded answer 流程通過。
- [ ] normal、low-confidence、no-results、cancel、retry 與 error flows 通過。
- [ ] cross-user evidence leakage、unsupported claim 與 stateless-history tests 通過。

## 7. 測試計畫

```text
run backend integration suite
run frontend E2E suite
run local Docker Compose smoke flow
```

## 8. 備註

所有 fixtures 固定放在 `tests/data/`。
