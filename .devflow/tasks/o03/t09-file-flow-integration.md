# 任務：整合上傳、處理與列表流程

**識別碼：** o03/t09-file-flow-integration
**檔案：** `.devflow/tasks/o03/t09-file-flow-integration.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t04-file-status-sse`, `o03/t07-file-upload-ui`, `o03/t08-file-list-ui`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** 進行中（TXT backend happy path 通過，完整前後端整合待補）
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

- [ ] 六種支援格式可完成 upload-to-ready 並出現在列表；目前只測試 TXT，且
      test 在 upload 後直接呼叫 `pipeline.process()`，沒有驗證實際 background
      queue 與 SSE 流程。
- [ ] validation、parser failure、SSE reconnect、retry 與 unauthorized paths
      通過整合測試；目前此 integration file 沒有任何上述反例／恢復測試。
- [ ] 搜尋、組合篩選、分頁及 parsed-field 展開使用真實 API 資料通過；目前
      只呼叫未帶 query 的第一頁 list API，沒有 frontend 或瀏覽器整合。

## 7. 測試計畫

```text
run backend integration suite
run frontend integration/E2E suite
run local Docker Compose smoke flow
```

## 8. 備註

測試資料固定放在 `tests/data/`。

### 2026-07-31 驗收檢核

- 執行 `python -m pytest -q tests/integration/test_file_flow_integration.py`：
  1 passed。
- 現有 test 驗證登入、TXT multipart upload、手動 pipeline processing、
  `GET /api/files`、ready stage 與非空 parsed fields。
- 測試只使用 `sample.txt`；未涵蓋 PDF、DOCX、PPTX、XLSX、MD 的
  upload-to-ready。
- Upload endpoint 雖會排入 background job，test 仍另外手動建立
  `FileProcessingPipeline` 並呼叫 `process()`；因此未驗證註冊的實際 job
  handler 是否只執行一次，且可能與 background task 形成競爭。
- 測試沒有訂閱 `/api/files/{id}/status`，未驗證 upload／parsing／indexing／
  ready 事件、斷線重連、latest replay 或 terminal close。
- 未測試空批次、不支援格式、超過 20 MB、超過 5 檔、parser failure、
  indexing failure、unauthorized、foreign owner 或失敗後 retry。
- Frontend 沒有 integration/E2E test；File Upload、File List、route navigation、
  authentication storage 與 API/SSE contracts 尚未在瀏覽器流程中共同執行。
- List request 未帶 search、file type、document type、日期、page 等 query；
  沒有組合篩選、pagination、total 或 filtered-empty 驗證。
- Parsed-field 展開只存在 component 邏輯，沒有使用真實 API response 操作
  `+N` 的整合測試。
- 測試計畫中的 frontend integration/E2E suite 與 local Docker Compose smoke
  flow 均無執行 evidence。
- 實作證據：`.devflow/evidence/o03/e09-file-flow-integration.md`；該 evidence
  的 completed 狀態只由一個 TXT backend happy-path test 支持。
