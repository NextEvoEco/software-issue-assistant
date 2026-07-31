# O03 待完成事項

**目標**：O03 檔案上傳與列表
**狀態**：待處理
**檢核日期**：2026-07-31
**來源**：`.devflow/objective/o03-file-upload-and-list.md`、
`.devflow/tasks/o03/t01-t10`

---

## 說明

本清單彙整 O03 t01–t10 尚未實作、未完成、未達標或缺少驗證證據的事項。
T01 的三項驗收已通過；T02–T10 仍有必要工作，不得將 O03 標示為完成。

## P0：後端資料與處理流程

### T01 檔案與片段資料基礎

- [ ] 在完整 backend quality gate 補跑並記錄 `ruff` 與 `mypy`；本次組合程序
      在本機停滯，T01 功能驗收雖已完成，但靜態品質結果仍缺。

### T02 上傳 API 與驗證

- [ ] 將 `enqueue_file_processing()` 移到 database commit 成功之後。
- [ ] 確保 commit 失敗時不會啟動背景工作。
- [ ] 為每個 accepted file 僅排入一次背景工作。
- [ ] 補上 commit failure 不得 enqueue 的反例測試。
- [ ] 補上背景工作不會在 metadata 可見前執行的競爭條件測試。
- [ ] 定義 storage 成功但 DB commit 失敗時的檔案清理策略，避免 orphan files。

### T03 文件處理與索引

- [ ] 在 `tests/data/` 建立 PDF、DOCX、PPTX、XLSX deterministic fixtures。
- [ ] 對 TXT、MD、PDF、DOCX、PPTX、XLSX 建立六格式參數化 parser tests。
- [ ] 驗證每種格式的文字、page／line locator 與 unsupported content 行為。
- [ ] 實作符合 `VectorIndexer` interface 的 ChromaDB adapter。
- [ ] 定義 collection、tenant／owner isolation、metadata、embedding adapter 與
      persistence 設定。
- [ ] 驗證 ChromaDB index、query、generation replacement 及刪除行為。
- [ ] 補 parsing、indexing、DB commit、vector cleanup failure tests。
- [ ] 確保任何階段失敗都不留下 partial database segments 或 vectors。
- [ ] 對相同 file／generation 連續處理至少兩次，驗證不重複 segments/vectors。
- [ ] 驗證失敗後 retry 可由 error 回到 ready。
- [ ] 驗證 cleanup 自身失敗時仍能留下可診斷且不會誤標 ready 的狀態。

### T04 SSE 狀態串流

- [ ] 發送並驗證 `upload → parsing → indexing → ready` 完整事件順序。
- [ ] 驗證 upload progress 的 0、100 與合法範圍。
- [ ] 驗證 ready terminal 包含 parsed fields 後主動關閉連線。
- [ ] 驗證 error terminal 只回傳安全通用訊息，不包含 exception、path 或敏感資料。
- [ ] 建立實際 client disconnect → reconnect test。
- [ ] 確認 reconnect replay 最新狀態且不重啟 processing job。
- [ ] 以 generator close／request cancellation 驗證 subscriber registry cleanup。
- [ ] 驗證 heartbeat 格式及 terminal 後不再保留連線。
- [ ] 補 foreign owner、missing file、unauthorized 的 endpoint tests。

### T05 List 與 Segments API

- [ ] 為 filename、file type、document type、日期範圍建立各自的 endpoint tests。
- [ ] 建立四種 filter 多維組合及正確 total 的 endpoint tests。
- [ ] 建立 page 1／2、最後一頁、empty page、total 與 limit tests。
- [ ] 直接驗證 list 不會顯示其他 owner 的檔案。
- [ ] 直接驗證 foreign owner 查詢 segments 回傳 404。
- [ ] 補 `page=0`、無效 limit、file type、日期格式與反向日期範圍的 422 tests。
- [ ] 統一「固定每頁 10 筆」與 endpoint `limit=1..100` 的契約差異。
- [ ] 為 list 與 segments response 建立 Pydantic response models。

## P0：前端基礎與流程

### T06 Typed API／SSE Foundation

- [ ] 以 runtime schema 或明確 type guards 驗證 list、upload 與 SSE payload。
- [ ] 拒絕缺少欄位、無效 enum、超界 progress 與 malformed JSON。
- [ ] 建立一致的 frontend error model 與 backend error-code mapping。
- [ ] 將 list、upload、SSE 的 generic errors 統一並接入 i18n。
- [ ] 為 SSE client 實作 reconnect、有限次數 backoff 與 cancellation。
- [ ] 確認 route unmount 會 abort request、關閉 reader 並停止 reconnect timer。
- [ ] 補合法檔案、空選擇、20 MB 正邊界、超界、existing queue count tests。
- [ ] 補 queue add／patch／remove／reset、多檔隔離、progress、error、retry tests。
- [ ] 補 SSE event parsing、malformed payload、reconnect 與 cleanup tests。

