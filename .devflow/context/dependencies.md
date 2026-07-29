# 依賴項管理

**最後更新**：2026-07-29  
**版本**：0.1.0

---

## 目的

記錄項目的重要依賴項，供實作和審查參考。

## 信息來源

- 技術堆疊確認：`.devflow/goal/a01-technical-stack.md`
- Interview 記錄：`.devflow/interview/i01-technical-stack.md`
- 依賴配置：`src/backend/requirements.txt`、`src/frontend/package.json`

---

## 核心依賴項

### 後端依賴

| 包名 | 版本 | 用途 | 備註 |
|------|------|------|------|
| FastAPI | 0.104.1 | API 框架 | 完整異步支持 |
| Uvicorn | 0.24.0 | ASGI 服務器 | 開發和部署 |
| SQLAlchemy | 2.0.23 | ORM | 數據庫操作 |
| Pydantic | 2.5.0 | 數據驗證 | 請求/響應模型 |
| ChromaDB | 0.4.18 | 向量存儲 | **保守穩定版** |
| OpenAI | 1.3.6 | LLM API | 初期支持 |
| Anthropic | 0.7.1 | LLM API | 初期支持 |

### 前端依賴

| 包名 | 版本 | 用途 | 備註 |
|------|------|------|------|
| React | 18.2.0 | UI 框架 | SPA 應用 |
| React Router | 6.20.0 | 路由 | 頁面導航 |
| TypeScript | 5.3.3 | 類型系統 | 類型安全 |
| Zustand | 4.4.5 | 狀態管理 | 輕量級 |
| Axios | 1.6.2 | HTTP 客戶端 | API 調用 |
| Tailwind CSS | 3.3.6 | 樣式框架 | 工具類 CSS |

---

## 外部服務依賴

### 必需的 API 服務

- **OpenAI API** — 文本生成和嵌入（初期必需）
- **Anthropic API** — Claude 模型支持（初期必需）

### 網絡要求

- 系統需要互聯網連接以調用 LLM API
- 本地數據庫和向量存儲無外部依賴

---

## 版本選擇依據

### FastAPI 0.104.1

**選擇原因**：
- 完整的異步/await 支持
- 自動 OpenAPI 文檔生成
- 穩定的依賴項生態

**升級考慮**：
- 未來可升級到最新穩定版本
- API 設計應保持向後相容

### ChromaDB 0.4.x

**選擇原因**：
- 保守穩定版本（可靠性優先）
- 用戶確認選擇

**風險**：
- 新功能可能缺失
- 性能可能有限制
- 未來升級路徑需預留

### Python 3.12

**選擇原因**：
- 用戶確認穩定性
- 最新長期支持版本

---

## 關鍵約束

### 嵌入向量兼容性

⚠️ **重要**：更改嵌入模型後需要重建所有向量

- 不同的嵌入模型產生不同維度的向量
- 同一 ChromaDB Collection 中不應混合不同維度的向量
- 如需切換模型，應創建新的 Collection

### LLM 提供者切換

- 支持在環境變數中配置 LLM 提供者
- 運行時可切換提供者（需重啟應用）
- 不同提供者的 API 調用成本可能不同

---

## 依賴管理實踐

### 後端依賴更新

```bash
# 更新依賴
pip install --upgrade -r src/backend/requirements.txt

# 檢查過期包
pip list --outdated
```

### 前端依賴更新

```bash
# 更新依賴
npm install

# 檢查更新
npm outdated
```

### 安全更新

- 定期檢查依賴安全漏洞
- 優先更新安全補丁版本
- 大版本升級前進行測試

---

## 未來預留

### 可能的替代依賴

- **SQLite → PostgreSQL** — 生產環境高併發時
- **ChromaDB → Milvus** — 大規模向量搜索
- **Ollama 支持** — 本地開源 LLM（第二階段）

---

## 注意事項

1. 所有 API 金鑰通過環境變數管理，不提交版本控制
2. 本地開發無需任何外部基礎設施
3. 依賴版本應在 requirements.txt 和 package.json 中固定，避免兼容性問題
