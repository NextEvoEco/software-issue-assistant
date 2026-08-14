# 技術堆疊

> **語言：** zh-Hant
> **狀態：** 已確認基線，待實作佐證。
> **主要來源：** `docs/formulation/goals/a01-technical-stack.md`

---

## 1. 文件邊界

本文件記錄 `Software Issue Assistant` 試用 SaaS 平台的技術堆疊基線。

目前此文件依據 goal `a01-technical-stack` 建立，代表架構方向已確認，但尚未由原始碼、dependency manifest、lockfile、runtime configuration 或測試報告證明已實作完成。

在實作產生後，應以實際檔案更新版本、套件、命令、環境變數與部署細節。

---

## 2. 已確認技術方向

### 產品型態

- **產品名稱：** `Software Issue Assistant`
- **產品類型：** 可展示、可試用的 AI 輔助軟體支援 SaaS 平台
- **主要入口：** 瀏覽器
- **狀態：** confirmed baseline
- **來源：** `docs/formulation/goals/a01-technical-stack.md`

### 核心能力

- 註冊與登入
- organization/product 層級資料邊界
- 使用者自帶 OpenAI API key（BYOK）
- 前端在每次模型相關請求中帶入使用者 key
- 後端不保存使用者 OpenAI API key
- 文件上傳與列表
- RAG indexing、檢索與問答
- per-user ChromaDB collection 或 namespace
- 引用、證據來源與診斷推理保留

---

## 3. 語言與 Runtime

### TypeScript

- **用途：** 前端 React SPA
- **版本：** Pending implementation
- **來源：** Pending implementation；待 `package.json` 或 lockfile 確認
- **支援備註：** 前端應支援瀏覽器中的試用 SaaS 操作流程

### Python

- **用途：** 後端 API、RAG pipeline、LLM/embedding 整合
- **版本：** `3.12`
- **來源：** `docs/formulation/goals/a01-technical-stack.md`
- **支援備註：** 實際 patch/minor 版本與工具鏈需由 runtime config 或部署環境確認

---

## 4. 前端堆疊

### React

- **類型：** runtime
- **用途：** 瀏覽器 SPA、登入、設定、文件管理、問答與引用顯示
- **版本：** Pending implementation
- **來源：** `docs/formulation/goals/a01-technical-stack.md`
- **實作佐證：** Pending implementation；待 `package.json`、source files 或測試確認

### TypeScript SPA

- **類型：** runtime / development
- **用途：** 前端型別安全、畫面狀態管理與 API client
- **版本：** Pending implementation
- **來源：** `docs/formulation/goals/a01-technical-stack.md`
- **設計參考：** `docs/design/README.md`
- **備註：** UI 實作應符合 `docs/design/` 的畫面契約

### 前端 BYOK Key Handling

- **類型：** application behavior
- **用途：** 在模型與 embedding 相關請求中帶入使用者 OpenAI API key
- **版本：** Not applicable
- **來源：** `docs/formulation/goals/a01-technical-stack.md`
- **確認決策：**
  - key 由前端在每次模型相關請求中提供
  - 後端不保存使用者 OpenAI API key
  - 設定頁需說明 key 的用途、傳送時機、平台不代管 key、風險與移除方式
- **未決事項：** 前端 key 保存策略仍待確認；可能選項包含記憶體、session storage、local storage，或每次操作要求使用者輸入

---

## 5. 後端堆疊

### FastAPI

- **類型：** runtime
- **用途：** REST API、認證、授權、文件上傳、檢索問答、引用回傳與健康檢查
- **版本：** Pending implementation
- **來源：** `docs/formulation/goals/a01-technical-stack.md`
- **實作佐證：** Pending implementation；待 Python dependency manifest 與 route source files 確認

### REST API

- **類型：** application interface
- **用途：** 前後端通訊
- **來源：** `docs/formulation/goals/a01-technical-stack.md`
- **預期 API 區域：**
  - health check
  - 註冊、登入、登出與 session/token 驗證
  - organization/product scope 查詢與授權
  - 文件上傳
  - 文件列表
  - indexing status
  - RAG chat/query
  - answer rating 或 feedback
- **備註：** 模型相關 API 必須使用該次請求由前端提供的使用者 key，不得 fallback 到平台共享 key

---

## 6. 資料與儲存

### SQLite

- **類型：** structured storage
- **用途：** 試用 SaaS 平台的初始結構化資料儲存
- **版本：** Pending implementation
- **來源：** `docs/formulation/goals/a01-technical-stack.md`
- **預期資料：**
  - organization
  - product
  - user
  - document
  - chunk
  - question
  - answer
  - citation
  - feedback
- **明確限制：** 不保存使用者 OpenAI API key
- **備註：** 所有使用者產生的資料都應具備 organization/product/user scope，或能由關聯資料推導出 owner 與授權邊界

### ChromaDB

- **類型：** vector storage
- **用途：** RAG embedding 儲存與檢索
- **版本：** Pending implementation
- **來源：** `docs/formulation/goals/a01-technical-stack.md`
- **隔離基線：** MVP 使用 per-user collection 或 per-user namespace
- **scope 要求：**
  - collection 或 namespace 必須可追溯到 user
  - metadata 仍應保留 organization id 與 product id
  - 檢索查詢必須包含不可略過的 organization/product/user scope
- **禁止行為：** 不允許跨未授權 scope 共享 chunk、embedding、query result 或 citation

### 上傳檔案儲存

