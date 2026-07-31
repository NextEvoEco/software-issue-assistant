# 任務：實作澄清與無結果 UI

**識別碼：** o04/t07-clarifying-no-results-ui
**檔案：** `.devflow/tasks/o04/t07-clarifying-no-results-ui.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t06-chat-ui-foundation`
**複雜度：** M
**預估時間：** 1 天
**狀態：** 進行中（基本 cards/actions 完成，設計與多輪 accessibility 驗收待補）
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

完成 `clarifying` interview card 與 `no_results` empty state，包含多輪回答、
Upload files 與 Rephrase query 動作。

## 2. 邊界

### 範圍內

- amber clarification card、編號問題、後續輸入。
- dashed no-results card、`/files/upload` navigation 與 composer refocus/clear。

### 範圍外

- 正常/低信心 Trace card、feedback 與 New Issue。

## 3. 必須／不得

### 必須

- UI 僅依 response type 選擇模板。
- Rephrase query 回到可輸入狀態；Upload files 正確導航。

### 不得

- 在 no-results 狀態顯示合成答案。
- 在 clarification card 內自行產生 backend 未提供的問題。

## 4. 輸入

| 工件            | 來源                                      |
| --------------- | ----------------------------------------- |
| Chat foundation | `o04/t06-chat-ui-foundation`              |
| States design   | `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件                     | 路徑            |
| ------------------------ | --------------- |
| State cards/interactions | `src/frontend/` |
| UI tests                 | `src/frontend/` |

## 6. 驗收標準

- [ ] clarification 與 no-results 的 layout、tokens、copy hierarchy 符合設計；
      基本狀態存在，但使用 raw colors，no-results 缺少設計 icon、置中版面與
      copy hierarchy。
- [ ] 多輪 clarification、Upload files、Rephrase query 與 keyboard flow 通過；
      payload rendering、href 與 click callback 通過，但未測多輪、實際導航、
      composer focus/clear 與鍵盤操作。
- [ ] light/dark、mobile/tablet/desktop、focus 與 contrast checks 通過；尚未執行，
      且 actions 沒有明確 `:focus-visible` 樣式。

## 7. 測試計畫

```text
npm test -- clarifying no-results
manual design and accessibility comparison
```

## 8. 備註

不顯示 rating panel。

### 2026-07-31 驗收檢核

- 執行
  `npm.cmd test -- --run src/components/chat/__tests__/clarifying-no-results.test.tsx`：
  2 passed；另有 React Router v7 future-flag warnings。
- `ClarifyingCard` 只迭代 backend `response.questions`，沒有自行新增問題；
  `NoResultsCard` 只依 backend `response.actions` 顯示 actions，沒有合成答案。
- Upload files 的 link href 為 `/files/upload`；Rephrase callback 在 page 會清空
  input 並呼叫 `focus()`，基本 wiring 存在。
- 測試只 render 一個 clarification 問題，未驗證連續 clarification response、
  使用者回答後再次 submit、上下文延續或取得足夠資訊後離開 clarification。
- Upload 測試只檢查 href，沒有透過 router 驗證 navigation；Rephrase 使用
  pointer click，沒有驗證 input 已清除、focus 回到 composer、Enter/Tab flow。
- 對照 `.devflow/design/README.md` 與 `Issue Trace Search.html`：
  clarification 有 badge、編號列表與左側 accent 的基本輪廓，但顏色使用
  `#f8f1e4/#ead9b8/#c7922b` 等 raw literals，未採 `amber.*` tokens。
- no-results 應為置中 dashed empty state，包含搜尋 icon、標題
  `No matching cases found`、說明與兩個 actions；目前為左對齊簡化 card，
  標題是 `No results`、無 icon、padding/copy hierarchy 不符，primary 另有
  raw `#fff`。
- clarification dark mode 使用另一組 raw literals，非完整 token swap；
  no-results 沒有此任務的 dark/responsive 規則。尚無 mobile/tablet/desktop、
  Chrome/Edge、contrast 或 visual regression evidence。
- action link/button 沒有 component/global `:focus-visible` 樣式；未完成可視焦點
  驗收。
- 實作證據：`.devflow/evidence/o04/e07-clarifying-no-results-ui.md`。
