# 任務：實作檔案狀態 SSE

**識別碼：** o03/t04-file-status-sse
**檔案：** `.devflow/tasks/o03/t04-file-status-sse.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t02-upload-api-and-validation`, `o03/t03-document-processing-pipeline`
**複雜度：** M
**預估時間：** 1 天
**狀態：** pending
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

- [ ] client 可觀察 stage 順序、upload 0–100 progress 與 terminal parsed fields/error。
- [ ] 中斷重連不會遺失最新狀態或重啟處理工作。
- [ ] owner isolation、connection cleanup 與錯誤遮罩具測試。

## 7. 測試計畫

```text
pytest SSE contract, reconnect and authorization tests
```

## 8. 備註

本 Objective 明確禁止以 polling 取代 SSE。
