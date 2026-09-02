---
meta:
  type: goal
  id: "g00-product-goals-roadmap"
  title: "Software Issue Assistant — 完整產品路線圖與目標"
  track: "requirement"
  status: "draft"
  author: human user
  generate: AI Model
  owner_role: "project-manager"
  source: "goal file + clarified interviews"
  created: "2026-08-14"
  updated: "2026-09-02"
refs:
  intent: "docs/formulation/intents/i00-software-issue-assistant-product-baseline.md"
  objective: "docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md"
  primary: "docs/workflow/interviews/i00-g00-product-goals-roadmap.md"
  related:
    - "docs/workflow/interviews/i01-i00-software-issue-assistant-product-baseline.md"
    - "docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/i03-i01-llm-connection-model-configuration.md"
    - "docs/workflow/interviews/i04-o01-llm-connection-model-configuration.md"
    - "docs/design/login.html"
    - "docs/design/logout_confirmation.html"
    - "docs/design/account_locked.html"
    - "docs/design/forbidden.html"
    - "docs/design/user_management.html"
    - "docs/design/audit_log.html"
    - "docs/design/smtp_settings.html"
    - "docs/design/personal_settings.html"
    - "docs/design/file_upload.html"
    - "docs/design/file_list.html"
    - "docs/design/issue_trace_chat.html"
    - "docs/design/feedback_history.html"
    - "docs/design/components.html"
    - "docs/design/ui-components.md"
    - "docs/engineering/architecture.md"
    - "docs/engineering/stack.md"
    - "docs/engineering/api.md"
    - "docs/engineering/testing.md"
relations:
  supersedes:
    - "docs/formulation/goals/g01-llm-connection-model-configuration.md"
  superseded_by: null
---

# Goal: Software Issue Assistant — 完整產品路線圖與目標

---

## 1. Purpose

建立 Software Issue Assistant 的完整產品基線，讓後續 intent、objective、specification、task split、implementation 與 verification 都能追溯到同一組已澄清的產品方向、功能需求、UI 設計契約與技術約束。

---

## 2. Scope

### Covers

* Software Issue Assistant 的產品願景與目標使用者。
* 完整功能需求清單：Auth、Settings、Files、Search、Feedback。
* RAG 15 欄位分類、欄位覆蓋度呈現規則與跨流程一致性。
* OSS 自主託管、React + TypeScript SPA、FastAPI、SQLite、ChromaDB、OpenAI API、JWT、使用者自配 SMTP 等已確認基線。
* UI 設計契約與目前 `docs/design/` 參考頁面。
* LLM 連線與模型設定：初始 provider families（OpenAI、Claude、Ollama）、admin-only global configuration、generation/embedding model 分開設定、test connection、無有效 LLM configuration 時的阻擋行為。
* Formulation artifact chains：g00 涵蓋產品基線與 LLM 設定兩條 intent/objective chain。

### Does Not Cover

* 不直接定義 objective 的驗收邊界。
* 不拆分 implementation phases；階段拆分保留到 task decomposition。
* 不制定 API schema、資料庫 schema、元件實作或測試案例細節。
* 不在 goal 階段決定 LLM provider 的精確 model allowlists、provider credentials/base URLs 的最終儲存機制、saved-but-untested configuration 是否可標記為 active。
* 不取代 `docs/engineering/`、`docs/design/` 或 `docs/specs/` 中更細的工程與規格文件。

---

## 3. Confirmed Decisions

