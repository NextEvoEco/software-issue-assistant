# Goal: Software Issue Assistant — 完整產品路線圖與目標

**ID:** g01-product-goals-roadmap  
**Track:** requirement + technical  
**Date:** 2026-08-14  
**Status:** draft  
**Version:** Comprehensive Roadmap v2.0 (Requirement-First)  

---

## 1. 產品願景

**Software Issue Assistant** 是一個 AI 輔助的軟體支援諮詢系統，專為現場應用工程師（FAE）、客戶技術支援（CTS）和技術支援工程師設計。

系統透過以下核心能力，將問題診斷、知識檢索和迭代回饋整合成一個統一的工作流程：
- **以問題為中心的檢索**：根據使用者提出的具體支援問題進行精準檢索
- **有證據支持的答案**：每個答案都配備結構化欄位、引用來源和可追溯證據
- **診斷推理保存**：完整記錄對話流程、澄清過程和問題演變
- **預設引用和可追溯性**：所有答案、回饋、新問題建立都保留來源連結

---

## 2. 技術堆疊基線

### 已確認的技術方向

| 層級 | 技術 | 決策 |
|-----|------|------|
| **前端** | React + TypeScript | SPA 架構，不進行伺服器渲染 |
| **後端** | Python 3.12 + FastAPI | REST API 架構 |
| **向量檢索** | ChromaDB | 本地優先、可擴展的向量存儲 |
| **結構化儲存** | SQLite | 應用程式資料、元資料、稽核日誌 |
| **AI & 嵌入** | OpenAI API | 預設 LLM 和嵌入模型提供商 |
| **開發模式** | 本地優先 | 從 ADC 文件重建、`.adc/`、`AGENTS.md`、`CLAUDE.md` 存在於本地開發分支 |

### 預期的主要程式碼區域

**前端：**
- 應用程式外殼與導航
- 登入 / 登出 / 工作階段管理
- 個人設定頁面（語言、主題、頭像）
- 檔案上傳頁面與拖放界面
- 檔案列表與處理狀態顯示
- Issue Trace Search 對話界面
- 澄清問題、結構化答案卡、Trace tree 展示
- 答案評分、回饋面板
- 新問題建立 modal

**後端：**
- 身分與會話 API
- 使用者帳號與角色管理 API
- 檔案上傳、解析、索引 API
- 檢索服務與問題判定
- 結構化答案生成服務
- 澄清問題生成服務
- 回饋與 AI 自評 API
- 新問題建立與持久化 API

**資料與儲存：**
- 使用者、帳號、角色、權限 SQLite 模式
- 檔案、片段、Issue Trace 和 Problem Trace 結構
- ChromaDB 集合管理
- 本地檔案存儲與版本管理

---

## 3. 完整功能需求清單

本章統一列出所有功能需求，不區分版本。版本分解在後續章節進行。

### 3.1 認證與存取控制 (Auth)

**AUTH-001: 使用者登入**
- 使用者可透過電子郵件和密碼登入
- 登入成功後建立工作階段並導向主要功能頁面
- 登入失敗顯示明確的錯誤提示（帳號不存在、密碼錯誤等）
- 登入頁面顯示載入中、提交、失敗、成功各狀態

**AUTH-002: 使用者登出**
- 登出操作清除有效工作階段
- 登出後自動導向登入頁面 (`/login`)
- 提供確認對話框避免誤點

**AUTH-003: 工作階段管理**
- 工作階段具有明確的過期時間（例如 1 小時）
- 工作階段過期時自動導向登入頁面
- 前端可透過 Token 檢查工作階段狀態

**AUTH-004: 受保護路由與授權**
- 未驗證使用者無法訪問受保護頁面（自動重導 `/login`）
- 後端 API 對所有受保護端點進行權限檢查
- 權限不足時返回 403 Forbidden 與明確的錯誤訊息

**AUTH-005: 密碼安全**
- 密碼透過 bcrypt 或等效算法雜湊儲存
- 登入時進行密碼驗證（不返回明文）
- 支援密碼重設流程（如適用）

