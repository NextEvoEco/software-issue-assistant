# UI 需求彙整 — Software Issue Assistant (g00)

**文件建立日期：** 2026-08-14  
**基礎來源：** docs/formulation/goals/g00-product-goals-roadmap.md  
**用途：** 為 Claude Design 提供清晰的 UI 設計需求清單

---

## 📋 總覽

- **總功能需求數：** 42 個（AUTH-001 ~ FEEDBACK-008）
- **UI 相關功能數：** 36 個（涵蓋所有用戶面向模組）
- **已有設計檔案：** 6 個（Login、User Management、File Upload、File List、Issue Trace Search）
- **待建立設計：** 30+ 個（詳見下方檢查清單）

---

## 🎯 優先級別

| 優先級 | 模組               | 依賴關係 | 預計工作 |
| ------ | ------------------ | -------- | -------- |
| 🔴 P0   | **認證與帳號管理** | 基礎層   | 4 週     |
| 🟠 P1   | **個人化設定**     | 依賴 P0  | 3 週     |
| 🟡 P2   | **檔案管理**       | 依賴 P0  | 4 週     |
| 🟢 P3   | **搜尋與問答**     | 依賴 P2  | 5 週     |
| 🔵 P4   | **知識回饋**       | 依賴 P3  | 4 週     |

---

## 🔴 P0: 認證與帳號管理 (AUTH)

### 核心需求
- **總需求數：** 11 (AUTH-001 ~ AUTH-011)
- **UI 相關數：** 8 個
- **設計來源：** g00 § 3.1 認證與存取控制

### UI 設計檢查清單

#### 已有設計
- [x] **Login 頁面** (`docs/design/auth/login.html`)
  - 功能：AUTH-001
  - 狀態：進行中 ⏳
  
- [x] **User Management** (`docs/design/admin/user_management.html`)
  - 功能：AUTH-006, AUTH-009, AUTH-010, AUTH-011
  - 狀態：進行中 ⏳

#### 待建立設計
- [ ] **Logout 確認 Modal** (`docs/design/auth/logout_confirmation.html`)
  - 功能：AUTH-002
  - 需求：確認對話框、視覺樣式
  - 優先級：🔴 高
  
- [ ] **稽核日誌查看頁面** (`docs/design/admin/audit_log_viewer.html`)
  - 功能：AUTH-007
  - 需求：
    - 日誌列表（時間戳、使用者、操作類型、結果）
    - 時間範圍篩選（90 天內）
    - 操作類型篩選（登入、帳號變更、權限異動）
    - 使用者篩選
  - 優先級：🔴 高
  
- [ ] **SMTP 設定頁面** (`docs/design/admin/smtp_settings.html`)
  - 功能：AUTH-008
  - 需求：
    - SMTP 參數輸入表單（主機名、埠、使用者名稱、密碼）
    - 連線測試按鈕
    - TLS/SSL 選擇
    - 成功/失敗狀態提示
  - 優先級：🔴 高

- [ ] **帳號鎖定提示** (`docs/design/auth/account_locked.html`)
  - 功能：AUTH-011 (locked 狀態)
  - 需求：狀態指示、恢復流程說明、聯絡 Admin 選項
  - 優先級：🟠 中
  
- [ ] **403 授權錯誤頁** (`docs/design/auth/unauthorized.html`)
  - 功能：AUTH-004
  - 需求：清晰的錯誤訊息、權限不足說明、返回上一頁選項
  - 優先級：🟠 中

### 視覺元件需求
- ❌ 角色權限矩陣 UI 表示（table/matrix 展示 role × permission）
- ❌ 帳號狀態徽章（active/inactive/locked）
- ❌ 帳號建立 Modal 表單
- ❌ 密碼重設確認對話

---

## 🟠 P1: 個人化設定 (SETTINGS)

### 核心需求
- **總需求數：** 7 (SETTINGS-001 ~ SETTINGS-007)
- **UI 相關數：** 7 個
- **設計來源：** g00 § 3.2 個人化與設定

### UI 設計檢查清單

#### 已有設計
- [x] **Personal Settings 頁面** (`docs/design/settings/personal_settings.html`)
  - 功能：SETTINGS-001, 002, 003, 004, 005, 006, 007
  - 狀態：進行中 ⏳

#### 待建立設計
- [ ] **頭像上傳區域** (`docs/design/settings/avatar_upload.html`)
  - 功能：SETTINGS-003
  - 需求：
    - 拖放上傳
    - 檔案預覽
    - 移除按鈕
    - 大小限制提示（≤ 5MB）
    - 進度條
  - 優先級：🟠 中
  
