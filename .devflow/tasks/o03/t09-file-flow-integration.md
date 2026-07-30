# 任務：整合上傳、處理與列表流程

**識別碼：** o03/t09-file-flow-integration
**檔案：** `.devflow/tasks/o03/t09-file-flow-integration.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t04-file-status-sse`, `o03/t07-file-upload-ui`, `o03/t08-file-list-ui`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** pending
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/File Upload.html`, `.devflow/design/File List.html`

## 1. 目的

完成 frontend 與 backend 的實際契約整合，使使用者上傳後可即時觀察處理狀態，並在列表看到一致 metadata、狀態與 parsed fields。

## 2. 邊界

### 範圍內

- multipart、SSE、retry、navigation、query/filter 與 authentication integration。
- 錯誤恢復、refresh/reconnect 及跨頁狀態一致性。

### 範圍外

- production deployment、檔案刪除及後續 Issue Trace Search。

## 3. 必須／不得

### 必須

- frontend 與 OpenAPI/SSE contract 不得有欄位或 enum 漂移。
- 解析失敗不得在列表顯示為 ready 或產生 segments。

### 不得

- 用 mock-only 成功結果取代真實 local integration。
- 放寬 owner isolation 以簡化整合。

## 4. 輸入

| 工件           | 來源                 |
| -------------- | -------------------- |
| Backend flow   | `o03/t02`–`o03/t05`  |
| Frontend pages | `o03/t07`, `o03/t08` |

## 5. 輸出

| 工件                    | 路徑                                      |
| ----------------------- | ----------------------------------------- |
| Integration fixes/tests | `src/backend/`, `src/frontend/`, `tests/` |
| Test fixtures           | `tests/data/`                             |

## 6. 驗收標準

- [ ] 六種支援格式可完成 upload-to-ready 並出現在列表。
- [ ] validation、parser failure、SSE reconnect、retry 與 unauthorized paths 通過整合測試。
- [ ] 搜尋、組合篩選、分頁及 parsed-field 展開使用真實 API 資料通過。

## 7. 測試計畫

```text
run backend integration suite
run frontend integration/E2E suite
run local Docker Compose smoke flow
```

## 8. 備註

測試資料固定放在 `tests/data/`。
