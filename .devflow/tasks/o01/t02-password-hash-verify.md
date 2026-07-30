# 任務 VERIFY：實現密碼雜湊和驗證

**目標**：O01 認證基礎設施實現  
**狀態**：待規劃  
**優先級**：P0  
**依賴**：Objective O01 ✅

---

## 任務描述

實現 bcrypt 密碼雜湊和驗證邏輯

---

## 工作詳情

## 任務範圍

### 密碼工具函數
- [ ] src/backend/app/core/security.py：
  - hash_password(password: str) -> str — 使用 bcrypt 雜湊密碼（10-12 輪次）
  - erify_password(plain_password: str, hashed_password: str) -> bool — 驗證密碼
  - alidate_password_strength(password: str) -> bool — 檢查複雜度
  - check_password_reuse(user_id: str, new_password: str) -> bool — 防止重複

### 密碼複雜度檢查
- [ ] 最小長度：12 字符
- [ ] 必須包含：大寫、小寫、數字、特殊字符
- [ ] 錯誤消息清晰，指明缺失要求

### 密碼歷史檢查
- [ ] 保存最近 5 次密碼的雜湊
- [ ] 新密碼不能與歷史密碼相同
- [ ] 檢查邏輯準確無誤

## 驗收標準
- ✅ 密碼雜湊和驗證功能正確
- ✅ 複雜度檢查完整
- ✅ 性能：雜湊 < 500ms，驗證 < 10ms
- ✅ 單元測試覆蓋 > 90%
- ✅ 密碼從不以明文出現在日誌中

## 估計工作量
4-6 小時

---

## 進度追蹤

**開始日期**：待定  
**預計完成**：待定  
**實際完成**：待定

**簽核狀態**：待規劃

---

## 相關工件

- 目標：.devflow/objective/o01-authentication-setup.md
- Interview：.devflow/interview/g01-authentication-access-management.md
- 技術參考：.devflow/context/stack.md、.devflow/context/conventions.md

---

## 備註

（待填充）