### T07 File Upload UI

- [ ] 依設計補上 drop-zone upload icon、primary copy 與 supporting copy。
- [ ] 修正 header padding、title typography、按鈕尺寸與 spacing。
- [ ] 補上 stepper connectors、done／ready check icons。
- [ ] 將 active stage 改為 blue ring + light background，不與 done 共用實心樣式。
- [ ] 將 stage labels 改為 `Upload／Parsing／Indexing／Ready` 翻譯文案。
- [ ] 修正 retry：重用原 queue item，不新增第二筆也不留下停滯舊項目。
- [ ] 驗證 validation error、server error、retry、ready parsed fields 完整流程。
- [ ] 決定多檔 aggregate progress 是否符合產品預期；若否，改為逐檔 progress。
- [ ] 讓 ready 的 `+N` parsed fields 可展開，並提供必要的收合／狀態標示。
- [ ] 移除 CSS raw colors，全部改用 design tokens。
- [ ] 移除 margin-based sibling spacing，改用 flex/grid + gap。
- [ ] 補 drag/drop、Browse input、multiple files、keyboard 與 error UI tests。

### T08 File List UI

- [ ] Loading 新 request 時隱藏或清除 stale rows。
- [ ] Request error 時不要同時顯示舊結果，並提供 retry。
- [ ] 區分 initial empty 與 filtered-empty，filtered-empty 提供 clear filters。
- [ ] 移除無 `onClick` 的 filename button，或接到明確 callback。
- [ ] 補 count 單複數、metadata、ready／not-analyzed、三 tags 與 `+N` tests。
- [ ] 補 search、file type、document type、日期各自及組合互動測試。
- [ ] 補 Previous／Next、disabled、最後一頁、filter reset page tests。
- [ ] 修正 header padding、title typography、row hover 與設計契約差異。
- [ ] 移除 CSS raw colors及 margin-based sibling spacing。
- [ ] 確認 sidebar active state完全由 route 推導。

## P0：UI 多語與未翻譯內容

目前 zh-TW、zh-CN、en、ja、ko locale files 尚未包含 File Upload、File List
與 App Shell 文案；相關 UI 幾乎全部為 hardcoded English。

### App Shell

- [ ] 翻譯 sidebar `Files`、`Upload files` 的 visible／ARIA labels。
- [ ] 翻譯 main navigation、avatar menu、Personal Settings、Log out 與通用
      route labels。
- [ ] 確保切換語系後 sidebar accessible name 與 active route title 同步更新。

### File Upload

- [ ] 翻譯頁面標題 `File Upload`。
- [ ] 翻譯 `View File List` visible text 與 ARIA label。
- [ ] 翻譯 `Drag and drop files here`、Browse instructions 與 `Browse files`。
- [ ] 翻譯 Upload、Parsing、Indexing、Ready、Error 等 stage labels。
- [ ] 翻譯 upload progress、processing、ready 與 parsed-fields 說明。
- [ ] 翻譯 `Upload failed`、`Retry` 與 `Retry {filename}` ARIA label。
- [ ] 翻譯空選擇、最多 5 檔、20 MB、unsupported format 等 validation errors。
- [ ] 翻譯 backend validation errors，不直接顯示 server English message。
- [ ] 翻譯 drop-zone、queue、stepper 與 retry 的 keyboard／accessible labels。

### File List

- [ ] 翻譯頁面標題 `File List`。
- [ ] 翻譯 `N files`，使用 i18next pluralization 處理 0／1／N。
- [ ] 翻譯 `Upload Files` visible text 與 ARIA label。
- [ ] 翻譯 `Loading files…`、`No files found.`、filtered-empty 與 load error。
- [ ] 翻譯 `Not analyzed`、其他 processing status 與 parsed field labels。
- [ ] 翻譯 `Search files`、`Search filename`、`All types`、`Document type`。
- [ ] 翻譯 `Filter by file type`、`Filter by document type`、`Start date`、
      `End date` 等 ARIA labels。
- [ ] 翻譯 `Previous`、`Next`、`Page {page} of {totalPages}`。
- [ ] 翻譯或移除 `Open {filename}` 無作用控制項。
- [ ] 依目前 locale 格式化檔案大小、日期與時間。

### 多語自動驗證

