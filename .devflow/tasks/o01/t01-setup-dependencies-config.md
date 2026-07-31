# 任務 CONFIG：設置項目依賴和環境配置

**目標**：O01 認證基礎設施實現  
**狀態**：已完成  
**優先級**：P0  
**依賴**：Objective O01 ✅

---

## 任務描述

配置認證所需的依賴項和環境變數

---

## 工作詳情

## 任務範圍

### 依賴安裝
- [x] 檢查 requirements.txt 中的認證依賴（passlib, python-jose, bcrypt）
- [x] 安裝 PyJWT、bcrypt、python-multipart
- [x] 確認 FastAPI、Uvicorn、SQLAlchemy 版本

### 環境配置
- [x] 創建 src/backend/.env.example
- [x] 定義環保變數：
  - JWT_SECRET_KEY — JWT 簽名密鑰（至少 32 字符）
  - JWT_ALGORITHM — HS256
  - ACCESS_TOKEN_EXPIRE_MINUTES — 15
  - REFRESH_TOKEN_EXPIRE_DAYS — 7
  - PASSWORD_MIN_LENGTH — 12
  - LOGIN_MAX_ATTEMPTS — 5
  - LOGIN_LOCKOUT_MINUTES — 15

### 配置類
- [x] 在 src/backend/app/core/config.py 中實現配置管理
- [x] 使用 Pydantic Settings（v2）
- [x] 從環保變數讀取所有敏感配置

## 驗收標準
- ✅ .env.example 文件包含所有必需的環保變數
- ✅ config.py 正確從環境讀取配置
- ✅ 所有依賴安裝無錯誤（核心依賴；chromadb 見 requirements-vector.txt）
- ✅ 本地開發無需修改代碼即可運行

## 估計工作量
2-3 小時

---

## 進度追蹤

**開始日期**：2026-07-30  
**預計完成**：2026-07-30  
**實際完成**：2026-07-30

**簽核狀態**：已完成

---

## 相關工件

- 目標：.devflow/objective/o01-authentication-setup.md
- Interview：.devflow/interview/g01-authentication-access-management.md
- 技術參考：.devflow/context/stack.md、.devflow/context/conventions.md

---

## 備註

（待填充）
