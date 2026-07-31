# 任務：完成 Knowledge Feedback 驗證與 Evidence

**識別碼：** o05/t09-knowledge-feedback-validation
**檔案：** `.devflow/tasks/o05/t09-knowledge-feedback-validation.md`
**Objective 參考：** `.devflow/objective/o05-knowledge-feedback.md`
**相依任務：** `o05/t08-knowledge-feedback-integration`
**複雜度：** L
**預估時間：** 1 天
**狀態：** needs-follow-up
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

完成 quality、security、performance、visual、browser、responsive 與 accessibility
驗證，更新 English docs 並建立可重現 Objective evidence。

## 2. 邊界

### 範圍內

- backend/frontend/unit/integration/E2E 及 no-learning regression。
- Chrome/Edge、light/dark、keyboard、modal focus、WCAG 2.1 AA 與 design review。

### 範圍外

- production load test、adaptive learning、enterprise workflow 與新功能。

## 3. 必須／不得

### 必須

- evidence 逐項對應 Objective success criteria 與實際測試結果。
- `docs/` 新增或修改文件一律使用 English。

### 不得

- 未通過必要 gates 就標記 Objective completed。
- 以 AI 自評分數作為產品正確性的唯一驗證。

## 4. 輸入

| 工件               | 來源                                                                   |
| ------------------ | ---------------------------------------------------------------------- |
| Integrated feature | `o05/t08-knowledge-feedback-integration`                               |
| Design acceptance  | `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html` |

## 5. 輸出

| 工件             | 路徑                                              |
| ---------------- | ------------------------------------------------- |
| Validation/tests | `src/backend/`, `src/frontend/`, `tests/`         |
| Evidence         | `.devflow/evidence/o05/e01-knowledge-feedback.md` |
| Documentation    | `docs/`                                           |

## 6. 驗收標準

- [ ] deterministic quality gates 與 feedback/assessment/issue E2E 全部通過。
- [x] ownership、audit、idempotency、failure recovery 與 no-learning 有證據。
- [ ] panel/modal/toast 的 light/dark、responsive、Chrome/Edge、keyboard 與 contrast 通過。
- [x] English docs 與繁體中文 evidence 可由新 session 重現。

## 7. 測試計畫

```text
run full backend quality gate
run full frontend quality gate and E2E
run security, regression, browser, visual and accessibility checks
```

已驗證：

```text
python -m pytest -q
npm.cmd test
npm.cmd run build
python -m ruff check .
python -m mypy app
npm.cmd run lint
```

2026-08-01 複核：

| 檢核項目                           | 結果               | 備註                                                                                                                                           |
| ---------------------------------- | ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `python -m pytest -q`              | PASS               | 114 passed；完整 backend test suite 通過。                                                                                                     |
| `npm.cmd test`                     | PASS_WITH_WARNINGS | 14 files / 36 tests passed；有 React `act(...)` 與 React Router v7 future flag warnings。                                                      |
| `npm.cmd run build`                | PASS               | TypeScript build 與 Vite production build completed。                                                                                          |
| `python -m ruff check .`           | BLOCKED            | 當前 backend environment 未安裝 `ruff` module。                                                                                                |
| `python -m mypy app`               | FAIL               | 12 個跨模組型別錯誤，集中在既有 model forward refs、Pydantic config、settings、trace assembler、aiofiles stubs 與 auth/admin endpoint typing。 |
| `npm.cmd run lint`                 | BLOCKED            | ESLint 無法找到 frontend configuration file。                                                                                                  |
| Docker Compose smoke flow          | NOT_RUN            | Repository 目前未找到 `docker-compose` / compose 設定檔。                                                                                      |
| Browser/visual/accessibility sweep | NOT_RUN            | 未找到 Playwright/E2E 設定；本次僅以 component tests、CSS inspection 與 build 作為 UI evidence。                                               |

Evidence：

- `.devflow/evidence/o05/e01-knowledge-feedback.md`
- `.devflow/evidence/o05/e09-knowledge-feedback-validation.md`

## 8. 備註

完成後才更新 Objective 與 status 為 completed。