* 產品方向：Software Issue Assistant 是 AI 輔助的軟體支援諮詢系統，服務 FAE、CTS 與技術支援工程師。
* 部署方向：OSS 自主託管、本地優先、降低外部服務依賴。
* 前端方向：React + TypeScript SPA，不採伺服器渲染作為基線。
* 後端方向：Python 3.12 + FastAPI REST API。
* 資料方向：SQLite 保存結構化資料、工作階段、稽核日誌與應用資料；ChromaDB 保存向量檢索資料。
* AI 方向：OpenAI API 作為預設 LLM 與 embedding provider。
* 認證方向：JWT token；不引入 Redis 作為基線依賴。
* 郵件方向：內建郵件流程，由使用者自行配置 SMTP。
* 權限方向：單一角色模型，支援 `admin` 與 `user`；後端 API 必須強制權限檢查。
* 稽核方向：稽核日誌保留 90 天。
* 檔案刪除方向：採軟刪除，提供 30 天可恢復窗口；已刪除檔案的索引內容與檔案內容在 90 天後清除。
* 搜尋方向：澄清深度不限制輪數，品質優先；使用者可跳過澄清。
* 信心度方向：以檢索片段平均相似度與結果數量加權計算；平均相似度低於 `0.6` 顯示低信心警告。
* 回饋方向：使用者評分以 5 星半星輸入，內部換算為 10 分制；AI 自評各維度採 0-10 分。
* 目標範圍：下一個 requirement objective 採完整產品版本，階段拆分延後到 task decomposition。
* LLM Provider 方向：初始 provider families 為 OpenAI、Claude、Ollama。
* LLM 設定方向：由 admin 以全域設定管理；一般 user 不可選擇模型。
* LLM 模型分離方向：Generation model configuration 與 embedding model configuration 必須分開設定。
* LLM 連線測試方向：系統提供 test connection 功能；save configuration 與 test connection 是分離操作。
* LLM 設定保存方向：Configuration 可以在 provider 目前無法連線時保存。
* LLM 阻擋方向：沒有有效 LLM configuration 時，upload/search workflows 與其他 LLM-dependent workflows 應整體 blocked。

---

## 4. Artifact Chain

| Stage         | Artifact                             | Path or Status                                                                   |
| ------------- | ------------------------------------ | -------------------------------------------------------------------------------- |
| Formulation   | Goal                                 | `docs/formulation/goals/g00-product-goals-roadmap.md`                            |
| Formulation   | Intent (Product Baseline)            | `docs/formulation/intents/i00-software-issue-assistant-product-baseline.md`      |
| Formulation   | Objective (Product Baseline)         | `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`   |
| Formulation   | Intent (LLM Configuration)           | `docs/formulation/intents/i00-software-issue-assistant-product-baseline.md` (i01 已合併) |
| Formulation   | Objective (LLM Configuration)        | `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md` (o01 已合併) |
| Specification | Functional Requirements              | `docs/specs/sfr.md`                                                              |
| Specification | Functional Requirements Boundary     | `docs/workflow/boundaries/sfr-b00-software-issue-assistant-product-baseline.md`  |
| Specification | Non-Functional Requirements          | `docs/specs/snfr.md`                                                             |
| Specification | Non-Functional Requirements Boundary | `docs/workflow/boundaries/snfr-b00-software-issue-assistant-product-baseline.md` |
| Specification | Business Analysis                    | `docs/specs/sba.md`                                                              |
| Specification | Business Analysis Boundary           | `docs/workflow/boundaries/sba-b00-software-issue-assistant-product-baseline.md`  |
| Specification | SRS                                  | `docs/specs/srs.md`                                                              |
| Specification | SRS Boundary                         | `docs/workflow/boundaries/srs-b00-software-issue-assistant-product-baseline.md`  |
| Specification | SDS                                  | `docs/specs/sds.md`                                                              |
| Specification | SDS Boundary                         | `docs/workflow/boundaries/sds-b00-software-issue-assistant-product-baseline.md`  |
| Specification | CAS                                  | `docs/specs/cas.md`                                                              |
| Specification | CAS Boundary                         | `docs/workflow/boundaries/cas-b00-software-issue-assistant-product-baseline.md`  |
| Specification | CIS                                  | `docs/specs/cis.md`                                                              |
| Specification | CIS Boundary                         | `docs/workflow/boundaries/cis-b00-software-issue-assistant-product-baseline.md`  |
| Specification | CSS                                  | `docs/specs/css.md`                                                              |
| Specification | CSS Boundary                         | `docs/workflow/boundaries/css-b00-software-issue-assistant-product-baseline.md`  |
| Specification | STS                                  | `docs/specs/sts.md`                                                              |
| Specification | STS Boundary                         | `docs/workflow/boundaries/sts-b00-software-issue-assistant-product-baseline.md`  |
| Specification | SRS Boundary (LLM)                   | `docs/workflow/boundaries/srs-b01-llm-connection-model-configuration.md`        |
| Execution     | Tasks                                | `docs/workflow/tasks/`                                                           |
| Execution     | Source Code                          | To be generated from confirmed tasks                                             |
| Execution     | Test Code                            | To be generated from confirmed tasks                                             |
| Verification  | Test Run                             | To be recorded in `docs/workflow/evidence/`                                      |

---

## 5. Product Baseline Details

### 5.1 產品願景

