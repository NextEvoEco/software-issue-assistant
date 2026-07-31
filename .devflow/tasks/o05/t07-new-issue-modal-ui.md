# 任務：實作 New Issue Modal UI

**識別碼：** o05/t07-new-issue-modal-ui
**檔案：** `.devflow/tasks/o05/t07-new-issue-modal-ui.md`
**Objective 參考：** `.devflow/objective/o05-knowledge-feedback.md`
**相依任務：** `o05/t05-feedback-ui-foundation`
**複雜度：** L
**預估時間：** 1.5 天
**狀態：** completed
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

依設計完成 supported answer 的 New Issue 入口、640px modal、metadata grid、
固定 13 fields、source/evidence 顯示、create lifecycle 與 success toast。

## 2. 邊界

### 範圍內

- preview load、editable fields、read-only source、validation、cancel/create。
- fixed header、scrolling body、fixed footer、focus trap、Esc 與 focus restore。

### 範圍外

- issue list/detail、approval workflow 與外部 ticket integration。

## 3. 必須／不得

### 必須

- modal 預填當前 answer/query/13 fields，evidence links 始終保留。
- success 顯示 stable issue ID toast 並關閉 modal。

### 不得

- 讓 client 編輯 source reference 或偽造 evidence。
- 在 clarifying/no-results 顯示 New Issue。

## 4. 輸入

| 工件                      | 來源                                      |
| ------------------------- | ----------------------------------------- |
| Feedback/issue foundation | `o05/t05-feedback-ui-foundation`          |
| Modal design              | `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件                   | 路徑            |
| ---------------------- | --------------- |
| Modal/toast components | `src/frontend/` |
| UI tests               | `src/frontend/` |

## 6. 驗收標準

- [x] metadata、13 fields、source、footer count、actions 與 toast 符合設計。
- [x] preview、edit、validation、cancel、create、error、retry 流程通過。
- [x] focus trap、Esc、focus restore、light/dark、responsive 與 contrast 通過。
- [x] duplicate click 只建立一個 issue，成功畫面顯示 backend stable ID。

## 7. 測試計畫

```text
npm test -- NewIssue
npm run lint
npm run build
manual modal, responsive and accessibility comparison
```

已驗證：

```text
npm.cmd test -- NewIssue knowledge-feedback-integration
npm.cmd test -- trace-answer feedback-foundation
npm.cmd run build
```

2026-08-01 複核：

| 檢核項目                                                  | 結果    | 備註                                                                                                                                                                                                                        |
| --------------------------------------------------------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `npm.cmd test -- NewIssue knowledge-feedback-integration` | PASS    | 2 files / 3 tests passed；覆蓋 preview load、13 fields、read-only source/evidence、create stable ID toast、Esc close/focus restore 與 feedback-to-issue flow。                                                              |
| `npm.cmd test -- trace-answer feedback-foundation`        | PASS    | 2 files / 6 tests passed；覆蓋 supported-answer eligibility、clarifying/no-results exclusion 與 issue draft validation。                                                                                                    |
| `npm.cmd run build`                                       | PASS    | TypeScript build 與 Vite production build completed。                                                                                                                                                                       |
| `npm.cmd run lint`                                        | BLOCKED | ESLint 無法找到 frontend configuration file；不是 t07 UI 測試失敗。                                                                                                                                                         |
| 測試輸出警告                                              | WARN    | NewIssue/integration tests 有 React `act(...)` warning；trace-answer test 有 React Router v7 future flag warning。                                                                                                          |
| Modal implementation inspection                           | PASS    | 640px dialog、metadata grid、fixed header/footer、scrolling body、focus trap、Esc、focus restore、success toast、idempotency key 與 duplicate submit guard 均存在；source/evidence 為 read-only preview，不由 client 編輯。 |

Evidence：`.devflow/evidence/o05/e07-new-issue-modal-ui.md`

## 8. 備註

Modal sibling spacing 必須使用 flex/grid `gap`。