- [ ] **語言選擇器** (`docs/design/settings/language_selector.html`)
  - 功能：SETTINGS-004
  - 需求：
    - 下拉菜單或按鈕組（zh-Hant / en）
    - 實時切換
    - 選中狀態指示
  - 優先級：🟠 中
  
- [ ] **主題選擇器** (`docs/design/settings/theme_selector.html`)
  - 功能：SETTINGS-005
  - 需求：
    - 選項按鈕（light / dark / system）
    - 即時預覽（背景、文字顏色變更）
    - 選中狀態清晰指示
  - 優先級：🟠 中
  
- [ ] **保存狀態 Toast** (`docs/design/settings/save_toast.html`)
  - 功能：SETTINGS-006
  - 需求：
    - 狀態類型：儲存中、成功、失敗、取消
    - 圖示 + 訊息
    - 自動消失時間
    - 位置：右下角或上方中央
  - 優先級：🟠 中

### 視覺元件需求
- ❌ 未儲存變更警告 Modal
- ❌ 系統主題變更即時監聽反饋
- ❌ 頭像上傳進度條

---

## 🟡 P2: 檔案管理 (FILES)

### 核心需求
- **總需求數：** 8 (FILES-001 ~ FILES-008)
- **UI 相關數：** 8 個
- **設計來源：** g00 § 3.3 檔案上傳與管理

### UI 設計檢查清單

#### 已有設計
- [x] **File Upload 頁面** (`docs/design/files/file_upload.html`)
  - 功能：FILES-001, 002, 003, 005
  - 狀態：進行中 ⏳
  
- [x] **File List 頁面** (`docs/design/files/file_list.html`)
  - 功能：FILES-007
  - 狀態：進行中 ⏳

#### 待建立設計
- [ ] **上傳進度卡** (`docs/design/files/upload_progress_card.html`)
  - 功能：FILES-002, 003
  - 需求：
    - 檔名、大小、進度百分比
    - 4 個階段進度：Upload → Parsing → Indexing → Ready
    - 各階段進度分段顯示
    - 錯誤狀態（失敗原因）
    - 暫停/繼續/取消按鈕
  - 優先級：🟡 高
  
- [ ] **檔案詳情頁** (`docs/design/files/file_metadata_detail.html`)
  - 功能：FILES-008
  - 需求：
    - 基本信息：名稱、大小、上傳時間、狀態
    - 已解析 RAG 欄位標籤展示（15 欄位標記哪些已填充）
    - 狀態時間軸（Upload → Parsing → Indexing → Ready 時間戳）
    - 刪除按鈕（帶確認）
  - 優先級：🟡 高
  
- [ ] **解析失敗提示** (`docs/design/files/parsing_error_modal.html`)
  - 功能：FILES-005
  - 需求：
    - 錯誤訊息清晰呈現
    - 不支援格式說明（掃描 PDF、影像檔等）
    - 重試 / 返回選項
  - 優先級：🟡 中

### 視覺元件需求
- ❌ 大檔案上傳進度分段展示
- ❌ 已解析欄位的可視化標籤（15 個 RAG 欄位的覆蓋度指示）
- ❌ 檔案刪除確認流程

---

## 🟢 P3: 搜尋與問答 (SEARCH)

### 核心需求
- **總需求數：** 8 (SEARCH-001 ~ SEARCH-008)
- **UI 相關數：** 8 個
- **設計來源：** g00 § 3.4 搜尋與問答

### 重要設計決策（來自 i00 訪談）
- ✅ 澄清問題無輪數限制（質量優先）
- ✅ 信心度評分基於平均相似度 (0.8/0.6 閾值)
- ✅ 低信心度 (< 0.6) 顯示警告
- ✅ RAG 15 個欄位用於答案結構

### UI 設計檢查清單

#### 已有設計
- [x] **Issue Trace Search 對話界面** (`docs/design/search/issue_trace_search.html`)
  - 功能：SEARCH-001, 005, 008
  - 狀態：進行中 ⏳

#### 待建立設計
- [ ] **澄清問題卡** (`docs/design/search/clarifying_question_card.html`)
  - 功能：SEARCH-002
  - 需求：
    - 問題文本呈現
    - 多選輸入（快速選項 / 文本框 / 多選按鈕）
    - 提交 / 跳過按鈕
    - 不同問題格式的展示（開放式、多選、單選）
    - 分支邏輯表示（若選擇 A 則追問 A1, A2 等）
  - 優先級：🟢 高
  
- [ ] **結構化答案卡** (`docs/design/search/structured_answer_card.html`)
  - 功能：SEARCH-004, 005, 006
  - 需求：
    - RAG 15 欄位的結構化展示（症狀、環境、原因、解決方案等）
    - 每個欄位附帶引用片段和檔案名稱
    - 可點擊展開證據引用
    - 信心度顯示（百分比 + 視覺指示）
    - 答案狀態指示（clarifying / answering / lowConfidence / no_results）
  - 優先級：🟢 高
  