**Software Issue Assistant** 是一個 AI 輔助的軟體支援諮詢系統，專為現場應用工程師（FAE）、客戶技術支援（CTS）和技術支援工程師設計。

系統透過以下核心能力，將問題診斷、知識檢索和迭代回饋整合成一個統一的工作流程：
- **以問題為中心的檢索**：根據使用者提出的具體支援問題進行精準檢索
- **有證據支持的答案**：每個答案都配備結構化欄位、引用來源和可追溯證據
- **診斷推理保存**：完整記錄對話流程、澄清過程和問題演變
- **預設引用和可追溯性**：所有答案、回饋、新問題建立都保留來源連結

---

### 5.2 技術堆疊基線

#### 已確認的技術方向

| 層級           | 技術                  | 決策                                                                  |
| -------------- | --------------------- | --------------------------------------------------------------------- |
| **前端**       | React + TypeScript    | SPA 架構，不進行伺服器渲染                                            |
| **後端**       | Python 3.12 + FastAPI | REST API 架構                                                         |
| **向量檢索**   | ChromaDB              | 本地優先、可擴展的向量存儲                                            |
| **結構化儲存** | SQLite                | 應用程式資料、元資料、工作階段、稽核日誌（無需 Redis）                |
| **AI & 嵌入**  | OpenAI API            | 預設 LLM 和嵌入模型提供商                                             |
| **工作階段**   | JWT Token             | 無狀態認證，支援 OSS 自主部署                                         |
| **郵件服務**   | 用戶自配 SMTP         | 用戶提供 SMTP 伺服器參數，系統負責寄信邏輯（無外部依賴）              |
| **開發模式**   | 本地優先              | 從 ADC 文件重建、`.adc/`、`AGENTS.md`、`CLAUDE.md` 存在於本地開發分支 |

#### 預期的主要程式碼區域

**前端：**
- 應用程式外殼與導航
- 登入 / 登出 / 工作階段管理
- 個人設定頁面（語言、主題、頭像）
- 檔案上傳頁面、拖放界面與 Upload Queue
- 檔案列表、處理狀態顯示與右側檔案詳情面板
- Problem Trace Search 對話界面
- 澄清問題、結構化答案卡、內嵌完整 trace 展示
- 答案評分、回饋面板與 Chat History 分析
- 新問題建立 modal 與 Feedback History 檢視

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
- 使用者、帳號、單一角色與權限 SQLite 模式
- 檔案、片段、Problem Trace 結構與 New Issue records
- ChromaDB 集合管理
- 本地檔案存儲與版本管理

---

### 5.3 完整功能需求清單

本章統一列出所有功能需求（共 42 個），不區分版本。版本分解在後續章節進行。

#### 5.3.0 RAG 欄位分類

系統以 15 個固定 RAG 欄位支撐檔案解析、搜尋答案、澄清補充、內嵌 trace 和知識回饋。為了提升資料正確性判讀，所有 UI 與資料檢核都需將 15 個欄位歸屬到以下三個 category：

**Problem Profile**
1. `problem_description` — 問題描述
2. `observed_symptoms` — 觀察到的症狀
3. `problem_determination_method` — 問題判定方法
4. `special_environment` — 特殊環境
5. `dependencies` — 依賴項

**Cause & Scope**
6. `suspected_cause` — 懷疑原因
7. `confirmed_cause` — 確認原因
8. `affected_version` — 受影響版本
9. `impact` — 影響範圍
10. `missing_information` — 缺失資訊

**Resolution**
11. `solution` — 解決方案
12. `workaround` — 暫行方案
13. `verification` — 驗證
14. `fixed_version` — 修復版本
15. `decision` — 決策備註

欄位覆蓋度呈現規則：
- 已解析、符合或有來源支持的欄位以綠色標示
- 未解析、不符合或缺失的欄位以灰色標示
- 檔案詳情、Upload Ready、Search Answer、New Issue 和 Feedback History 需使用一致的三分類順序與狀態語意

#### 5.3.1 認證與存取控制 (Auth)

**AUTH-001: 使用者登入**
- 使用者可透過電子郵件和密碼登入
- 登入成功後建立工作階段並導向主要功能頁面
- 登入失敗顯示明確的錯誤提示（帳號不存在、密碼錯誤等）
- 登入頁面顯示載入中、提交、失敗、成功各狀態
- 登入頁面設計參考 `docs/design/login.html`