**AUTH-006: 多角色權限管理**
- 系統至少支援 2 個角色：`admin`（管理員）和 `member`（成員）
- Admin 可執行：帳號建立、帳號停用/啟用、角色分配、權限管理
- Member 可執行：查看自身資料、使用文件上傳、執行問答、提交回饋
- 權限檢查在後端 API 強制執行

**AUTH-007: 稽核與安全日誌**
- 記錄所有登入嘗試（成功和失敗）
- 記錄帳號狀態變更（啟用、停用、鎖定、解鎖）
- 記錄重要權限異動
- 稽核日誌包含時間戳、使用者、操作類型、結果

---

### 3.2 個人化與設定 (Settings)

**SETTINGS-001: 個人設定頁面**
- 已登入使用者可訪問個人設定頁面
- 頁面顯示目前使用者的資料和偏好

**SETTINGS-002: 顯示名稱管理**
- 使用者可編輯和保存自己的顯示名稱
- 顯示名稱更新需要提交確認
- 成功和失敗狀態需要回饋

**SETTINGS-003: 頭像上傳**
- 使用者可上傳個人頭像
- 支援拖放和文件選擇
- 頭像限制：只接受設計規格允許的格式（例如 JPG、PNG）和大小（例如 ≤ 5MB）
- 顯示上傳進度和結果

**SETTINGS-004: 介面語言選擇**
- 系統至少支援 `zh-Hant`（繁體中文）和 `en`（英文）
- 使用者可切換語言偏好並立即生效
- 語言偏好跨工作階段保留

**SETTINGS-005: 外觀主題選擇**
- 系統至少支援 `light`、`dark` 和 `system` 三個主題選項
- `system` 主題跟隨裝置色彩偏好設定
- 主題變更立即反映到整個應用程式
- 主題偏好跨工作階段保留

**SETTINGS-006: 設定變更狀態**
- 支援「未儲存變更」警告
- 支援「儲存中」、「成功」、「失敗」、「取消」狀態
- 未儲存變更時提供保存或放棄的選項

**SETTINGS-007: 個人資料隱私**
- 個人設定只能讀取或修改目前已登入使用者的資料
- 不能查看或編輯其他使用者的個人資料

---

### 3.3 檔案上傳與管理 (Files)

**FILES-001: 檔案選擇與上傳**
- 使用者可透過檔案選擇對話框選擇檔案
- 使用者可透過拖放方式上傳檔案
- 支援單檔和多檔上傳

**FILES-002: 上傳佇列與進度**
- 上傳佇列顯示所有待上傳、上傳中、已完成的檔案
- 每個檔案顯示：名稱、大小、進度百分比、目前階段、錯誤提示（如有）
- 支援上傳暫停、繼續、取消操作（如適用）

**FILES-003: 上傳管線**
- 檔案上傳管線包含 4 個階段：
  1. `Upload` — 檔案上傳到伺服器
  2. `Parsing` — 檔案解析、文字擷取
  3. `Indexing` — 向量化和索引到 ChromaDB
  4. `Ready` — 檔案就緒，可用於搜尋
- 每個階段的狀態需要清楚展示

**FILES-004: 檔案持久化**
- 上傳檔案被保存到本地檔案儲存
- 檔案元資料被保存到 SQLite（名稱、大小、上傳時間、狀態等）
- 檔案與其產生的片段之間保留對應關係

**FILES-005: 支援格式**
- 至少支援 PDF、TXT、Markdown
- 掃描版 PDF、僅影像文件等需要明確標示為不支援
- 不支援格式的上傳需要清楚的錯誤提示

**FILES-006: 文件分解**
- 上傳文件自動分解為 Issue Trace 片段或 Problem Trace 片段
- 每個片段保留來源檔案的參考和位置資訊
- 片段 ID 穩定且可追溯

