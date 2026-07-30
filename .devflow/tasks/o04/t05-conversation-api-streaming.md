# 任務：建立對話 API 與 Streaming

**識別碼：** o04/t05-conversation-api-streaming
**檔案：** `.devflow/tasks/o04/t05-conversation-api-streaming.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t02-problem-determination-clarification`, `o04/t04-grounded-trace-answer`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** pending
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

提供 authenticated conversation endpoint，接收 query 與 frontend context，
串接 clarification/retrieval/answer pipeline，並支援 streaming、取消、錯誤與 retry。

## 2. 邊界

### 範圍內

- request validation、route、stream events、cancellation、timeout 及 error mapping。
- stateless backend execution、logging redaction 與 authorization。

### 範圍外

- conversation history database、frontend 與 feedback endpoints。

## 3. 必須／不得

### 必須

- 每個 request 僅使用已授權的 context 與 evidence。
- cancel/disconnect 能停止不必要的 generation 並清理 resources。

### 不得

- 將完整對話、文件內容或 sensitive prompt 寫入 log。
- 提供 rating 或 issue creation API。

## 4. 輸入

| 工件                 | 來源                               |
| -------------------- | ---------------------------------- |
| Determination/answer | `o04/t02`, `o04/t04`               |
| Auth conventions     | existing authentication foundation |

## 5. 輸出

| 工件                      | 路徑                 |
| ------------------------- | -------------------- |
| Route/orchestration       | `src/backend/`       |
| API/stream/security tests | `src/backend/tests/` |

## 6. 驗收標準

- [ ] 四種 response flows 皆可透過 API/stream contract 完成。
- [ ] invalid context、unauthorized、timeout、cancel、disconnect 與 retry 有測試。
- [ ] backend 無 conversation persistence，logs 通過敏感資料檢查。

## 7. 測試計畫

```text
pytest conversation API, stream, cancellation and security tests
```

## 8. 備註

transport 必須沿用現有 technical baseline；若缺少決策則先開 technical round。