**AUTH-002: 使用者登出**
- 登出操作清除有效工作階段
- 登出後自動導向登入頁面 (`/login`)
- 提供確認對話框避免誤點
- 登出確認畫面設計參考 `docs/design/logout_confirmation.html`
- 登出確認對話框需提示目前工作階段將結束，且未儲存內容可能遺失
- 登出確認對話框提供取消與確認登出操作

**AUTH-003: 工作階段管理 (JWT-based)**
- 採用 JWT（JSON Web Token）進行無狀態工作階段管理
- 工作階段具有明確的過期時間（例如 1 小時）
- 工作階段過期時自動導向登入頁面
- 前端可透過 Token 檢查工作階段狀態
- JWT 設計理由：OSS 自主部署場景下，JWT 提供無狀態運作，無需額外服務（如 Redis）

**AUTH-004: 受保護路由與授權**
- 未驗證使用者無法訪問受保護頁面（自動重導 `/login`）
- 後端 API 對所有受保護端點進行權限檢查
- 權限不足時返回 403 Forbidden 與明確的錯誤訊息
- 403 未授權畫面設計參考 `docs/design/forbidden.html`
- 403 未授權畫面需顯示所需角色、目前角色、返回上一頁操作和聯繫管理員操作

**AUTH-005: 密碼安全**
- 密碼透過 bcrypt 或等效算法雜湊儲存
- 登入時進行密碼驗證（不返回明文）
- 支援密碼重設流程（如適用）

**AUTH-006: 單一角色權限管理**
- 系統支援 2 個角色：`admin`（管理員）和 `user`（一般使用者）
- 同一使用者帳號只能持有一種角色，不支援同時兼具 `admin` 與 `user`
- Admin 可執行：帳號建立、角色變更、查看稽核日誌、文件上傳與搜尋
- User 可執行：查看自身資料、使用文件上傳、執行問答、提交回饋
- 左側 User Management 功能按鈕只在目前使用者角色為 `admin` 時顯示
- 使用者管理頁的角色控制採單選欄位，不需要獨立 role matrix 頁面
- 權限檢查在後端 API 強制執行

**AUTH-007: 稽核與安全日誌**
- 記錄所有登入嘗試（成功和失敗）
- 記錄帳號狀態變更（啟用、未激活、鎖定、解鎖）
- 記錄重要角色異動與管理操作
- 稽核日誌包含：時間戳、使用者、操作類型、結果、IP Address
- **儲存政策：** 自動保留 90 天，之後自動刪除舊記錄
- **存取控制：** Admin 角色只讀，User 無法存取
- **隱私設計：** 記錄 IP Address 供安全稽核使用；不記錄 User-Agent 或其他非必要裝置指紋資訊

**AUTH-008: 郵件服務配置（SMTP）**
- 系統提供郵件服務（密碼重設、通知等）
- 用戶在系統設定中自行配置 SMTP 伺服器參數：主機名、埠、使用者名稱、密碼
- Admin 可在設定頁面進行 SMTP 連線測試
- 使用者執行忘記密碼 / 密碼重設流程時，系統透過已配置的 SMTP 寄送密碼重設信
- Admin 重設使用者密碼後，系統透過已配置的 SMTP 寄送臨時密碼或密碼重設連結
- 系統支援明文和 TLS/SSL 加密連線
- 郵件發送失敗時記錄錯誤日誌，不阻斷使用者操作

**AUTH-009: 帳號列表與查詢**
- Admin 可在帳號管理頁面查看所有使用者帳號
- 帳號管理頁面設計參考 `docs/design/user_management.html`
- 頁面呈現統計卡：Total users、Active、Inactive
- 列表顯示：電子郵件、角色、帳號狀態、最後登入時間、操作入口
- 支援依電子郵件、角色、狀態查詢或篩選

**AUTH-010: 帳號建立與管理**
- Admin 可建立新帳號（設定電子郵件、密碼、角色）
- 建立時發送歡迎郵件（含初始密碼或密碼重設連結）
- Admin 可透過單選角色欄位修改使用者角色
- Admin 可管理帳號啟用狀態；鎖定狀態由登入安全機制處理並可由 Admin 解鎖
- Admin 可重設使用者密碼
- 所有帳號變更操作都記錄在稽核日誌中
- 帳號操作需要確認對話框，防止誤操作

