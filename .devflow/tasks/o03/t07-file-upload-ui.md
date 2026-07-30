# 任務：實作 File Upload UI

**識別碼：** o03/t07-file-upload-ui
**檔案：** `.devflow/tasks/o03/t07-file-upload-ui.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t06-frontend-file-foundation`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** pending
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

- [ ] drop zone、queue 及四階段所有視覺狀態符合設計參考。
- [ ] 多檔、validation error、server error、retry、ready parsed fields 流程可操作。
- [ ] light/dark、mobile/tablet/desktop、focus、keyboard 與 hit target 驗證通過。

## 7. 測試計畫

```text
npm test -- FileUpload
npm run lint
npm run build
manual visual and accessibility comparison
```

## 8. 備註

本任務不新增 Objective 明確排除的 screen-reader 動態進度宣告。
