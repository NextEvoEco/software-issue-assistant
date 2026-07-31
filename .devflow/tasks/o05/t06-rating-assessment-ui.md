# 任務：實作 Rating 與 Assessment UI

**識別碼：** o05/t06-rating-assessment-ui
**檔案：** `.devflow/tasks/o05/t06-rating-assessment-ui.md`
**Objective 參考：** `.devflow/objective/o05-knowledge-feedback.md`
**相依任務：** `o05/t05-feedback-ui-foundation`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** completed
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

依設計完成 supported answer 的 rating panel、half-star 1–10、comment counter、
六種 tags、submit/thank-you states，以及 assessment donut、五維 bars 與 notes。

## 2. 邊界

### 範圍內

- hover/keyboard rating、validation、submitting/error/success。
- assessment pending/success/failure/retry visualization。

### 範圍外

- New Issue modal、retrieval learning 與 g04 answer UI 重構。

## 3. 必須／不得

### 必須

- 無 rating 時 Submit disabled；comment counter 不得超過 500。
- panel 僅出現在 supported answer，自評只顯示 backend result。

### 不得

- 在 clarifying/no-results 顯示 panel。
- 使用 emoji、未定義 icon、raw hex 或自訂 entrance animation。

## 4. 輸入

| 工件               | 來源                                      |
| ------------------ | ----------------------------------------- |
| Feedback state/API | `o05/t05-feedback-ui-foundation`          |
| Panel design       | `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件                         | 路徑            |
| ---------------------------- | --------------- |
| Rating/assessment components | `src/frontend/` |
| UI tests                     | `src/frontend/` |

## 6. 驗收標準

- [x] rating、tags、comment、counter、disabled、error 與 thank-you 符合設計。
- [x] overall donut、五維 bars、notes 與 assessment states 正確。
- [x] mouse、half-star、keyboard、focus、light/dark、responsive 及 contrast 通過。
- [x] clarifying/no-results DOM tests 證明 panel 不存在。

## 7. 測試計畫

```text
npm test -- rating assessment
npm run lint
npm run build
manual design and accessibility comparison
```

已驗證：

```text
npm.cmd test -- rating-assessment knowledge-feedback-integration
npm.cmd test -- trace-answer
npm.cmd run build
```

2026-08-01 複核：

| 檢核項目                                                           | 結果    | 備註                                                                                                                                                                                |
| ------------------------------------------------------------------ | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `npm.cmd test -- rating-assessment knowledge-feedback-integration` | PASS    | 2 files / 4 tests passed；覆蓋 disabled submit、half-star click、thank-you、assessment donut/bars/notes、failure retry 與 feedback-to-issue integration。                           |
| `npm.cmd test -- trace-answer`                                     | PASS    | 1 file / 3 tests passed；包含 clarifying/no-results DOM exclusion。                                                                                                                 |
| `npm.cmd run build`                                                | PASS    | TypeScript build 與 Vite production build completed。                                                                                                                               |
| `npm.cmd run lint`                                                 | BLOCKED | ESLint 無法找到 frontend configuration file；不是 t06 UI 測試失敗。                                                                                                                 |
| 測試輸出警告                                                       | WARN    | integration test 有 React `act(...)` warning；trace-answer test 有 React Router v7 future flag warning。                                                                            |
| UI implementation inspection                                       | PASS    | `RatingPanel` 使用 backend assessment result，支援 1-10 half-star、keyboard slider、comment counter、tags、pending/success/failure/retry states；panel 由 answer eligibility 控制。 |

Evidence：`.devflow/evidence/o05/e06-rating-assessment-ui.md`

## 8. 備註

AI assessment 不得在 answer 初次呈現時預先觸發。
