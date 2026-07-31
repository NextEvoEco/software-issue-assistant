# 任務：整合 Knowledge Feedback 流程

**識別碼：** o05/t08-knowledge-feedback-integration
**檔案：** `.devflow/tasks/o05/t08-knowledge-feedback-integration.md`
**Objective 參考：** `.devflow/objective/o05-knowledge-feedback.md`
**相依任務：** `o05/t03-ai-self-assessment`, `o05/t06-rating-assessment-ui`, `o05/t07-new-issue-modal-ui`
**複雜度：** L
**預估時間：** 2 天
**狀態：** completed
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/Issue Trace Search.html`

## 1. 目的

以真實 local APIs 和 authenticated supported answers 完成 feedback →
self-assessment 與 answer → structured issue 的端對端流程。

## 2. 邊界

### 範圍內

- submit/assessment lifecycle、issue preview/create、idempotency、owner isolation。
- reload、error、retry、concurrent action 與 evidence traceability。

### 範圍外

- production deployment、adaptive learning、issue management screens。

## 3. 必須／不得

### 必須

- E2E 驗證 feedback/issue 可追溯至真實 answer/query/evidence。
- assessment failure、duplicate retry 及 unauthorized cases 保持資料一致。

### 不得

- 以 frontend mock-only results 取代必要 backend integration。
- 讓測試或 integration hook 修改 retrieval ranking。

## 4. 輸入

| 工件              | 來源                 |
| ----------------- | -------------------- |
| Backend flow      | `o05/t02`–`o05/t04`  |
| Frontend flow     | `o05/t06`, `o05/t07` |
| Supported answers | o04 fixtures         |

## 5. 輸出

| 工件                  | 路徑                                      |
| --------------------- | ----------------------------------------- |
| Integration/E2E tests | `src/backend/`, `src/frontend/`, `tests/` |
| Fixtures              | `tests/data/`                             |

## 6. 驗收標準

- [x] supported answer → feedback → assessment success/failure flows 通過。
- [x] supported answer → modal → issue ID/toast/evidence snapshot flow 通過。
- [x] clarification/no-results exclusion、owner isolation、idempotency 與 reload 通過。
- [x] regression 證明 feedback 不改變相同 query 的 retrieval result。

## 7. 測試計畫

```text
run backend integration suite
run frontend E2E suite
run local Docker Compose smoke flow
```

已驗證：

```text
python -m pytest tests/integration/test_knowledge_feedback_e2e.py -q
npm.cmd test -- knowledge-feedback-integration
npm.cmd run build
```

2026-08-01 複核：

| 檢核項目                                                               | 結果    | 備註                                                                                                                                                                                                          |
| ---------------------------------------------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `python -m pytest tests/integration/test_knowledge_feedback_e2e.py -q` | PASS    | 2 passed；覆蓋 authenticated supported answer → feedback → assessment → issue、idempotency、owner isolation、assessment failure preserve feedback、clarifying exclusion 與 no-learning retrieval regression。 |
| `npm.cmd test -- knowledge-feedback-integration`                       | PASS    | 1 file / 1 test passed；覆蓋 rating submit → New Issue modal → create issue → stable ID toast。                                                                                                               |
| `npm.cmd run build`                                                    | PASS    | TypeScript build 與 Vite production build completed。                                                                                                                                                         |
| `npm.cmd run lint`                                                     | BLOCKED | ESLint 無法找到 frontend configuration file；不是 t08 integration 測試失敗。                                                                                                                                  |
| local Docker Compose smoke flow                                        | NOT_RUN | 本次複核未執行 Docker Compose smoke flow。                                                                                                                                                                    |
| 測試輸出警告                                                           | WARN    | frontend integration test 有 React `act(...)` warning。                                                                                                                                                       |

Evidence：`.devflow/evidence/o05/e08-knowledge-feedback-integration.md`

## 8. 備註

所有 deterministic fixtures 固定放在 `tests/data/`。
