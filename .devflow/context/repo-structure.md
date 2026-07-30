# 倉庫結構

**最後更新**：2026-07-29  
**版本**：0.1.0

---

## 目的

說明倉庫的組織結構，幫助開發者和 AI 正確導航。

## 當前狀態

架構決策已確認，源代碼正在準備階段。

---

## 頂級目錄結構

```
software-issue-assistant/
├── .devflow/                       # DevFlow 本地工作流工件
│   ├── goal/                       # 目標文檔
│   ├── intent/                     # 意圖文檔
│   ├── interview/                  # Interview 記錄
│   ├── objective/                  # Objective 目標
│   ├── task/                       # 任務分解（待創建）
│   ├── evidence/                   # 證據文檔（待創建）
│   ├── context/                    # 上下文設計文檔 ✅
│   ├── status.md                   # 項目狀態 ✅
│   └── memory/                     # 記憶索引（待創建）
│
├── src/                            # 應用源代碼
│   ├── backend/                    # 後端代碼（待實現）
│   │   ├── requirements.txt ✅     # Python 依賴
│   │   ├── app/                    # FastAPI 應用（待實現）
│   │   ├── tests/                  # 後端測試（待實現）
│   │   └── ...
│   │
│   └── frontend/                   # 前端代碼（待實現）
│       ├── package.json ✅         # Node.js 依賴
│       ├── src/                    # React 源代碼（待實現）
│       ├── tests/                  # 前端測試（待實現）
│       └── ...
│
├── docs/                           # 公開文檔（如需要）
│   ├── README.md                   # 用戶指南入口
│   └── ...
│
├── .gitignore                      # Git 忽略規則 ✅
├── README.md                       # 項目主文檔
├── LICENSE                         # 許可證
├── AGENTS.md                       # AI 工作流規則（可選）
└── CLAUDE.md                       # Claude 代碼規則（可選）
```

---

## 核心目錄詳解

### .devflow/ — 本地開發工作流

**何時創建**：已創建  
**何時編輯**：開發過程中  
**何時提交**：main 分支排除（.gitignore）

內容：
- `goal/` — 項目目標
- `intent/` — 階段意圖
- `interview/` — 決策記錄
- `objective/` — 實現目標
- `task/` — 任務分解
- `context/` — 設計文檔（7 份 ✅）
- `status.md` — 進度追蹤

### src/ — 應用源代碼

**何時創建**：代碼實現時  
**結構**：
- `backend/` — Python/FastAPI 代碼
- `frontend/` — TypeScript/React 代碼

### src/backend/ — 後端應用

待實現結構（基於設計文檔）：

```
backend/
├── requirements.txt ✅
├── app/
│   ├── main.py              # FastAPI 應用入口
│   ├── config.py            # 配置管理
│   ├── api/                 # API 層（待實現）
│   ├── services/            # 業務服務（待實現）
│   ├── models/              # 數據模型（待實現）
│   ├── db/                  # 數據庫層（待實現）
│   ├── core/                # 核心工具（待實現）
│   └── utils/               # 工具函數（待實現）
├── tests/                   # 測試用例（待實現）
└── .env.example             # 環境變數示例（待創建）
```

### src/frontend/ — 前端應用

待實現結構（基於設計文檔）：

```
frontend/
├── package.json ✅
├── src/
│   ├── main.tsx             # 應用入口（待實現）
│   ├── App.tsx              # 根組件（待實現）
│   ├── pages/               # 頁面組件（待實現）
│   ├── components/          # 可復用組件（待實現）
│   ├── stores/              # 狀態管理（待實現）
│   ├── hooks/               # 自定義 Hook（待實現）
│   ├── types/               # TypeScript 類型（待實現）
│   ├── services/            # 業務服務（待實現）
│   └── styles/              # 全局樣式（待實現）
├── tests/                   # 測試用例（待實現）
├── public/                  # 靜態資源（待實現）
└── .env.example             # 環境變數示例（待創建）
```

---

## 編譯和運行時文件

### 生成的目錄

開發過程中會生成的目錄（應在 .gitignore 中）：

**後端**：
- `__pycache__/` — Python 編譯緩存
- `.venv/` — Python 虛擬環境
- `app.db` — SQLite 數據庫文件

**前端**：
- `node_modules/` — Node 依賴
- `dist/` — 構建輸出
- `.vite/` — Vite 構建緩存

**共用**：
- `uploads/` — 文檔上傳存儲
- `chroma/` — ChromaDB 本地存儲

---

## 編輯安全指南

### ✅ 可以安全編輯的區域

- `src/` — 應用源代碼
- `docs/` — 公開文檔
- `.devflow/objective/` — Objective 目標
- `.devflow/task/` — 任務分解
- `.devflow/evidence/` — 證據文檔

### ⚠️ 編輯時需要謹慎的區域

**變更影響**：
- `.devflow/goal/` — 多個文件引用，改動需同步更新
- `.devflow/interview/` — Interview 記錄，應作為歷史保留
- `.devflow/context/` — 設計文檔，改動影響代碼生成

**操作方式**：
- 更新前檢查引用關係
- 重要改動前通知團隊
- 保存舊版本作為歷史記錄

### ❌ 不應修改的區域

- `.devflow/status.md` — 自動更新
- `.devflow/memory/` — 自動管理
- `.gitignore` — 版本控制配置

---

## 特殊文件說明

### .env.example

- **位置**：src/backend/、src/frontend/
- **內容**：環境變數模板（無具體值）
- **用途**：新開發者設置本地環境參考
- **注意**：實際 .env 文件不提交版本控制

### requirements.txt

- **位置**：src/backend/
- **管理**：pip install -r requirements.txt
- **更新**：使用 pip freeze 更新版本

### package.json

- **位置**：src/frontend/
- **管理**：npm install
- **更新**：npm upgrade 更新依賴

---

## 導航提示

### 尋找技術決策

→ 查看 `.devflow/context/stack.md`

### 尋找項目進度

→ 查看 `.devflow/status.md`

### 尋找實現指導

→ 查看 `.devflow/context/architecture.md` 和 `.devflow/objective/`

### 尋找依賴信息

→ 查看 `.devflow/context/dependencies.md`

### 尋找編碼規範

→ 查看 `.devflow/context/conventions.md`

---

## 版本控制策略

### main 分支（公開）

應提交：
- 源代碼
- README 和 LICENSE
- 依賴配置文件

不應提交：
- .devflow/ 目錄（整體排除）
- AGENTS.md、CLAUDE.md（開發文件）
- .env 文件
- 運行時生成的文件

### 開發分支

可保留：
- .devflow/ 所有文件
- 本地開發配置