- [ ] **Trace Tree 視覺化** (`docs/design/search/trace_tree_view.html`)
  - 功能：SEARCH-007
  - 需求：
    - 樹形結構展示問題推理過程
    - 展開/收合各分支互動
    - 節點顯示欄位名稱、值、來源
    - 適應深層嵌套（多層推理路徑）
    - 可視化連接線和層級關係
  - 優先級：🟢 中
  
- [ ] **無結果狀態** (`docs/design/search/no_results_state.html`)
  - 功能：SEARCH-005 (no_results 狀態)
  - 需求：
    - 提示訊息（未找到相關檔案）
    - 建議行動（上傳更多檔案、修改搜尋詞等）
    - 新問題建立連結（FEEDBACK-006）
  - 優先級：🟢 中
  
- [ ] **低信心度警告** (`docs/design/search/low_confidence_warning.html`)
  - 功能：SEARCH-006
  - 需求：
    - 信心度百分比顯示
    - 視覺警告指示（色彩 / 圖示）
    - 相似度分數解釋
    - 建議查閱原始文件

### 視覺元件需求
- ❌ 澄清問題的分支邏輯動態表示（若選 A → 顯示 A1, A2）
- ❌ 證據引用的點擊展開效果
- ❌ 對話歷史的滾動加載
- ❌ 答案信心度的視覺化（進度條 / 色彩 / 數字）
- ❌ 片段相似度分數徽章

---

## 🔵 P4: 知識回饋 (FEEDBACK)

### 核心需求
- **總需求數：** 8 (FEEDBACK-001 ~ FEEDBACK-008)
- **UI 相關數：** 8 個
- **設計來源：** g00 § 3.5 知識回饋

### 重要設計決策（來自 i00 訪談）
- ✅ 新問題自動建立補充票（enrichment ticket）
- ✅ 補充票記錄新增的 RAG 欄位資訊
- ✅ 自動豐富知識庫（self-improvement loop）

### UI 設計檢查清單

#### 待建立設計
- [ ] **評分面板** (`docs/design/feedback/rating_panel.html`)
  - 功能：FEEDBACK-001, 002, 003
  - 需求：
    - 評分輸入（星號 / 數字 / emoji 設計待定）
    - 快速標籤多選（相關、不完整、錯誤等預設選項）
    - 評論文本框（可選）
    - 提交 / 取消按鈕
    - 未選評分時提交按鈕禁用
  - 優先級：🔵 高
  
- [ ] **AI 自評卡** (`docs/design/feedback/ai_self_assessment_card.html`)
  - 功能：FEEDBACK-004
  - 需求：
    - 5 個維度展示：相關性、準確性、完整性、可追溯性、可操作性
    - 各維度分數視覺化（進度條 / 圓形進度 / 數字）
    - 總分計算和呈現
    - 維度說明 tooltip
  - 優先級：🔵 高
  
- [ ] **新問題建立 Modal** (`docs/design/feedback/new_issue_modal.html`)
  - 功能：FEEDBACK-006
  - 需求：
    - 表單：來源查詢、相關答案、Problem Trace 欄位選擇
    - 15 個 RAG 欄位的勾選（選擇此次補充的欄位）
    - 證據連結（自動帶上當前答案）
    - 提交按鈕
    - 清晰的說明文本（這是補充現有知識庫的操作）
  - 優先級：🔵 高
  
- [ ] **建立成功確認** (`docs/design/feedback/issue_created_confirmation.html`)
  - 功能：FEEDBACK-007
  - 需求：
    - 新問題 ID 顯示
    - 「查看詳情」連結
    - 「返回」按鈕
    - 成功狀態視覺化
  - 優先級：🔵 中
  
- [ ] **回饋歷史檢視** (`docs/design/feedback/feedback_history_view.html`)
  - 功能：FEEDBACK-005, 008
  - 需求：
    - 回饋記錄列表（時間、答案、評分、標籤、狀態）
    - 篩選：按日期範圍、答案狀態、評分等級
    - 搜尋框
    - 詳情檢視（展開查看完整評論 / AI 自評）
    - 分頁 / 無限滾動
  - 優先級：🔵 中

### 視覺元件需求
- ❌ 評分按鈕的設計決策（1-5 星 vs 好/中/差 vs emoji）
- ❌ 快速標籤的預設選項集合
- ❌ AI 自評各維度的視覺化風格統一性
- ❌ Problem Trace 欄位與原始 15 欄的映射視覺化
- ❌ 回饋提交前的最終確認對話

---

## 📦 共享 UI 元件庫

### 核心元件（需設計系統規範）

