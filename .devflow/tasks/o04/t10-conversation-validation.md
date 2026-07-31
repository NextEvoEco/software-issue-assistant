# 任務：完成對話功能驗證與 Evidence

**識別碼：** o04/t10-conversation-validation
**檔案：** `.devflow/tasks/o04/t10-conversation-validation.md`
**Objective 參考：** `.devflow/objective/o04-issue-trace-conversation.md`
**相依任務：** `o04/t09-conversation-integration`
**複雜度：** L
**預估時間：** 1 天
**狀態：** 進行中（自動測試大致通過，E2E/visual/a11y/docs 與前置任務缺口待補）
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

完成 Objective 的 quality、security、performance、visual、browser、responsive
與 accessibility gates，更新 English docs 並建立可重現 evidence。

## 2. 邊界

### 範圍內

- backend/frontend/unit/integration/E2E 與 grounding regression。
- Chrome/Edge、light/dark、responsive、keyboard、WCAG 2.1 AA 與 design review。

### 範圍外

- production load test、g05、adaptive ranking 與新功能。

## 3. 必須／不得

### 必須

- evidence 逐項對應 Objective success criteria 與實際測試結果。
- `docs/` 新增或修改文件一律使用 English。

### 不得

- 未通過必要 gates 就標記 Objective completed。
- 把 excluded g05 UI 視為設計驗收缺漏。

## 4. 輸入

| 工件                    | 來源                                                                   |
| ----------------------- | ---------------------------------------------------------------------- |
| Integrated conversation | `o04/t09-conversation-integration`                                     |
| Design acceptance       | `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件             | 路徑                                                    |
| ---------------- | ------------------------------------------------------- |
| Validation/tests | `src/backend/`, `src/frontend/`, `tests/`               |
| Evidence         | `.devflow/evidence/o04/e01-issue-trace-conversation.md` |
| Documentation    | `docs/`                                                 |

## 6. 驗收標準

- [ ] deterministic quality gates 與四種 response E2E 全部通過；backend/frontend
      tests 與 build 通過，但 lint 失敗，且沒有 frontend E2E/四狀態完整矩陣。
- [ ] evidence grounding、owner isolation、stateless history、cancel/cleanup 有證據；
      owner isolation 通過，其餘證據不足或已有反例。
- [ ] light/dark、responsive、Chrome/Edge、keyboard、contrast 與 design checks 通過；
      尚無 browser/visual/accessibility evidence，且靜態比對已有設計差異。
- [ ] g05 exclusion audit、English docs 與繁體中文 evidence 完成；產品 surface
      基礎排除存在，但 API 文件不存在，O04 evidence 多數仍為英文。

## 7. 測試計畫

```text
run full backend quality gate
run full frontend quality gate and E2E
run security, performance, browser, visual and accessibility checks
```

## 8. 備註

完成後才更新 Objective 與 status 為 completed。

### 2026-07-31 驗收檢核

- 完整 backend：`python -m pytest -q`，100 passed。
- 完整 frontend：`npm.cmd test -- --run`，9 files / 25 tests passed；測試輸出有
  React Router future warnings 與多筆 React `act(...)` warnings。
- `npm.cmd run type-check`：通過。
- `npm.cmd run build`：通過。
- `npm.cmd run lint`：失敗；ESLint configuration file 不存在。
- O04 專屬 backend tests 雖通過，但 t01-t05/t09 驗收已發現 discriminator、
  assistant prompt 污染、orphan/stale evidence、citation binding、timeout/cancel/
  error、deterministic integration 等缺口。
- O04 frontend 只有 reducer/component tests，沒有真實 API browser E2E；
  cancel 不會 abort request，hook 未使用 SSE，`/` 無 private route guard，
  citations locator/excerpt 未呈現。
- 未找到 Playwright/Cypress/E2E、Docker Compose smoke、axe/Lighthouse 或其他
  accessibility/visual regression 設定。
- 未執行並無證據支持 Chrome/Edge、light/dark、mobile/tablet/desktop、
  keyboard、focus、contrast、WCAG 2.1 AA 與 performance gate。
- 靜態對照 `.devflow/design/README.md` 與 `Issue Trace Search.html` 已發現
  sidebar icons、composer、typing indicator、no-results layout、resolution
  accent、raw colors/token swap 等差異。
- g05 rating/assessment/feedback/New Issue 功能與 routes 未出現在 production
  surface；現有命中是禁止欄位常數與排除註解。完整 DOM/API exclusion matrix
  仍未建立。
- evidence 宣稱存在的 `docs/issue-trace-conversation-api.md` 實際不存在，
  English docs gate 失敗。
- `.devflow/evidence/o04/` 多數文件為英文，未達除 `status.md` 外使用繁體中文
  的專案規則。
- `o04/t01` 至 `t09` 均經逐項 QA 標為進行中，因此 Objective 不得維持
  completed。
- 綜合證據：`.devflow/evidence/o04/e01-issue-trace-conversation.md`。
