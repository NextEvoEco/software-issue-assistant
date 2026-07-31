# O01 待完成事項

**目標**：O01 認證基礎設施實作  
**狀態**：待處理  
**檢核日期**：2026-07-31  
**來源**：`.devflow/objective/o01-authentication-setup.md`、`.devflow/tasks/o01/t01-t10`

---

## 說明

本清單只收錄 O01 目前尚未實作、尚未完成或尚未達到驗收標準的事項。
已完成且已有測試或證據支持的功能不重複列入。

## P0：實作缺口

### T05 帳號鎖定

- [ ] 實作登入失敗計數的 15 分鐘時間窗口。
- [ ] 當上一筆失敗登入已超過 15 分鐘時，先重置
      `failed_login_attempts`，再計入新的失敗。
- [ ] 補上時間窗口內累計、窗口過期重置及跨窗口不累計的測試。

### T06 稽核日誌

- [ ] 將敏感欄位名稱正規化為不區分大小寫後再判斷。
- [ ] 遞迴清理巢狀 object、array 內的 password、token、authorization、
      cookie 等敏感資料。
- [ ] 防止不同命名形式的敏感欄位洩漏，例如 `accessToken`、
      `refresh_token`、`Authorization`。
- [ ] 將稽核日誌寫入改為不阻塞主要 request 流程，避免主要認證流程直接
      `await db.flush()`。
- [ ] 定義並測試稽核寫入失敗時的容錯行為，確保不影響主要認證操作。

### T07 安全設定

- [ ] 在 production 環境強制 refresh token cookie 使用 `Secure`，不能由
      `COOKIE_SECURE=false` 關閉。
- [ ] 為 production cookie invariant 增加設定驗證與自動化測試。

### T09 資料庫遷移

- [ ] 在所有 SQLite application 與 migration connections 啟用
      `PRAGMA foreign_keys=ON`。
- [ ] 驗證無效的 `user_roles`、`role_permissions` 等外鍵資料會被拒絕。
- [ ] 建立自動化 migration regression test，涵蓋
      `upgrade head → downgrade base → upgrade head`。
- [ ] 在 migration regression test 驗證資料表、indexes、foreign keys、
      roles、permissions 與 role-permission mappings。

## P0：效能與穩定性

### T04 認證 API

- [ ] 先統一效能驗收門檻：T04 定義 `< 200ms`，O01 與 T10 定義登入
      `< 500ms`。
- [ ] 分析 bcrypt、資料庫存取及稽核寫入對登入延遲的占比。
- [ ] 改善登入效能，使其符合確認後的門檻；目前本機測得約 631.4ms。
- [ ] 完成改善後重新測量六個認證端點並保存可重現的效能證據。

### T08 自動化測試

- [ ] 將 overall coverage 由目前 78% 提升至大於 80%。
- [ ] 優先補足 `auth_service`、application lifespan、admin 與 error branches。
- [ ] 修正 bcrypt 效能測試的環境抖動問題，確保完整測試可穩定通過。
- [ ] 讓同一次完整驗證同時滿足「全部通過」及執行時間小於 30 秒。
- [ ] 產生並保留最終 coverage 與完整測試執行證據。

## P1：整合與安全驗證

### T07／T10

- [ ] 增加 CORS preflight 整合測試，驗證允許及拒絕的 origin、methods、
      headers 與 credentials。
- [ ] 增加 HTTPS redirect 與 HSTS 整合測試。
- [ ] 增加 production 弱 JWT secret 拒絕測試。
- [ ] 透過實際 login endpoint 驗證 5 次／15 分鐘 rate limit。
- [ ] 透過實際 password reset endpoint 驗證 3 次／小時 rate limit。
- [ ] 驗證 refresh token 無法由瀏覽器 JavaScript 讀取。
- [ ] 驗證稽核日誌不包含明文密碼、JWT、refresh token、authorization
      header 或 cookie。

## P1：本機最終驗收

### T10

- [ ] 將本機驗證腳本的並發情境由 20 個失敗登入請求調整為需求指定的
      100 個並發登入請求。
- [ ] 驗證 100 個並發登入請求可在 5 秒內完成。
- [ ] 在完成 T05 時間窗口後，重新驗證登入失敗計數、鎖定與自動解鎖邊界。
- [ ] 完成 CORS、rate limit、cookie 及敏感資訊防洩漏的本機整合驗證。
- [ ] 重新執行完整本機驗證，確認沒有未預期錯誤。
- [ ] 將最終驗證結果寫入對應 evidence。

## P1：文件與狀態一致性

- [ ] 完成上述項目前，將
      `.devflow/objective/o01-authentication-setup.md` 的狀態由「已完成」
      調整為「進行中」。
- [ ] 修正 O01 objective 內 T04–T10 已全部完成的錯誤勾選。
- [ ] 各任務通過驗收後，依序更新 task 狀態、實際完成日期與簽核狀態。
- [ ] 更新 O01 evidence，確保每個完成宣告都有測試或量測結果支持。
- [ ] 僅在所有 P0、P1 驗收項目完成後，將 O01 objective 重新標示為
      「已完成」。

---

## O01 完成條件

- [ ] T04–T10 均標示為已完成，且沒有未勾選的必要驗收項目。
- [ ] 登入、token 與 refresh token 效能符合統一後的門檻。
- [ ] Overall coverage > 80%，完整測試穩定通過且執行時間 < 30 秒。
- [ ] Production cookie、CORS、HTTPS、rate limit 與敏感資訊保護均有整合測試。
- [ ] SQLite foreign-key enforcement 與 Alembic regression test 通過。
- [ ] 本機最終驗證完整通過，並具備可追溯 evidence。