**AUTH-011: 帳號狀態管理**
- 支援帳號狀態：`active`（啟用）、`inactive`（未激活）、`locked`（鎖定）
- 啟用帳號：使用者可正常登入並依角色使用系統功能
- 未激活帳號：帳號已建立但尚未完成啟用流程，使用者不能登入
- 鎖定帳號：連續登入失敗達限制後自動鎖定（防暴力破解）
- User Management 目前以 Active / Inactive 作為列表主要狀態；Locked 由登入鎖定畫面呈現
- 帳號鎖定畫面設計參考 `docs/design/account_locked.html`
- 帳號鎖定畫面需顯示帳號、鎖定時間、失敗次數、預計解鎖時間、返回登入操作和聯繫管理員操作
- 預設鎖定提示可使用 15 分鐘等待時間；實際解鎖時間以後端帳號狀態為準
- Admin 可手動解鎖帳號或設定自動解鎖時間
- 帳號狀態變更需向帳號所有人發送通知郵件

---

#### 5.3.2 個人化與設定 (Settings)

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
- 系統至少支援以下介面語言：
  - `en-US`（英文）
  - `zh-TW`（繁體中文）
  - `zh-CN`（簡體中文）
  - `ja-JP`（日文）
  - `ko-KR`（韓語）
  - `fr-FR`（法文）
  - `es-ES`（西班牙文）
  - `ru-RU`（俄文）
  - `ar`（阿拉伯文）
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

#### 5.3.3 檔案上傳與管理 (Files)

**FILES-001: 檔案選擇與上傳**
- 使用者可透過檔案選擇對話框選擇檔案
- 使用者可透過拖放方式上傳檔案
- 支援單檔和多檔上傳
- 檔案上傳畫面需提供拖放/點選上傳區，並於同頁呈現 Upload Queue
- 上傳入口統一為 `docs/design/file_upload.html`
- 上傳時需選擇文件類型：`Ticket`、`Log`、`Wiki`、`Meeting Notes`、`Bug Report`、`Changelog`、`Issue`、`Other`

**FILES-002: 上傳佇列與進度**
- 上傳佇列顯示所有待上傳、上傳中、已完成的檔案
- 每個檔案顯示：名稱、大小、進度百分比、目前階段、錯誤提示（如有）
- 支援上傳暫停、繼續、取消操作（如適用）
- Upload Queue 需以檔案列呈現目前佇列，包含 Upload、Parsing、Indexing、Ready 四階段
- 上傳中與解析/索引中的項目需提供取消操作；Ready 項目需提供移除與欄位顯示/隱藏操作
- Ready 項目需顯示 `Ready for Search` 與已解析欄位數，例如 `7 / 15 fields parsed`

**FILES-003: 上傳管線**
- 檔案上傳管線包含 4 個階段：
  1. `Upload` — 檔案上傳到伺服器
  2. `Parsing` — 檔案解析、文字擷取
  3. `Indexing` — 向量化和索引到 ChromaDB
  4. `Ready` — 檔案就緒，可用於搜尋
- 每個階段的狀態需要清楚展示
- Ready 階段需在 `Ready for Search` 下方顯示 RAG 欄位覆蓋度，並依三個 category 分組列出 15 個欄位
- 已解析/符合的欄位以綠色標示；未解析/缺失欄位以灰色標示，以提升資料正確性判讀

**FILES-004: 檔案持久化**
- 上傳檔案被保存到本地檔案儲存
- 檔案元資料被保存到 SQLite（名稱、大小、上傳時間、狀態等）
- 檔案與其產生的片段之間保留對應關係

**FILES-005: 支援格式**
- 至少支援 Markdown、TXT、PDF、DOCX
- 單檔大小上限依目前設計為 20 MB
- 掃描版 PDF、僅影像文件等需要明確標示為不支援
- 不支援格式的上傳需要清楚的錯誤提示

**FILES-006: 文件分解**
- 上傳文件自動分解為可檢索的 evidence chunks，並映射到 Problem Trace 欄位
- 每個片段保留來源檔案的參考和位置資訊
- 片段 ID 穩定且可追溯

**FILES-007: 檔案列表**
- 使用者可在檔案列表頁面瀏覽所有上傳的檔案
- 列表顯示：文件類型、檔案名稱、大小、已解析欄位數
- 支援搜尋和篩選：處理狀態、欄位覆蓋數、文件類型
- 檔案功能的左側導覽入口需指向檔案列表頁 `docs/design/file_list.html`
- 檔案列表頁採左右分欄：左側為檔案清單，右側為目前選取檔案的詳情
- 使用者單點檔案列後，右側詳情面板需更新為該檔案的資訊