**FILES-007: 檔案列表**
- 使用者可在檔案列表頁面瀏覽所有上傳的檔案
- 列表顯示：檔案名稱、大小、上傳時間、處理狀態、已解析欄位標籤
- 支援排序（名稱、上傳時間、狀態）
- 支援搜尋和篩選

**FILES-008: 檔案操作**
- 使用者可查看檔案詳情（名稱、大小、上傳時間、狀態、已解析欄位）
- 使用者可刪除檔案（軟刪除，保留稽核記錄）
- 刪除前需要確認對話框

---

### 3.4 搜尋與問答 (Search)

**SEARCH-001: 問題輸入與對話**
- 使用者可在 Issue Trace Search 頁面輸入支援問題
- 支援多輪對話（提出問題 → 澄清 → 回答 → 反覆迭代）
- 前端保留完整對話歷史

**SEARCH-002: 澄清問題**
- 當使用者提出的問題上下文不足時，系統主動提出澄清問題
- 澄清問題格式：多選、自由文本、快速選項等
- 使用者可回答澄清問題或跳過（如允許）
- 澄清結果附加到使用者的原始問題上下文

**SEARCH-003: 檢索與匹配**
- 系統根據使用者問題（加上澄清結果）在已上傳檔案中進行向量檢索
- 檢索返回相關度排序的片段
- 檢索可應用信心度門限（例如只返回相似度 > 0.7 的結果）

**SEARCH-004: 結構化答案**
- 系統基於檢索結果產生 Issue Trace Answer
- Answer 包含固定欄位：症狀、環境、根本原因、解決方案等（根據設計定義）
- 每個欄位都附帶引用的來源片段和檔案

**SEARCH-005: 答案狀態**
- 系統支援 4 種主要答案狀態：
  1. `clarifying` — 等待澄清問題的回答
  2. `answering` — 正在生成答案
  3. `lowConfidence` — 答案信心度低，需要使用者審查
  4. `no_results` — 找不到相關檔案/片段
- 各狀態需要明確的視覺和文字提示

**SEARCH-006: 信心度與相似度**
- 答案顯示信心度分數（例如 0-100%）
- 引用的片段顯示相似度分數
- 低信心度答案包含警告標示

**SEARCH-007: Trace Tree**
- 答案以樹形結構展示問題推理過程
- Trace tree 支援展開/收合各分支
- 每個節點顯示欄位名稱、值、相關來源

**SEARCH-008: 無狀態後端**
- 後端不保存使用者對話歷史
- 前端負責維護對話上下文並隨每個請求送出
- 每個檢索/答案生成請求都獨立處理

---

### 3.5 知識回饋 (Feedback)

**FEEDBACK-001: 答案評分**
- 在支援的 Issue Trace Answer 上顯示評分面板
- 使用者可選擇評分（例如 1-5 星或好/中/差）
- 未選擇評分前，Submit Feedback 按鈕被禁用

**FEEDBACK-002: 快速標籤**
- 使用者可選擇預定義的快速標籤（例如「相關」「不完整」「錯誤」等）
- 支援多選標籤

**FEEDBACK-003: 評論**
- 使用者可輸入自由文本評論說明評分原因
- 評論是可選的

**FEEDBACK-004: AI 自我評估**
- 使用者提交回饋後，系統自動觸發 AI 自我評估
- AI 自評至少包含以下維度：
  - 相關性（答案是否回答了使用者的問題）
  - 準確性（答案是否正確）
  - 完整性（答案是否全面）
  - 可追溯性（答案是否包含清晰的來源）
  - 可操作性（答案是否可被使用者付諸行動）
- AI 自評返回各維度分數和總分

**FEEDBACK-005: 回饋記錄**
- 使用者提交的回饋被持久化到資料庫
- 回饋記錄包含：評分、標籤、評論、AI 自評結果、時間戳、相關答案/查詢上下文
- 回饋記錄支援查詢和檢視

**FEEDBACK-006: 新問題建立**
- 使用者可根據目前的答案建立新問題
- 新問題包含：來源查詢、相關答案、已檢查的 Problem Trace 欄位、連結證據
- 新問題被保存到資料庫並生成 ID

