# 任務：實作檔案狀態 SSE

**識別碼：** o03/t04-file-status-sse
**檔案：** `.devflow/tasks/o03/t04-file-status-sse.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t02-upload-api-and-validation`, `o03/t03-document-processing-pipeline`
**複雜度：** M
**預估時間：** 1 天
**狀態：** 進行中（SSE 基礎完成，完整事件與生命週期驗收待補）
**UI 設計參考：** not applicable

## 1. 目的

建立 `GET /api/files/{id}/status` SSE stream，將 upload progress、processing stage、parsed fields 與 terminal error 即時送至 owner。

## 2. 邊界

### 範圍內

- SSE event schema、連線生命週期、重連、心跳與 terminal event。
- authentication、authorization 及不存在資源處理。

### 範圍外

- WebSocket、polling 與 frontend stepper。

## 3. 必須／不得

### 必須

- event 符合 Objective finalized contract。
- 非 owner 不得以 ID 探測檔案存在或訂閱狀態。

### 不得

- 將 exception、路徑或敏感內容直接送至 client。
- terminal state 後持續保留無限連線。

## 4. 輸入

| 工件             | 來源                                   |
| ---------------- | -------------------------------------- |
| Pipeline events  | `o03/t03-document-processing-pipeline` |
| Auth/file domain | `o03/t01`, `o03/t02`                   |

## 5. 輸出

| 工件                    | 路徑                 |
| ----------------------- | -------------------- |
| SSE route/event service | `src/backend/`       |
| Stream tests            | `src/backend/tests/` |

## 6. 驗收標準

- [ ] client 可觀察 stage 順序、upload 0–100 progress 與 terminal parsed
      fields/error；目前只測試 `parsing → ready`、progress 50/100 與 ready
      parsed fields，未驗證 upload progress、完整順序及 error terminal。
- [ ] 中斷重連不會遺失最新狀態或重啟處理工作；latest replay 已實作並有基本
      測試，但尚無實際取消連線、重新訂閱及 processing job 不重啟的整合測試。
- [ ] owner isolation、connection cleanup 與錯誤遮罩具測試；foreign owner
      404 已通過，但 subscriber cleanup 與 client error payload 遮罩尚未測試。

## 7. 測試計畫

```text
pytest SSE contract, reconnect and authorization tests
```

## 8. 備註

本 Objective 明確禁止以 polling 取代 SSE。

### 2026-07-31 驗收檢核

- 執行
  `python -m pytest -q tests/unit/test_file_status_stream.py tests/integration/test_file_query_api.py`：
  3 passed。
- `GET /api/files/{id}/status` 使用 `text/event-stream`，並具有 15 秒 heartbeat
  與 ready/error terminal close 邏輯。
- `subscribe()` 會將 owner/file 的最新狀態放入新 queue；現有測試確認先前的
  parsing 狀態可 replay，之後收到 ready 並關閉。
- 現有測試沒有發送或驗證 `upload → parsing → indexing → ready` 完整順序，
  也沒有驗證 upload 0–100 的連續或邊界 progress。
- 現有測試沒有發送 `error` terminal event，因此尚未證明錯誤欄位符合 contract
  且不包含 exception、檔案路徑或敏感內容。
- Foreign owner 使用相同 endpoint 取得 404 的整合測試通過，不會以 ID 洩漏
  檔案存在。
- `finally` 會呼叫 `unsubscribe()`，但尚未以 client cancellation／generator
  close 驗證 subscriber registry 確實清除。
- 需補實際 disconnect → reconnect 測試，確認只 replay 最新狀態、不重啟
  processing job，並在 terminal 後結束連線。
- 實作證據：`.devflow/evidence/o03/e04-file-status-sse.md`；目前 evidence
  將 status 標為 completed，但列出的測試不足以支持完整驗收標準。