- **類型：** file storage
- **用途：** 保存使用者上傳的知識文件
- **版本：** Not applicable
- **來源：** `docs/formulation/goals/a01-technical-stack.md`
- **路徑：** Pending implementation
- **scope 要求：** 檔案路徑或 metadata 必須能表達 organization/product/user owner

---

## 7. 外部服務

### OpenAI API

- **用途：** LLM 與 embedding
- **供應商：** OpenAI
- **key 模式：** BYOK
- **來源：** `docs/formulation/goals/a01-technical-stack.md`
- **模型名稱：** Pending implementation
- **embedding 模型：** Pending implementation
- **key 傳遞：** 前端在每次模型相關請求中提供使用者 key
- **後端保存：** 不保存使用者 OpenAI API key
- **錯誤邊界：** key 無效、quota 不足或模型呼叫失敗只能影響該使用者，不應影響其他使用者
- **禁止行為：** 不使用平台共享 key 服務所有用戶；不得因 key 缺失或錯誤 fallback 到其他用戶或平台 key

---

## 8. 認證、授權與 Scope

### 認證

- **用途：** 識別註冊用戶
- **機制：** Pending implementation
- **來源：** `docs/formulation/goals/a01-technical-stack.md`
- **備註：** 後端不得信任前端任意傳入的 user id 作為資料隔離依據

### 授權

- **用途：** 限制 authenticated user 可存取的 organization/product/user 資料
- **機制：** Pending implementation
- **來源：** `docs/formulation/goals/a01-technical-stack.md`
- **必要規則：**
  - API 必須使用 server-side authenticated user context
  - organization/product scope 必須由授權結果決定
  - RAG、SQLite、ChromaDB 與檔案操作都必須套用 scope

### SaaS Scope

- **organization：** SaaS 業務資料邊界
- **product：** organization 下的產品或知識域邊界
- **user：** authenticated actor、BYOK key owner、per-user RAG collection/namespace owner
- **狀態：** confirmed baseline
- **未決事項：** organization/product membership model 待 specification 定義

---

## 9. 環境變數與設定

目前尚未有實作佐證的環境變數。以下為後續需確認的設定類型。

### `DATABASE_URL`

- **必要：** Pending implementation
- **用途：** SQLite 連線或檔案路徑
- **來源：** Pending implementation
- **範例：** Pending implementation

### `CHROMA_PATH` 或等效設定

- **必要：** Pending implementation
- **用途：** ChromaDB persistence path 或連線設定
- **來源：** Pending implementation
- **範例：** Pending implementation

### `AUTH_SECRET` 或等效設定

- **必要：** Pending implementation
- **用途：** session/token 簽章或認證安全設定
- **來源：** Pending implementation
- **範例：** Pending implementation

### OpenAI API key

- **必要：** 由使用者 BYOK 提供
- **用途：** LLM 與 embedding 請求
- **來源：** 前端每次請求提供
- **後端環境變數：** Not applicable；後端不使用全域共享 OpenAI API key 服務所有用戶

---

## 10. 套件與建置工具

### 前端套件管理

- **工具：** Pending implementation
- **用途：** 安裝與鎖定 React/TypeScript 前端依賴
- **來源：** Pending implementation；待 `package.json` 與 lockfile 確認

### 後端套件管理

- **工具：** Pending implementation
- **用途：** 安裝與鎖定 Python/FastAPI/RAG 依賴
- **來源：** Pending implementation；待 `pyproject.toml`、`requirements.txt` 或 lockfile 確認

### 測試工具

- **工具：** Pending implementation
- **用途：** 前端、後端、RAG 隔離與 API 行為測試
- **來源：** Pending implementation

---

## 11. 版本支援策略

- Python 以 `3.12` 作為已確認基線。
- React、TypeScript、FastAPI、SQLite driver、ChromaDB client 與 OpenAI SDK 的實際版本需由 dependency manifest 確認。
- 版本升級需保留以下不可破壞的架構規則：
  - BYOK 前端每次請求帶 key
  - 後端不保存使用者 OpenAI API key
  - organization/product/user scope 授權
  - per-user ChromaDB collection 或 namespace
  - citation 與 evidence traceability

---

## 12. 升級與實作風險

### BYOK 前端傳遞風險

- **風險：** key 暴露於瀏覽器端，保存策略會影響安全與便利性
- **緩解：** 設定頁明確說明傳送時機與保存方式；後端不得記錄或保存 key；前端保存策略需另行確認

### RAG Scope 漏套風險

- **風險：** 查詢、indexing 或 citation 回傳若漏套 scope，可能造成跨用戶或跨產品資料混用
- **緩解：** API、資料庫查詢、ChromaDB 操作與檔案存取必須以 server-side authenticated user context 和 organization/product 授權結果建立 scope

### SQLite 長期試用風險

- **風險：** 多人長期試用或公開部署可能超出 SQLite 適用範圍
- **緩解：** MVP 可使用 SQLite；若進入多人長期試用或正式公開部署，需另立 technical objective 評估資料庫升級

### ChromaDB Namespace 管理風險

- **風險：** per-user collection/namespace 數量增加後，需要治理、清理與追蹤策略
- **緩解：** collection/namespace metadata 應保留 organization id、product id 與 user id

---

## 13. 待補實作佐證

- 前端 dependency manifest 與 lockfile
- 後端 dependency manifest 與 lockfile
- API route source files
- SQLite schema 或 migration
- ChromaDB collection/namespace 管理程式碼
- 認證與授權實作
- BYOK 前端設定頁與請求傳遞實作
- RAG scope 測試
- 部署設定與健康檢查