- [ ] 將 File Upload／File List／App Shell keys 加入全部五個 locale files。
- [ ] 建立五語 key parity test，English 為 schema 基準。
- [ ] 逐一以 zh-TW、zh-CN、en、ja、ko render 兩個頁面。
- [ ] 檢查畫面不得顯示 raw translation key 或意外 English fallback。
- [ ] 驗證上傳進行中切換語系不會清除 queue 或中斷 SSE。
- [ ] 驗證列表切換語系不會清除 filters、page 或已載入資料。
- [ ] 驗證 reload 與重新登入會套用使用者保存的語系。

## P1：整合、E2E 與 UI 驗收

### T09 前後端整合

- [ ] 六種格式各自完成真實 upload → background processing → SSE → ready → list。
- [ ] 移除 test 中額外手動呼叫 pipeline 的捷徑。
- [ ] 驗證 background handler 只執行一次，且不與測試手動 pipeline 競爭。
- [ ] 整合測試 validation、parser/indexing failure、retry、unauthorized、
      foreign owner。
- [ ] 整合測試 SSE disconnect／reconnect、latest replay、terminal close。
- [ ] 使用真實 API 資料驗證 search、組合 filters、pagination 與 `+N` 展開。
- [ ] 建立 frontend integration／browser E2E，涵蓋兩頁與雙向 navigation。
- [ ] 執行 local Docker Compose smoke flow 並保存結果。

### UI Design／Accessibility

- [ ] 依 `.devflow/design/File Upload.html` 完成 light/dark 視覺比對。
- [ ] 依 `.devflow/design/File List.html` 完成 light/dark 視覺比對。
- [ ] 驗證 mobile、tablet、desktop layouts。
- [ ] 驗證 Chrome 與 Edge。
- [ ] 驗證 keyboard-only、focus order、`:focus-visible` 與 route navigation。
- [ ] 驗證 dense controls ≥32×32、touch controls ≥44×44。
- [ ] 驗證 body text contrast ≥4.5:1、accent／controls ≥3:1。
- [ ] 確認無未核准動畫、gradient 或 icon style。
- [ ] 確認 raw colors 只存在 token definitions。

## P1：T10 Quality Gates 與文件

- [ ] 修正 backend bcrypt performance test 的環境抖動或效能問題；目前
      70 passed、1 failed。
- [ ] 修正 frontend i18n test cleanup／query 問題；目前 13 passed、1 failed。
- [ ] 修正 SegmentedControl tests 的 React `act()` warnings。
- [ ] 建立 ESLint configuration，使 `npm run lint` 可執行並通過。
- [ ] 執行 frontend type-check、build、lint、unit、integration、E2E 全部通過。
- [ ] 執行 backend test、coverage、lint、type-check 全部通過。
- [ ] 建立剛好 20 MB 成功與 20 MB + 1 byte 拒絕的 API tests。
- [ ] 建立 5 檔並行上傳的正確性、時間與資源使用證據。
- [ ] 建立 SSE subscriber leak／cleanup 證據。
- [ ] 建立 owner isolation 與完整 failure rollback 證據。
- [ ] 建立 English `docs/file-upload-api.md`；目前 evidence 宣稱存在但實際缺少。
- [ ] English 文件需包含 upload/list/segments/SSE contracts、限制、errors、
      authentication、範例及本機驗證步驟。
- [ ] 擴充 `validate_file_feature_local.py`，至少等待 ready 並驗證 SSE、list、
      segments；不得只驗證 upload/list。
- [ ] 讓 local validation 使用獨立 DB／upload directory，避免改動既有資料。
- [ ] 更新 e02–e10 evidence，使 status、限制與實際測試輸出一致。
- [ ] 每份 evidence 記錄環境、可重現命令、結果、失敗及對應驗收項目。
- [ ] 更新 `.devflow/status.md` 與 O03 objective，移除不正確的 completed 宣告。

---

## O03 完成條件

- [ ] T01–T10 均標示已完成，且沒有未勾選的必要驗收標準。
- [ ] 六種格式皆通過 upload、parse、ChromaDB index、SSE、ready 與 list。
- [ ] Validation、failure rollback、retry、owner isolation、pagination 與 filters
      全部具備 automated evidence。
- [ ] File Upload、File List 與 App Shell 所有使用者可見文案具備五語翻譯。
- [ ] 五語切換不會破壞 queue、SSE、filters、page 或 loaded data。
- [ ] Light/dark、responsive、Chrome/Edge、keyboard、contrast 與 design
      checklist 全部通過。
- [ ] Backend／frontend unit、integration、E2E、lint、type-check、build 與
      coverage gates 全部通過。
- [ ] English docs 與繁體中文 DevFlow evidence 可由新 session 完整重現。
- [ ] Objective、tasks、evidence 與 status 的狀態完全一致。
