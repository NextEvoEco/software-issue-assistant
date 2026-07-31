# 任務：實作 File List UI

**識別碼：** o03/t08-file-list-ui
**檔案：** `.devflow/tasks/o03/t08-file-list-ui.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t06-frontend-file-foundation`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** 進行中（列表呈現完成，狀態、互動與視覺驗收待補）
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

- [x] count、rows、metadata、status、最多三個 field tags 與 `+N` 展開正確。
- [ ] 分頁與四種篩選可單獨及組合操作，loading/empty/error states 清晰；
      controls 與 API query 已接線，但沒有互動測試，且 loading／error 時仍會
      同時渲染上一批 `files` rows，狀態不明確。
- [ ] light/dark、mobile/tablet/desktop、keyboard、focus 與 hover 驗證通過；
      row hover 已實作，但尚無 dark／responsive／keyboard／focus 測試或手動
      視覺 evidence。

## 7. 測試計畫

```text
npm test -- FileList
npm run lint
npm run build
manual visual and accessibility comparison
```

## 8. 備註

Upload Files 導向 `/files/upload`；sidebar active state 必須由 route 推導。

### 2026-07-31 驗收檢核

- 執行
  `npx vitest run src/components/files/__tests__/FileList.test.tsx`：
  1 passed。
- 現有 test 只驗證非 ready row 顯示 `Not analyzed`，沒有驗證 count、metadata、
  parsed fields、`+N`、filters、pagination 或頁面 states。
- Header 會顯示 backend `total` 與 `N files`，rows 會顯示 file type tile、
  filename、MIME、格式化大小與本機化上傳時間。
- Ready 且具有 parsed fields 時預設最多顯示三個 tags；`+N` 是 button，click
  後會顯示全部 fields。展開後沒有收合控制，但目前設計只明確要求展開。
- Filename 目前使用可聚焦 button 與 `Open {filename}` label，卻沒有
  `onClick`；由於詳情頁不在範圍內，應改為非操作文字，或依設計規則接到明確
  callback，不應保留無作用控制項。
- Search、file type、document type、start date、end date controls 會合併
  filters，任何變更都將 page 重設為 1；尚無單獨或組合互動測試。
- `FileListPage` 開始新 request 時不清除舊 rows；request 失敗也不清除，因此
  loading/error message 會與 stale results 同時出現。
- Empty 與 filtered-empty 目前共用 `No files found.`，沒有區分狀態或提供
  clear filters action。
- Pagination 使用固定 10 筆並有 Previous／Next disabled 邏輯，但沒有 page
  transition、最後一頁、empty total、filter reset 或 request failure tests。
- 設計要求 header padding `14 32`、title 18/600、row hover `bg.page`；目前
  header/body 共用 `24 32`、title 16px、hover 使用 `bg.subtle`。
- CSS 仍有 `#fff` 與 `#b42318` raw colors，且 metadata 以 margin 建立 sibling
  spacing，尚未完全符合 token 與 flex/grid + gap 規則。
- 沒有明確 `:focus-visible`、mobile/tablet media rules、touch hit target、
  dark theme 或手動視覺比對 evidence；所有 UI 文案也仍為 hardcoded English。
- 實作證據：`.devflow/evidence/o03/e08-file-list-ui.md`；該 evidence 只有一行
  test PASS，不足以支持分頁、篩選、狀態及跨裝置驗收。