**FEEDBACK-007: 問題建立確認**
- 新問題建立成功後顯示確認提示
- 提示包含新問題的 ID 和查看連結
- 使用者可導航到新問題詳情頁面

**FEEDBACK-008: 回饋歷史**
- 使用者可檢視歷史回饋記錄
- 支援按日期、答案狀態、評分篩選
- 支援搜尋相關回饋

---

## 4. 功能依賴關係圖

```
                        ┌─────────────────┐
                        │  AUTH (認證)    │
                        │  - 登入/登出    │
                        │  - 工作階段    │
                        └────────┬────────┘
                                 │
                    ┌────────────┼────────────┐
                    │            │            │
          ┌─────────▼──┐  ┌──────▼──────┐  ┌─▼───────────┐
          │ SETTINGS   │  │ FILES       │  │ SEARCH      │
          │(個人化設定)│  │ (檔案管理)   │  │ (搜尋問答)   │
          └────────────┘  └──────┬──────┘  └─┬───────────┘
                                 │           │
                                 └─────┬─────┘
                                       │
                              ┌────────▼────────┐
                              │ FEEDBACK       │
                              │ (知識回饋)      │
                              └─────────────────┘
```

**依賴說明：**
- **AUTH** 是基礎，所有功能都依賴認證
- **SETTINGS** 獨立於其他功能（除 AUTH）
- **FILES** 和 **SEARCH** 相互依賴：
  - FILES 提供已索引的文件給 SEARCH 使用
  - SEARCH 需要 FILES 中的文件才能進行檢索
- **FEEDBACK** 依賴 SEARCH（需要答案才能評分）
- **FILES** 完成後，SEARCH 才能完整運作

---

## 5. 版本分解 — 根據依賴關係推導

基於上述依賴關係，產品版本按如下方式分解：

### **Version 1: 基礎框架 + 認證 (Foundation & Authentication)**

**功能集合：** AUTH（完整）+ 基礎 SETTINGS（語言/主題）

**為什麼先做：**
- 認證是所有其他功能的基礎
- 個人化設定提升用戶體驗
- 提供完整的登入/登出流程

**包含的 FR：**
- AUTH-001 ~ AUTH-007
- SETTINGS-001, 004, 005, 006（語言、主題、狀態管理）

**預期工作量：** 3-4 週

**交付物：**
- 登入/登出/工作階段管理完整
- 多角色權限系統完整
- 語言/主題選擇完整
- 稽核日誌系統

---

### **Version 2: 個人化設定完成 (User Personalization)**

**功能集合：** SETTINGS（完整）

**為什麼接下來做：**
- 依賴於 V1 的認證框架
- 獨立於 FILES 和 SEARCH
- 提升用戶滿意度

**包含的 FR：**
- SETTINGS-001 ~ SETTINGS-007

**預期工作量：** 2-3 週

**交付物：**
- 顯示名稱編輯
- 頭像上傳
- 完整的個人設定 UI

---

### **Version 3: 檔案管理 (File Management)**

**功能集合：** FILES（完整）

**為什麼接下來做：**
- 依賴於 V1 的認證框架
- 為 V4 SEARCH 準備資料

**包含的 FR：**
- FILES-001 ~ FILES-008

**預期工作量：** 3-4 週

**交付物：**
- 完整的上傳管線（Upload → Parsing → Indexing → Ready）
- 檔案列表與管理
- 文件分解和片段產生

---

### **Version 4: 搜尋與問答 (Search & QA)**

**功能集合：** SEARCH（完整）

**為什麼接下來做：**
- 依賴於 V1 認證和 V3 檔案管理
- 核心的用戶價值實現

**包含的 FR：**
- SEARCH-001 ~ SEARCH-008

**預期工作量：** 4-5 週

**交付物：**
- 完整的 Issue Trace Search 流程
- 澄清問題機制
- 結構化答案生成
- 信心度和相似度顯示

