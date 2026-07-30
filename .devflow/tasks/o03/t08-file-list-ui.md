# 任務：實作 File List UI

**識別碼：** o03/t08-file-list-ui
**檔案：** `.devflow/tasks/o03/t08-file-list-ui.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t06-frontend-file-foundation`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** pending
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/File List.html`

## 1. 目的

依設計契約完成 `/files` 的 header、count、upload navigation、rows、狀態欄、parsed field 展開、分頁、搜尋與多維篩選。

## 2. 邊界

### 範圍內

- loading、empty、error、filtered-empty 及 populated states。
- filename、file type、document type、日期範圍組合篩選。

### 範圍外

- filename 點擊後的詳情頁、刪除、下載及手動重新分析。

## 3. 必須／不得

### 必須

- 每頁固定 10 筆，篩選改變時回到有效頁面。
- row、tile、badge、field chips、hover、light/dark 與 responsive 符合設計。

### 不得

- 在此頁觸發解析或索引。
- 為未設計的詳情頁建立隱性功能。

## 4. 輸入

| 工件                | 來源                                                               |
| ------------------- | ------------------------------------------------------------------ |
| Frontend foundation | `o03/t06-frontend-file-foundation`                                 |
| Screen contract     | `.devflow/design/File List.html`, `.devflow/design/README.md` §5.4 |

## 5. 輸出

| 工件                 | 路徑                |
| -------------------- | ------------------- |
| List page/components | `src/frontend/src/` |
| Component/page tests | `src/frontend/`     |

## 6. 驗收標準

- [ ] count、rows、metadata、status、最多三個 field tags 與 `+N` 展開正確。
- [ ] 分頁與四種篩選可單獨及組合操作，loading/empty/error states 清晰。
- [ ] light/dark、mobile/tablet/desktop、keyboard、focus 與 hover 驗證通過。

## 7. 測試計畫

```text
npm test -- FileList
npm run lint
npm run build
manual visual and accessibility comparison
```

## 8. 備註

Upload Files 導向 `/files/upload`；sidebar active state 必須由 route 推導。
