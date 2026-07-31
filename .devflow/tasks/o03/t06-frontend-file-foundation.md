# 任務：建立前端檔案功能基礎

**識別碼：** o03/t06-frontend-file-foundation
**檔案：** `.devflow/tasks/o03/t06-frontend-file-foundation.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t02-upload-api-and-validation`, `o03/t04-file-status-sse`, `o03/t05-file-query-apis`
**複雜度：** M
**預估時間：** 1 天
**狀態：** 進行中（基礎模組可建置，runtime mapping、reconnect 與測試待補）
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

- [ ] API/SSE payloads 經 runtime-safe mapping 成為 typed state；目前
      `response.json()`、XHR response 與 SSE event 都直接使用 TypeScript
      `as` cast，沒有 runtime schema／type guard 或錯誤 payload 驗證。
- [ ] 格式、大小、批次數量與 server errors 產生清晰一致訊息；client-side
      訊息已實作，但只測試 unsupported format 與超過 5 檔，server error
      mapping 分散且 list／SSE 使用不同 generic messages。
- [ ] queue、progress、reconnect、cleanup 及 retry state 有單元測試；目前只有
      queue patch／terminal helper 的間接測試，沒有 progress、SSE reconnect、
      AbortController cleanup 或 retry state 測試。

## 7. 測試計畫

```text
npm test
npm run lint
npm run build
```

## 8. 備註

限制常數應集中定義並與 backend contract 保持一致。

### 2026-07-31 驗收檢核

- 執行
  `npx vitest run src/features/files/__tests__/fileFoundation.test.ts`：
  3 passed。
- 執行 `npm run build`：通過，Vite production build 完成。
- `MAX_UPLOAD_BYTES`、`MAX_BATCH_FILES`、支援格式、accept string 與 list page
  size 已集中在 `constants/fileUpload.ts`。
- `listFiles()`、`uploadFiles()` 與 `subscribeFileStatus()` 只有 compile-time
  interfaces；錯誤型別、缺少欄位、無效 stage、超界 progress 或 malformed
  JSON 都沒有 runtime-safe mapping。
- `subscribeFileStatus()` 使用單次 fetch stream；發生非 abort 錯誤後只呼叫
  `onError`，沒有 reconnect、backoff 或 latest-state resume 行為。
- `useFileStatusSSE()` 在 dependency change／unmount 時會呼叫 unsubscribe
  callback 並 abort request，但尚無測試證明 reader 與 request resources
  確實釋放。
- Client validation 已處理空選擇、格式、20 MB 與合計最多 5 檔，但現有 tests
  未覆蓋空選擇、合法檔案、20 MB 邊界、existing queue count 或錯誤順序。
- Upload server error 會嘗試合併 backend detail errors；list 與 SSE 則使用固定
  generic English message，尚未建立一致的 error code／i18n mapping。
- Queue reducer 只有 add、patch、remove、reset，現有 test 只驗證 patch 到
  ready；需補 upload progress、server stage、error、retry reset、remove
  與多檔互不影響。
- 實作證據：`.devflow/evidence/o03/e06-frontend-file-foundation.md`；該 evidence
  的 completed 狀態未反映 runtime safety、reconnect 與 cleanup 測試缺口。
