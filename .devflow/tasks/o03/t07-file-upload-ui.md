# 任務：實作 File Upload UI

**識別碼：** o03/t07-file-upload-ui
**檔案：** `.devflow/tasks/o03/t07-file-upload-ui.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t06-frontend-file-foundation`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** 進行中（頁面骨架完成，流程、視覺與可及性驗收待補）
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/File Upload.html`

## 1. 目的

依設計契約完成 `/files/upload` 的 app shell、drop zone、Browse files、upload queue、四階段 stepper、parsed fields、錯誤與 retry。

## 2. 邊界

### 範圍內

- drag-over、validation、upload/progress、parsing/indexing spinner、ready/error states。
- light/dark、responsive、鍵盤操作與 `/files` 導覽。

### 範圍外

- File List、檔案詳情、刪除、下載及 aria-live 動態宣告。

## 3. 必須／不得

### 必須

- 顏色、間距、字型、按鈕、stepper 與 spinner 完全使用設計 tokens/patterns。
- Browse、drop、retry 與 View File List 皆可由鍵盤操作並具可辨識 label。

### 不得

- 新增設計沒有定義的動畫、漸層或 icon style。
- 以 margin 或空白取代 sibling `gap`。

## 4. 輸入

| 工件 | 來源 |
| --- | --- |
| Frontend foundation | `o03/t06-frontend-file-foundation` |
| Screen contract | `.devflow/design/File Upload.html`, `.devflow/design/README.md` §5.5 |

## 5. 輸出

| 工件 | 路徑 |
| --- | --- |
| Upload page/components | `src/frontend/src/` |
| Component/page tests | `src/frontend/` |

## 6. 驗收標準

- [ ] drop zone、queue 及四階段所有視覺狀態符合設計參考；目前缺少 drop-zone
      icon／輔助文案、stepper connectors／check icons，active circle 與 done
      circle 樣式相同，且 header、字級、間距及 raw colors 與設計不一致。
- [ ] 多檔、validation error、server error、retry、ready parsed fields 流程可操作；
      基礎流程已接線，但 retry 會呼叫 `handleFiles()` 新增第二個 queue item，
      原 error item 被重設後仍留在 queue，流程不正確且沒有完整測試。
- [ ] light/dark、mobile/tablet/desktop、focus、keyboard 與 hit target 驗證通過；
      目前沒有 responsive media rules、明確 focus styles、hit-target assertions
      或 light/dark 視覺測試。

## 7. 測試計畫

```text
npm test -- FileUpload
npm run lint
npm run build
manual visual and accessibility comparison
```

## 8. 備註

本任務不新增 Objective 明確排除的 screen-reader 動態進度宣告。

### 2026-07-31 驗收檢核

- 執行
  `npx vitest run src/components/files/__tests__/FileUpload.test.tsx`：
  1 passed。
- 現有測試只 click `Browse files` 並確認同一按鈕仍存在；沒有設定 input files、
  沒有 assertion `onFilesSelected`，與測試名稱宣稱的行為不一致。
- DropZone 已接上 drag-over、drag-leave、drop、hidden multiple file input 與
  Browse button；但沒有 drag/drop、accept、multiple selection 或 validation
  component tests。
- Header 設計要求 padding `14 32`、title 18/600；目前為 `16 32`、16px。
- Drop zone 未渲染設計中的 upload icon 及完整 primary/supporting copy。
- Stepper 有四個 stage 與 0.9s spinner，但缺少 stage connectors、done/ready
  check glyph；active circle 目前使用實心藍底，不符合藍色 ring + light bg。
- Stage labels 直接顯示小寫 backend values，未使用設計文案
  `Upload／Parsing／Indexing／Ready` 或 i18n。
- Upload page 相關 CSS 仍含 `#fff`、`#b42318`、`#2f9e44` raw colors，
  未完全透過 token layer。
- Retry 先將舊 item 改回 upload，再呼叫會執行 `add` 的 `handleFiles()`；
  結果會保留舊 item 並新增另一筆，且 SSE 後續只連到新 item。
- 多檔 upload 會把整批 XHR 的 aggregate progress 同時套到每一檔，尚未記錄
  此行為是否符合產品預期。
- Ready parsed fields 最多顯示 3 個與 `+N`，但 `+N` 不是可展開控制項，
  尚未驗證設計要求的 expandable parsed field tags。
- 沒有 mobile/tablet media queries、touch 44×44 hit target、keyboard
  end-to-end、dark theme 或手動視覺比對 evidence。
- 實作證據：`.devflow/evidence/o03/e07-file-upload-ui.md`；該 evidence 只有
  一行 test PASS，無法支持三項完整驗收標準。