| 元件                                                      | 設計狀態 | 檔案位置                           | 相關功能                   |
| --------------------------------------------------------- | -------- | ---------------------------------- | -------------------------- |
| **Button** (Normal / Hover / Active / Disabled / Loading) | ❌ 待建立 | `docs/design/tokens/buttons.html`  | 全局                       |
| **Input 欄位** (Text / Password / Email / Textarea)       | ❌ 待建立 | `docs/design/tokens/inputs.html`   | SETTINGS-002, FEEDBACK-003 |
| **Modal / Dialog**                                        | ❌ 待建立 | `docs/design/tokens/modals.html`   | AUTH-002, FEEDBACK-006     |
| **Toast / Notification**                                  | ❌ 待建立 | `docs/design/tokens/toasts.html`   | SETTINGS-006               |
| **Table / List**                                          | ❌ 待建立 | `docs/design/tokens/tables.html`   | AUTH-009, FEEDBACK-008     |
| **Card**                                                  | ❌ 待建立 | `docs/design/tokens/cards.html`    | SEARCH-004, FEEDBACK-001   |
| **Badge / Tag**                                           | ❌ 待建立 | `docs/design/tokens/badges.html`   | FILES-007, FEEDBACK-002    |
| **Progress Bar / Ring**                                   | ❌ 待建立 | `docs/design/tokens/progress.html` | FILES-003, FEEDBACK-004    |
| **Loader / Skeleton**                                     | ❌ 待建立 | `docs/design/tokens/loaders.html`  | SEARCH-005 (answering)     |

### 設計系統文件（待建立）

- [ ] `docs/design/design-system.md` — 完整規範（色彩、排版、間距、陰影、圓角等）
- [ ] `docs/design/accessibility-guidelines.md` — WCAG 2.1 AA 合規要求
- [ ] `docs/design/responsive-breakpoints.md` — 各裝置響應式規則
- [ ] `docs/design/interaction-patterns.md` — 常見互動（展開、拖放、滾動加載等）
- [ ] `docs/design/design-tokens.md` — CSS 變數定義

---

## 🔗 RAG 15 欄位快速參考

設計時需保留以下結構化欄位在答案和回饋中的可視化表示：

1. **problem_description** — 問題描述
2. **observed_symptoms** — 觀察到的症狀
3. **problem_determination_method** — 問題判定方法
4. **special_environment** — 特殊環境
5. **dependencies** — 依賴項
6. **suspected_cause** — 懷疑原因
7. **confirmed_cause** — 確認原因
8. **solution** — 解決方案
9. **workaround** — 暫行方案
10. **verification** — 驗證
11. **affected_version** — 受影響版本
12. **fixed_version** — 修復版本
13. **impact** — 影響範圍
14. **decision** — 決策備註
15. **missing_information** — 缺失資訊

**用於：**
- SEARCH-004 結構化答案卡（顯示已填充欄位）
- SEARCH-007 Trace Tree（樹形展示推理路徑）
- FILES-008 檔案詳情（標記欄位覆蓋度）
- FEEDBACK-006 新問題 Modal（勾選補充的欄位）

---

## 📅 工作建議

### 第一批（P0 認證）- 第 1-4 週
1. Logout 確認 Modal
2. 稽核日誌查看頁面
3. SMTP 設定頁面
4. 帳號相關視覺元件

### 第二批（P1 設定）- 第 5-7 週
1. 頭像上傳區域
2. 語言 & 主題選擇器
3. 保存狀態 Toast
4. 設定頁面完善

### 第三批（P2 檔案）- 第 8-11 週
1. 上傳進度卡（4 個階段可視化）
2. 檔案詳情頁（RAG 欄位標記）
3. 解析失敗提示

### 第四批（P3 搜尋）- 第 12-16 週
1. 澄清問題卡（分支邏輯）
2. 結構化答案卡（15 欄位）
3. Trace Tree 視覺化

### 第五批（P4 回饋）- 第 17-20 週
1. 評分面板
2. AI 自評卡（5 個維度）
3. 新問題建立 Modal（補充票）

### 設計系統（平行進行）
- 色彩、排版、間距 token
- 共享元件庫（Button、Input、Modal、Toast 等）
- 無障礙規範

---

## 📞 與 Claude Design 配合

**Claude Design 讀取順序：**
1. 本檔案（ui-requirements.md）— 快速理解全景和優先級
2. g00-product-goals-roadmap.md § 3 — 功能詳細需求
3. 現有設計檔案（docs/design/*） — 風格參考和設計決策
4. 15 欄位說明（本檔案）— 答案結構設計

**交付物：**
- 創建 HTML/Figma 設計檔案
- 更新本檔案中的「✅ 已有設計」欄位
- 標記依賴和相互引用

---

**最後更新：** 2026-08-14  
**維護者：** Product Goals (g00)