---

### **Version 5: 知識回饋 (Knowledge Feedback)**

**功能集合：** FEEDBACK（完整）

**為什麼最後做：**
- 依賴於 V4 SEARCH 完成
- 優化和學習迴圈

**包含的 FR：**
- FEEDBACK-001 ~ FEEDBACK-008

**預期工作量：** 3-4 週

**交付物：**
- 答案評分面板
- AI 自我評估系統
- 新問題建立流程
- 回饋歷史追蹤

---

## 6. 跨版本的共同設計原則

### 可追溯性（Traceability）

所有版本的設計都優先考慮證據可追溯性：
- **V3 (FILES)：** 檔案作為證據來源，保留穩定的檔案與片段識別資料
- **V4 (SEARCH)：** 答案的每個部分都保留證據可追溯性（引用片段 ID、檔案名稱）
- **V5 (FEEDBACK)：** 回饋與新問題建立都保留來源查詢、答案、Problem Trace 與連結證據

### 無狀態後端設計（Stateless Backend）

除了必要的持久化資料（使用者、檔案、回饋）外：
- 後端不保存使用者對話歷史
- 前端負責維護對話上下文並隨請求送出
- 每個請求都包含足夠的上下文以獨立處理

### 權限強制（Permission Enforcement）

所有權限檢查都必須在後端 API 強制執行，不能只依賴前端隱藏控制項。

### UI 設計契約（UI Design Contract）

所有 UI 都遵循 `docs/design/` 規格：
- 版面配置和狀態設計
- 互動流程和微動畫
- 響應式佈局和無障礙需求
- 設計 token（色彩、間距、排版）

---

## 7. 已確認的技術決策

### 保留堆疊決策

| 決策 | 狀態 | 理由 |
|------|------|------|
| 前端為 React SPA | ✅ 確認 | 客戶端支援、更好的互動性 |
| 後端為 FastAPI REST API | ✅ 確認 | 現代化、型別安全、易於擴展 |
| ChromaDB 向量檢索 | ✅ 確認 | 本地優先、可擴展、易於整合 |
| SQLite 結構化資料 | ✅ 確認 | 開發便利、無需外部服務 |
| OpenAI API 預設 LLM | ✅ 確認 | 功能完整、模型多樣 |
| 本地可執行 | ✅ 確認 | 開發效率、降低初期部署複雜度 |

### 待決的技術選項

| 項目 | 決策時機 | 選項 |
|------|---------|------|
| Token 格式 | V1 實施時 | JWT vs Opaque Token |
| Email 服務 | V1 實施時 | SendGrid vs SMTP vs Mock |
| Session 儲存 | V1 實施時 | Database vs Redis |
| 審計日誌範圍 | V1/V2 確認 | MVP vs 完整版 |

---

## 8. UI 設計追蹤與缺失項目

### Version 1 - Authentication & Access Management

**需要的 UI 頁面：**

| 頁面 | 檔案位置 | 狀態 | 待補項目 |
|-----|---------|------|---------|
| Login | docs/design/auth/login.html | ⏳ 進行中 | - |
| User Management | docs/design/admin/user_management.html | ⏳ 進行中 | - |
| 登出確認 Modal | docs/design/auth/logout_confirmation.html | ❌ 待建立 | 交互設計、視覺樣式 |
| 帳號鎖定提示 | docs/design/auth/account_locked.html | ❌ 待建立 | 狀態指示、恢復流程 |
| 403 錯誤頁 | docs/design/auth/unauthorized.html | ❌ 待建立 | 錯誤訊息、建議行動 |

**待補項目：**
- ⚠️ 角色權限矩陣的 UI 表示
- ⚠️ 稽核日誌的檢視頁面（Admin 用）
- ⚠️ 帳號狀態變更流程（啟用、停用、鎖定）

---

### Version 2 - User Personalization

**需要的 UI 頁面：**

