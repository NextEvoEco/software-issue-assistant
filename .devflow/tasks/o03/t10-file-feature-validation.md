# 任務：完成檔案功能驗證與文件

**識別碼：** o03/t10-file-feature-validation
**檔案：** `.devflow/tasks/o03/t10-file-feature-validation.md`
**Objective 參考：** `.devflow/objective/o03-file-upload-and-list.md`
**相依任務：** `o03/t09-file-flow-integration`
**複雜度：** L
**預估時間：** 1 天
**狀態：** 進行中（build 通過，其餘 quality gates 與最終驗收未完成）
**UI 設計參考：** `.devflow/design/README.md`, `.devflow/design/File Upload.html`, `.devflow/design/File List.html`

## 1. 目的

完成 Objective 全項 quality gate、並行與大檔效能、安全、視覺、瀏覽器及無障礙驗證，更新 English docs 並建立 evidence。

## 2. 邊界

### 範圍內

- backend/frontend/unit/integration/E2E、5 檔並行及 20 MB 邊界。
- light/dark、responsive、Chrome/Edge、token、motion 與 accessibility review。

### 範圍外

- 正式 production load test、OCR、刪除/下載/詳情與新功能。

## 3. 必須／不得

### 必須

- `docs/` 新增或修改文件一律使用 English。
- evidence 必須逐項對應 Objective success criteria 與可重現指令。

### 不得

- 未通過必要 gate 就標記 Objective completed。
- 以人工口頭確認取代可自動化的測試證據。

## 4. 輸入

| 工件               | 來源                             |
| ------------------ | -------------------------------- |
| Integrated feature | `o03/t09-file-flow-integration`  |
| Design acceptance  | `.devflow/design/README.md` §8–9 |

## 5. 輸出

| 工件                    | 路徑                                                |
| ----------------------- | --------------------------------------------------- |
| Validation tests/report | `src/backend/`, `src/frontend/`, `tests/`           |
| Evidence                | `.devflow/evidence/o03-e01-file-upload-and-list.md` |
| Documentation           | `docs/`                                             |

## 6. 驗收標準

- [ ] 所有 automated quality gates 與 deterministic E2E 通過；backend 為
      70 passed／1 bcrypt performance failure，frontend 為
      13 passed／1 i18n failure，lint 因缺少 ESLint config 無法執行，且沒有
      deterministic frontend E2E。
- [ ] 並行、20 MB boundary、SSE cleanup、owner isolation 及 failure rollback
      有證據；只有超過 20 MB 與部分 repository isolation／parsing failure
      unit tests，尚缺 5 檔並行、20 MB 正邊界、SSE cleanup 及完整 rollback。
- [ ] 兩頁 light/dark、responsive、Chrome/Edge、keyboard、contrast 與 design
      checklist 通過；目前沒有 browser、visual regression、contrast 或完整
      accessibility evidence，且 t07／t08 已確認多項設計偏差。
- [ ] English docs 與繁體中文 evidence 可由新 session 重現驗證；e10 宣稱的
      `docs/file-upload-api.md` 不存在，現有 evidence 也未逐項對應 Objective
      success criteria 或記錄實際輸出。

## 7. 測試計畫

```text
run full backend quality gate
run full frontend quality gate and E2E
run performance, security, browser and visual checks
```

## 8. 備註

完成後更新 Objective、task 與 status 狀態。

### 2026-07-31 驗收檢核

- 執行 backend full suite `python -m pytest -q`：
  70 passed、1 failed；`test_hash_and_verify_performance` 的 bcrypt hash 約
  550.23ms，超過 500ms 門檻。
- 執行 frontend full suite（single thread）：
  13 passed、1 failed；i18n test 因找到兩個名為 `English` 的 radio 失敗。
- Frontend tests 同時輸出多筆 SegmentedControl state update 未包在
  `act()` 的 React warnings，因此不能視為無警告通過。
- 執行 `npm run lint`：失敗，ESLint 找不到 configuration file。
- `npm run build` 已在同一工作樹驗證通過；Vite production build 成功。
- 沒有 frontend integration／E2E suite、Playwright/Cypress 設定或瀏覽器測試
  evidence。
- Backend 只有 `MAX_UPLOAD_BYTES + 1` 的拒絕測試，沒有剛好 20 MB 成功、
  20 MB + 1 byte API integration 或實際大檔處理效能量測。
- 沒有 5 檔同時上傳的效能／穩定性測試；現有 multi-file integration 只上傳
  3 個小檔案。
- SSE 只有 latest replay 基礎測試，沒有 client cancellation cleanup、
  reconnect、heartbeat、error terminal 與 subscriber leak 驗證。
- Owner isolation 已有 repository 反例及 foreign status 404，但 list 與
  segments endpoints 尚缺直接 integration tests。
- Parsing failure 會清除 database segments，但尚未驗證 indexing／commit／
  cleanup failure 的 database + vector rollback。
- File Upload／File List 尚無 light/dark、mobile/tablet/desktop、Chrome、
  Edge、keyboard-only、focus order、44×44 touch target 或 contrast 報告。
- CSS 尚有 raw colors、設計尺寸偏差與 margin-based sibling spacing，不符合
  design acceptance checklist。
- `docs/file-upload-api.md` 實際不存在；`docs/` 也沒有其他完整說明 File Upload
  API、SSE contract、限制、錯誤格式及本機驗證步驟的 English 文件。
- `validate_file_feature_local.py` 只驗證 TXT login/upload/list，沒有等待 Ready、
  SSE、六格式、failure、retry、filter、pagination 或 owner isolation；且會使用
  configured application DB／upload storage，本次 review 未執行以避免寫入資料。
- `.devflow/evidence/o03/e10-file-feature-validation.md` 只有命令清單與不存在的
  documentation path，沒有測試輸出、環境、逐項結果或已知失敗，不能供新
  session 完整重現驗收。
- t02–t09 目前仍有未通過的必要驗收項目，因此在其完成前不得將 t10 或 O03
  標示 completed。