**FILES-008: 檔案操作**
- 使用者可查看檔案詳情（名稱、大小、上傳時間、狀態、已解析欄位）
- 使用者可刪除檔案（軟刪除，保留稽核記錄）
- 刪除前需要確認對話框
- 檔案詳情需包含基本資訊、RAG 欄位覆蓋度、處理時間軸與刪除操作
- RAG 欄位覆蓋度需依三個 category 分組列出完整 15 個欄位，並用綠色/灰色標示符合與缺失狀態
- 檔案詳情以 `docs/design/file_list.html` 右側面板呈現，不需要獨立檔案詳情頁

---

#### 5.3.4 搜尋與問答 (Search)

**SEARCH-001: 問題輸入與對話**
- 使用者可在 Problem Trace Search 頁面輸入支援問題
- 支援多輪對話（提出問題 → 澄清 → 回答 → 反覆迭代）
- 前端保留完整對話歷史
- 搜尋與 trace 對話頁設計參考 `docs/design/issue_trace_chat.html`

**SEARCH-002: 澄清問題**
- 當使用者提出的問題上下文不足時，系統主動提出澄清問題
- 澄清問題格式：自由文本、快速選項或其他設計支援的輸入方式
- 使用者可回答澄清問題，或透過改寫/直接送出更具體問題來推進對話
- 澄清結果附加到使用者的原始問題上下文
- **澄清深度政策：** 質量優先；持續澄清直到 15 個 RAG 欄位足以支撐可靠檢索與回答為止
- **設計目的：** 透徹診斷（非快速回答），每輪澄清補充缺失的 RAG 欄位資訊

**SEARCH-003: 檢索與匹配**
- 系統根據使用者問題（加上澄清結果）在已上傳檔案中進行向量檢索
- 檢索返回相關度排序的片段
- 檢索可應用信心度門限（例如只返回相似度 > 0.7 的結果）

**SEARCH-004: 結構化答案**
- 系統基於檢索結果產生 Problem Trace Answer
- Answer 包含固定 15 個 RAG 欄位，並依 `Problem Profile`、`Cause & Scope`、`Resolution` 三個 category 分組呈現
- 每個欄位都附帶引用的來源片段和檔案
- 已填充且有來源支持的欄位以符合狀態呈現；缺失或資訊不足欄位需清楚標示
- 答案摘要需呈現可操作資訊，例如 Solution、Affected、Fixed 等目前設計中的重點欄位

**SEARCH-005: 答案狀態**
- 系統支援 4 種主要答案狀態：
  1. `clarifying` — 等待澄清問題的回答
  2. `answering` — 正在生成答案
  3. `lowConfidence` — 答案信心度低，需要使用者審查
  4. `no_results` — 找不到相關檔案/片段
- 各狀態需要明確的視覺和文字提示

**SEARCH-006: 信心度與相似度**
- 答案顯示信心度分數（0-100%）基於檢索結果的平均相似度 + 結果數量加權
- **信心度分級：**
  - 相似度 > 0.8 → 高信心度
  - 相似度 0.6-0.8 → 中信心度
  - 相似度 < 0.6 → 低信心度（顯示警告）
- 引用的片段顯示相似度分數
- 低信心度答案（< 0.6）包含視覺警告標示，提醒用戶審查
- **視覺呈現：** 百分比 + 色彩/圖示指示器

**SEARCH-007: 內嵌 Trace**
- 答案在 `docs/design/issue_trace_chat.html` 內嵌呈現 trace，不需要獨立 `trace_tree.html`
- Trace 支援展開/收合與完整 trace 顯示/隱藏
- 每個 trace 區塊需顯示欄位名稱、值、來源文件、信心度與相似度

**SEARCH-008: 無狀態後端**
- 後端不保存使用者對話歷史
- 前端負責維護對話上下文並隨每個請求送出
- 每個檢索/答案生成請求都獨立處理

---

#### 5.3.5 知識回饋 (Feedback)

**FEEDBACK-001: 答案評分**
- 在支援的 Problem Trace Answer 上顯示評分面板
- 使用者可用星等控制輸入評分，系統與歷史分析以 10 分制呈現（例如 `8.2 / 10`）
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
- Chat History 需以 10 分制呈現平均答案評分、已評分對話數、低分對話與 New Issues created
- Chat History 需呈現評分維度趨勢：Relevance、Accuracy、Completeness、Traceability、Actionability

