# 任務：建立對話 API 與 Streaming

**識別碼：** o04/t05-conversation-api-streaming
**檔案：** `.devflow/tasks/o04/t05-conversation-api-streaming.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t02-problem-determination-clarification`, `o04/t04-grounded-trace-answer`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** 進行中（基本 API/SSE 完成，timeout、取消與安全驗收待補）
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

- [ ] 四種 response flows 皆可透過 API/stream contract 完成；目前直接測試
      clarifying 與一般 answer 入口，未明確覆蓋 low-confidence、no-results
      的 JSON/SSE 結果與完整 event order。
- [ ] invalid context、unauthorized、timeout、cancel、disconnect 與 retry 有測試；
      目前只有 unauthorized，其他情境缺少，且 timeout 尚未實作。
- [ ] backend 無 conversation persistence，logs 通過敏感資料檢查；目前只確認
      沒有兩個指定 table，未監測 database writes，也沒有敏感 log capture 測試。

## 7. 測試計畫

```text
pytest conversation API, stream, cancellation and security tests
```

## 8. 備註

transport 必須沿用現有 technical baseline；若缺少決策則先開 technical round。

### 2026-07-31 驗收檢核

- 執行 `python -m pytest tests/integration/test_chat_api.py -q`：
  5 passed。
- 已確認 `/api/chat` 需要 authentication，基本 JSON clarifying、ready evidence
  answer 入口及 clarifying SSE `result → done` 可運作。
- answer 測試允許結果是 `Software Issue Assistant` 或 `no_results`，因此沒有
  分別保證 normal 與 no-results flow；沒有 low-confidence API/SSE fixture。
- 無 invalid context 邊界（role、長度、空白、過量 messages）、timeout、service
  exception、cancel、disconnect、retry 或 SSE error ordering 測試。
- endpoint/service 沒有 `asyncio.timeout()`／`wait_for()` 或等效 deadline；
  non-stream service exception 也沒有本 route 的明確 error mapping。
- disconnect 是在 `service.stream()` 產出下一個 chunk 後才檢查；若 retrieval
  正在 await，`cancel_event` 無法中止該工作，不符合停止不必要 generation 的要求。
- stream 只捕捉 retrieval exception；determination、assembler 與 serialization
  exception 未轉為 contract error event。
- persistence 測試只確認 SQLAlchemy metadata 不含 `conversations` 與
  `conversation_messages`，沒有攔截 session commit/flush/add 或 repository writes。
- 現有 error log 只記錄 owner ID，未直接記錄 query/content，實作看來符合
  redaction 意圖；但尚無 `caplog` 敏感 query、文件內容、credential 反例。
- 實作證據：`.devflow/evidence/o04/e05-conversation-api-streaming.md`。
