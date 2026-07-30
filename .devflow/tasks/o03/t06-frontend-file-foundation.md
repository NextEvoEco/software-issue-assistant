# 任務：建立前端檔案功能基礎

**識別碼：** o03/t06-frontend-file-foundation
**檔案：** `.devflow/tasks/o03/t06-frontend-file-foundation.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t02-upload-api-and-validation`, `o03/t04-file-status-sse`, `o03/t05-file-query-apis`
**複雜度：** M
**預估時間：** 1 天
**狀態：** pending
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/File Upload.html`, `.devflow/design/File List.html`

## 1. 目的

建立 TypeScript data models、API client、SSE hook、檔案驗證、queue reducer 與 route integration，供兩個頁面共用。

## 2. 邊界

### 範圍內

- finalized contracts、錯誤 mapping、最多 5 檔及 20 MB/格式驗證。
- upload progress、SSE reconnect 與 queue 狀態管理。

### 範圍外

- 最終頁面 layout 與視覺元件。

## 3. 必須／不得

### 必須

- client state 僅依 backend payload 決定 stage，不自行推測完成。
- hooks 在 route unmount 時釋放 SSE 與 request resources。

### 不得

- 使用 WebSocket 或定時 polling。
- 將限制值散落硬編碼在多個元件。

## 4. 輸入

| 工件         | 來源                                 |
| ------------ | ------------------------------------ |
| Backend APIs | `o03/t02`, `o03/t04`, `o03/t05`      |
| UI contracts | `.devflow/design/README.md` §5.4–5.5 |

## 5. 輸出

| 工件                     | 路徑                |
| ------------------------ | ------------------- |
| Types/client/hooks/state | `src/frontend/src/` |
| Unit tests               | `src/frontend/`     |

## 6. 驗收標準

- [ ] API/SSE payloads 經 runtime-safe mapping 成為 typed state。
- [ ] 格式、大小、批次數量與 server errors 產生清晰一致訊息。
- [ ] queue、progress、reconnect、cleanup 及 retry state 有單元測試。

## 7. 測試計畫

```text
npm test
npm run lint
npm run build
```

## 8. 備註

限制常數應集中定義並與 backend contract 保持一致。