**FEEDBACK-005: 回饋記錄**
- 使用者提交的回饋被持久化到資料庫
- 回饋記錄包含：評分、標籤、評論、AI 自評結果、時間戳、相關答案/查詢上下文
- 回饋記錄支援查詢和檢視
- Chat History 設計參考 `docs/design/chat_history.html`

**FEEDBACK-006: 新問題建立與知識自我改進**
- 使用者可根據目前的答案建立新問題
- New Issue modal 只包含 15 個 RAG 欄位，依 `Problem Profile`、`Cause & Scope`、`Resolution` 三個 category 分組
- New Issue 不再要求 `type`、`severity`、`status`、`source` 欄位；建立後的文件類型固定視為 upload document type 的第 8 種 `Issue`
- 新問題包含：來源查詢、相關答案、15 欄 Problem Trace 欄位、連結證據
- 新問題被保存到資料庫並生成 ID
- **知識自我改進機制：** 使用者在 New Issue 中補充的缺失 RAG 欄位可成為新的 `Issue` 文件資料，後續納入檢索與欄位覆蓋度計算
- New Issue 與 Feedback History 需沿用 15 欄位三分類，讓使用者能精準標記要補充的資料類型

**FEEDBACK-007: 問題建立確認**
- 新問題建立成功後顯示確認提示
- 提示包含新問題的 ID
- 使用者可在 Feedback History 中檢視已建立的新問題記錄

**FEEDBACK-008: 回饋歷史**
- 使用者可檢視歷史回饋記錄與 New Issue 記錄
- 回饋歷史設計參考 `docs/design/feedback_history.html`
- Feedback History 支援依 Creator、Fields、Status 和 Search 篩選
- Feedback History 顯示 Open、Fields captured 等統計摘要
- Feedback History 詳情面板需顯示 Issue ID、Document type 和 15 欄 RAG field coverage

---

#### 5.3.6 LLM 連線與模型設定 (LLM Configuration)

**LLM-001: LLM Provider 與模型設定**
- 系統支援 3 個初始 LLM provider families：OpenAI、Claude、Ollama
- 由 admin 以全域設定管理 LLM provider 與模型；一般 user 不可自行選擇模型
- Generation model 與 embedding model 必須分開設定
- Admin 可在設定頁面選擇 provider、設定 credentials 與 base URL

**LLM-002: 連線測試**
- 系統提供 test connection 功能，讓 admin 可測試目前輸入或已保存的 provider 設定
- Save configuration 與 test connection 是兩個分離操作
- Configuration 可以在 provider 目前無法連線時保存

**LLM-003: LLM-Dependent Workflow 阻擋**
- 沒有有效 LLM configuration 時，upload/search workflows 與其他 LLM-dependent workflows 應整體 blocked
- 系統需提供明確的提示，引導 admin 完成 LLM 設定

---

### 5.4 功能依賴關係圖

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
          │ SETTINGS   │  │ LLM CONFIG  │  │             │
          │(個人化設定)│  │(LLM 連線)   │  │             │
          └────────────┘  └──────┬──────┘  │             │
                                 │         │             │
                          ┌──────▼──────┐  │             │
                          │ FILES       │  │ SEARCH      │
                          │ (檔案管理)   │  │ (搜尋問答)   │
                          └──────┬──────┘  └─┬───────────┘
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
- **LLM CONFIG** 依賴 AUTH（admin 權限）；FILES 和 SEARCH 依賴 LLM CONFIG（無有效 LLM 設定時 blocked）
- **FEEDBACK** 依賴 SEARCH（需要答案才能評分）
- **FILES** 完成後，SEARCH 才能完整運作

---


### 5.5 跨版本的共同設計原則

#### 可追溯性（Traceability）

所有功能設計都優先考慮證據可追溯性：
- **檔案管理：** 檔案作為證據來源，保留穩定的檔案與片段識別資料
- **搜尋與問答：** 答案的每個部分都保留證據可追溯性（引用片段 ID、檔案名稱）
- **知識回饋：** 回饋與新問題建立都保留來源查詢、答案、Problem Trace 與連結證據

#### 無狀態後端設計（Stateless Backend）

除了必要的持久化資料（使用者、檔案、回饋）外：
- 後端不保存使用者對話歷史
- 前端負責維護對話上下文並隨請求送出
- 每個請求都包含足夠的上下文以獨立處理