| 頁面 | 檔案位置 | 狀態 | 待補項目 |
|-----|---------|------|---------|
| Personal Settings | docs/design/settings/personal_settings.html | ⏳ 進行中 | - |
| 頭像上傳區域 | docs/design/settings/avatar_upload.html | ❌ 待建立 | 拖放、預覽、移除 |
| 語言選擇 | docs/design/settings/language_selector.html | ❌ 待建立 | 下拉菜單、實時切換 |
| 主題選擇 | docs/design/settings/theme_selector.html | ❌ 待建立 | 選項按鈕、即時預覽 |
| 保存狀態 Toast | docs/design/settings/save_toast.html | ❌ 待建立 | 成功、失敗、載入中 |

**待補項目：**
- ⚠️ 未儲存變更的警告機制
- ⚠️ 系統主題變更的即時監聽反饋
- ⚠️ 頭像上傳的大小限制提示

---

### Version 3 - File Management

**需要的 UI 頁面：**

| 頁面 | 檔案位置 | 狀態 | 待補項目 |
|-----|---------|------|---------|
| File Upload | docs/design/files/file_upload.html | ⏳ 進行中 | - |
| File List | docs/design/files/file_list.html | ⏳ 進行中 | - |
| 上傳進度卡 | docs/design/files/upload_progress_card.html | ❌ 待建立 | 進度分段、錯誤狀態 |
| 檔案詳情 | docs/design/files/file_metadata_detail.html | ❌ 待建立 | 欄位標籤、狀態時間軸 |
| 解析失敗提示 | docs/design/files/parsing_error_modal.html | ❌ 待建立 | 錯誤訊息、重試選項 |

**待補項目：**
- ⚠️ 大檔案上傳的進度分段展示
- ⚠️ 不支援格式的錯誤提示
- ⚠️ 已解析欄位的可視化標籤
- ⚠️ 檔案刪除確認流程

---

### Version 4 - Search & QA

**需要的 UI 頁面：**

| 頁面 | 檔案位置 | 狀態 | 待補項目 |
|-----|---------|------|---------|
| Issue Trace Search | docs/design/search/issue_trace_search.html | ⏳ 進行中 | - |
| 澄清問題卡 | docs/design/search/clarifying_question_card.html | ❌ 待建立 | 問題呈現、快速回答 |
| 結構化答案卡 | docs/design/search/structured_answer_card.html | ❌ 待建立 | 欄位佈局、引用顯示 |
| Trace Tree | docs/design/search/trace_tree_view.html | ❌ 待建立 | 樹形結構、展開收合 |
| 無結果狀態 | docs/design/search/no_results_state.html | ❌ 待建立 | 提示訊息、替代行動 |
| 低信心警告 | docs/design/search/low_confidence_warning.html | ❌ 待建立 | 信心度視覺化 |

**待補項目：**
- ⚠️ 澄清問題的分支邏輯表示
- ⚠️ 證據引用的點擊展開效果
- ⚠️ 對話歷史的載入和滾動
- ⚠️ 答案信心度百分比或顏色指示
- ⚠️ 片段相似度分數展示

---

### Version 5 - Knowledge Feedback

**需要的 UI 頁面：**

| 頁面 | 檔案位置 | 狀態 | 待補項目 |
|-----|---------|------|---------|
| 評分面板 | docs/design/feedback/rating_panel.html | ❌ 待建立 | 評分按鈕、標籤、評論 |
| AI 自評卡 | docs/design/feedback/ai_self_assessment_card.html | ❌ 待建立 | 維度視覺化、分數展示 |
| 新問題 Modal | docs/design/feedback/new_issue_modal.html | ❌ 待建立 | 表單、欄位選擇、提交 |
| 建立成功確認 | docs/design/feedback/issue_created_confirmation.html | ❌ 待建立 | ID 顯示、連結導航 |
| 回饋歷史 | docs/design/feedback/feedback_history_view.html | ❌ 待建立 | 列表、篩選、搜尋 |

**待補項目：**
- ⚠️ 評分按鈕的設計（星號/數字/emoji）
- ⚠️ 快速標籤的預設選項
- ⚠️ AI 自評各維度的視覺化（進度條/圓形）
- ⚠️ Problem Trace 欄位與原始欄位的映射
- ⚠️ 回饋提交前的最終確認

---

### 共享 UI 元件庫

| 元件 | 設計狀態 | 位置 |
|-----|---------|------|
| Button（各狀態） | ❌ 待建立 | docs/design/tokens/buttons.html |
| Input 欄位 | ❌ 待建立 | docs/design/tokens/inputs.html |
| Modal / Dialog | ❌ 待建立 | docs/design/tokens/modals.html |
| Toast / Notification | ❌ 待建立 | docs/design/tokens/toasts.html |
| Table 表格 | ❌ 待建立 | docs/design/tokens/tables.html |
| Card 卡片 | ❌ 待建立 | docs/design/tokens/cards.html |
| Badge / Tag | ❌ 待建立 | docs/design/tokens/badges.html |
| Progress Bar | ❌ 待建立 | docs/design/tokens/progress.html |
| Loader / Skeleton | ❌ 待建立 | docs/design/tokens/loaders.html |

---

### 待建立的設計系統文件

- ⚠️ `docs/design/design-system.md` — 完整的設計系統規範
- ⚠️ `docs/design/accessibility-guidelines.md` — WCAG 2.1 AA 合規指南
- ⚠️ `docs/design/responsive-breakpoints.md` — 各裝置的響應式規則
- ⚠️ `docs/design/interaction-patterns.md` — 常見互動模式（展開、拖放等）
- ⚠️ `docs/design/design-tokens.md` — 色彩、排版、間距 token 定義

---

## 9. 成功條件

本 goal 在以下情況下完成：

- ✅ 產品願景已明確定義
- ✅ 技術堆疊已確認並取得共識
- ✅ 完整功能需求清單已列出（不區分版本）
- ✅ 功能依賴關係圖已明確
- ✅ 版本分解根據依賴關係自動推導
- ✅ 每個版本的核心功能、UI 設計參考已定義
- ✅ 可追溯性、無狀態後端等跨版本設計原則已確立
- ✅ 文件使用順序已明確，便於新貢獻者快速上手
- ✅ 後續 Objective、Task 和實施工作有清晰的依賴關係

---

## 10. 文件使用順序

開始或復原工作時，請依照下列順序讀取：

```text
1. README.md                                    # 公開專案說明
2. AGENTS.md                                    # 本機 AI 代理定義
3. CLAUDE.md                                    # 本機 Claude 工作流程
4. .adc/status.md                              # 目前開發狀態
5. .adc/memory.md                              # 跨會話知識
6. docs/formulation/goals/g01-product-goals-roadmap.md  # 本文件
7. docs/engineering/architecture.md             # 技術架構深度
8. docs/engineering/stack.md                    # 堆疊細節
9. 相應版本的 Objective 文件                    # 按版本順序
10. 相應版本的 UI 設計文件 (docs/design/)       # 正在實施的版本
```

---

## 11. 下游工作

| 工作項目 | 優先級 | 預計開始 | 依賴 |
|---------|--------|---------|------|
| **V1 Objective 規劃** | 🔴 高 | 立即 | 本 Goal 完成 |
| **V1 UI 設計完成** | 🔴 高 | 本週 | 本 Goal 完成 |
| **V1 實施與測試** | 🔴 高 | 規劃完成後 | V1 Objective + UI Design |
| **V2-V5 Goal 規劃** | 🟡 中 | V1 50% 時 | V1 開發進度 |
| **設計系統文件** | 🟡 中 | V1 實施時 | 本 Goal 完成 |
| **技術背景文件更新** | 🟡 中 | 持續 | 各版本進度 |

---

**文件建立日期：** 2026-08-14  
**上次更新：** 2026-08-14  
**版本：** 2.0 (Requirement-First Approach)  
**維護者：** Software Issue Assistant Team