#### 權限強制（Permission Enforcement）

所有權限檢查都必須在後端 API 強制執行，不能只依賴前端隱藏控制項。

#### UI 設計契約（UI Design Contract）

所有 UI 都遵循 `docs/design/` 規格：
- 版面配置和狀態設計
- 互動流程和微動畫
- 響應式佈局和無障礙需求
- 設計 token（色彩、間距、排版）
- Auth 狀態畫面拆為 `logout_confirmation.html`、`account_locked.html`、`forbidden.html`
- 所有已登入頁面需提供 Logout 入口，並導向 `docs/design/logout_confirmation.html`
- Files 導覽入口為 `docs/design/file_list.html`；上傳入口統一為 `docs/design/file_upload.html`；檔案詳情以列表右側面板為主要呈現
- Problem Trace Search 和內嵌完整 trace 以 `docs/design/issue_trace_chat.html` 為準，不需要獨立 `trace_tree.html`
- RAG 15 欄位在 File Detail、Upload Ready、Search Answer、New Issue 和 Feedback History 中需使用相同三分類與綠/灰覆蓋狀態

---

## 6. Success Condition

本 goal 在以下條件都成立時可交接給下游 intent、objective 與 specification 工作：

- [ ] 產品願景、目標使用者與核心使用情境已可由本文件追溯。
- [ ] Auth、Settings、Files、Search、Feedback 的產品範圍已完整列出，且不再以版本分期切割 goal。
- [ ] RAG 15 欄位與三分類覆蓋規則已與檔案、搜尋、回饋流程一致。
- [ ] LLM 連線與模型設定的產品範圍（provider families、admin-only config、test connection、blocked workflows）已完整列出。
- [ ] 已確認決策已納入最新 interview 結果，沒有仍被標示為 open 的已解答問題。
- [ ] Artifact Chain 指向產品基線與 LLM 設定兩條 intent/objective chain。
- [ ] UI 設計契約可追溯至 `docs/design/` 與 `docs/design/ui-components.md`。
- [ ] 技術基線只作為產品 goal 的確認約束，細節交由 `docs/engineering/` 與後續 specification 展開。

---

## 7. Notes

### 7.1 文件使用順序

開始或復原工作時，請依照下列順序讀取：

```text
1. README.md                                    # 公開專案說明
2. AGENTS.md                                    # 本機 AI 代理定義
3. CLAUDE.md                                    # 本機 Claude 工作流程
4. .adc/status.md                              # 目前開發狀態
5. .adc/memory.md                              # 跨會話知識
6. docs/formulation/goals/g00-product-goals-roadmap.md  # 本文件
7. docs/engineering/architecture.md             # 技術架構深度
8. docs/engineering/stack.md                    # 堆疊細節
9. docs/formulation/intents/i00-software-issue-assistant-product-baseline.md
10. docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md
11. 相應的 UI 設計文件 (docs/design/)            # 正在實作的功能範圍
```

---

### 7.2 下游工作

基於已確認且已與 `docs/design/*.html` 對齊的 g00 目標，下一步工作包括：

- 以 `docs/formulation/intents/i00-software-issue-assistant-product-baseline.md` 作為本 goal 的唯一 intent。
- 產生 `docs/formulation/objectives/o00-software-issue-assistant-product-baseline.md`，並維持完整產品版本範圍。
- 在 task decomposition 階段再拆分 implementation phases。
- 依序補齊 SFR、SNFR、SBA、SRS、SDS、CAS、CIS、CSS、STS 與對應 boundary。
- 需要 UI 實作時，以 `docs/design/` 與 `docs/design/zh-tw/` 的設計頁面作為契約來源。

### 7.3 合併記錄

- 2026-09-02：將 `g01-llm-connection-model-configuration` 合併進本 goal，原 g01 檔案已刪除。g01 的 downstream intent（i01）、objective（o01）與相關 interview、review、boundary 檔案保留，其 goal 引用更新為指向本文件。

### 7.4 來源與維護

- 初始 goal 來源：`docs/workflow/interviews/i00-g00-product-goals-roadmap.md`。
- 最新澄清來源：`docs/workflow/interviews/i01-i00-software-issue-assistant-product-baseline.md`。
- LLM 設定來源：`docs/workflow/interviews/i02-g01-llm-connection-model-configuration.md`。
- 文件建立日期：2026-08-14。
- 上次更新：2026-09-02。
- 維護者：Software Issue Assistant Team。
