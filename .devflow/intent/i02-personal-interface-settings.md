# Intent: 個人化介面設定

**ID:** g02-personal-interface-settings  
**Goal Ref:** `.devflow/goal/g02-personal-interface-settings.md`  
**Design Ref:** `.devflow/design/README.md` · `.devflow/design/Personal Settings.html`  
**Date:** 2026-07-30

---

## 1. User Need

已登入的使用者需要在 Software Issue Assistant 中調整與保存個人顯示資料、介面語言及外觀主題，使得：
- 介面符合個人語言偏好（繁體中文或英文）
- 外觀主題適應工作環境（淺色、深色或跟隨系統設定）
- 個人資料（顯示名稱、頭像）在工作階段間保持一致
- 變更立即生效且可回復或確認保存

---

## 2. Pain Points

- **跨裝置體驗不一致：** 如果設定未被保存或跨工作階段遺失，使用者每次登入都需重新調整介面偏好。
- **語言與主題不相符：** 硬編碼的語言或主題選項無法支援未來的擴充（如新增日語）。
- **視覺反饋不清楚：** 未知何時保存成功、失敗或正在進行中。
- **身分資訊混淆：** 不明確哪些欄位可編輯（如顯示名稱 vs 電子郵件）。

---

## 3. Core Functional Requirements

### 3.1 個人資料管理 (Account Card)
- **頭像：** 顯示目前使用者的 56×56 圓形頭像；允許上傳 PNG/JPG（≤2 MB）、替換或移除。
- **顯示名稱：** 可編輯文字欄位，使用者可修改並於儲存時永久化。
- **電子郵件：** 唯讀欄位，視為身分系統管理；提示 "Managed by SSO"。

### 3.2 介面語言 (Language Card)
- **選項：** 至少支援 `zh-Hant`（繁體中文，預設）與 `en`（English）。
- **擴展性：** 控制項不應硬編碼固定項數；新增語系時應追加選項資料。
- **即時生效：** 切換時介面標籤與選項立即更新，不需重新載入頁面。

### 3.3 外觀主題 (Appearance Card)
- **選項：** Light（淺色） / Dark（深色） / System（跟隨裝置設定）。
- **即時預覽：** 每個選項內嵌 18×13 的主題預覽色塊。
- **Live Preview 條：** 展示選定主題的即時效果（邊框、顏色、文字示意）。
- **全站套用：** 所有邊欄、標題、卡片、輸入欄、分段按鈕、功能表、按鈕均依 `.devflow/design/§2.2` 重新著色。
- **系統跟隨：** `System` 選項監聽 `prefers-color-scheme` 變更，偏好改變時自動重新套用。

### 3.4 狀態與持久化
- **未儲存狀態：** 當有變更時，footer 顯示警告 "Unsaved changes are discarded when you leave this page."。
- **Save 按鈕：** 主要按鈕樣式，點擊後進入 `saving` 狀態（禁用，顯示進度指示）；成功後顯示確認 toast，`dirty` 旗標清除。
- **Cancel 按鈕：** 次要按鈕樣式，復原至上次保存的值並導航回 `/`。
- **失敗處理：** 若 PATCH `/api/me` 失敗，顯示錯誤訊息並允許重試。

### 3.5 權限與安全
- **讀取：** 僅取得目前登入使用者的設定。
- **修改：** 僅修改目前登入使用者的顯示名稱、語言、主題；頭像透過單獨的 POST `/api/me/avatar` 上傳。
- **刪除：** DELETE `/api/me/avatar` 用於移除頭像。

---

## 4. Design Constraints

| 項目     | 約束                                                                                                 |
| -------- | ---------------------------------------------------------------------------------------------------- |
| 路由     | `/settings`                                                                                          |
| 外殼     | 應用 shell（邊欄 + 固定標題 + 主內容）；邊欄無nav項目主動；頭像帶藍色環。                            |
| 版面     | `padding: 24 32 26`, `max-width: 740`, `gap: 16` 三個卡片垂直堆疊                                    |
| 顏色     | 全部透過 token 層（§2 light/dark）；淺色與深色均須實作                                               |
| 按鈕     | Save = primary 按鈕、full-width；Cancel = secondary；皆 `radius: 7`、`padding: 8 18`                 |
| 分段控制 | `SegmentedControl` 組件；選取由邊框 + 背景 + 字重表現（非色彩單獨）                                  |
| 主題預覽 | 132×78 mini-window；light/dark/system 各含邊欄、頂欄、重音線、文字線示意                             |
| 輸入欄位 | `TextField` 組件；焦點時邊框轉藍、背景轉白；錯誤時邊框轉紅、背景淡紅                                 |
| 頭像     | 56×56 圓形，bg `blue.primary`；初始縮寫 19/600 白色；上傳超過 2 MB 或非 PNG/JPG 時驗證失敗           |
| 響應式   | `flex`/`grid` + `gap`；無 margin 間距；mobile/tablet/desktop 均驗證（設計於 desktop 基準）           |
| 無障礙   | SegmentedControl 須 `role="radiogroup"` 與鍵盤導航；輸入欄須 `aria-label`；錯誤欄位須 `aria-invalid` |

---

## 5. Success Criteria (User-Facing)

- ✓ 使用者開啟 `/settings` 時，看到目前的頭像、顯示名稱、電子郵件、語言選擇和主題選擇。
- ✓ 修改顯示名稱後，文字欄位反映變更；點擊 Save 後 API 返回成功時，toast 確認且頁面復原 unsaved 狀態。
- ✓ 上傳頭像時，預覽立即更新；超過大小限制或格式不合時，顯示錯誤提示。
- ✓ 切換語言時，頁面標籤、按鈕、幫助文字均切換為選定語言；不需重新載入。
- ✓ 切換主題時，整個應用程式（邊欄、標題、卡片、按鈕等）立即換色；live preview 帶區塊顯示效果。
- ✓ 選擇 System 主題後，若系統偏好從淺色改深色，應用程式自動跟隨。
- ✓ 未儲存變更時，footer 警告；點擊 Cancel 則復原並導航回 `/`。
- ✓ 保存中時，Save 按鈕禁用並顯示進度；失敗時允許重試。
- ✓ 終止工作階段後（登出），個人設定在下次登入時仍被復原（跨工作階段持久化）。

---

## 6. Data Contract

### GET `/api/me`
取得目前登入使用者的個人資料。

**Response:**
```json
{
  "id": "string",
  "displayName": "string",
  "email": "string",
  "initials": "string",
  "avatarUrl": "string | null",
  "locale": "zh-Hant | en",
  "theme": "light | dark | system",
  "ssoManaged": true
}
```

### PATCH `/api/me`
更新使用者的個人資料（顯示名稱、語言、主題）。

**Request:**
```json
{
  "displayName"?: "string",
  "locale"?: "zh-Hant | en",
  "theme"?: "light | dark | system"
}
```

**Response:** 同 `GET /api/me`

### POST `/api/me/avatar`
上傳或替換使用者頭像。

**Request:** `multipart/form-data` { file: PNG | JPG, ≤2 MB }

**Response:** `{ avatarUrl: "string" }`

### DELETE `/api/me/avatar`
移除使用者頭像。

**Response:** `{ success: true }`

### POST `/api/auth/logout`
清除工作階段並導航至 `/login`。

**Response:** `{ success: true }`

---

## 7. Out of Scope

- 登入、登出、帳號啟停、角色管理 → 由 `g01-authentication-access-management` 負責。
- 自訂色彩、版面配置、使用者建立主題。
- 文件內容自動翻譯；語言設定僅影響介面。
- 電子郵件編輯；預設為唯讀且由身分系統管理。
- 未確認的通知、搜尋、模型或工作區偏好。

---

## 8. Technical Notes

- **主題系統：** 使用 CSS 變數（custom properties）實作，以 token 值綁定；`prefers-color-scheme` 監聽透過 `matchMedia` 與事件監聽實現。
- **頭像上傳：** 驗證 MIME type 與檔案大小；儲存位置與 CDN 策略屬技術決策。
- **語言擴展：** 新增語系時，應在選項資料中追加 `{ label: "語言名稱", value: "locale-code" }` 對象，而非修改控制項邏輯。
- **跨工作階段同步：** 個人設定應綁定目前使用者 ID，工作階段結束後下次登入時在 `GET /api/me` 時復原。

---

## 9. Handoff to Interview

下階段 interview 應確認：

1. **頭像上傳流程：** 前端驗證失敗時顯示什麼錯誤訊息？ API 側驗證失敗如何回應？
2. **語言選項資料來源：** 語系列表硬編碼或由 API 提供？新增語系的程序為何？
3. **主題同步機制：** 多分頁瀏覽器上，一分頁改主題是否同步至其他分頁？
4. **取消時的復原邏輯：** 若 Save 中點擊 Cancel，是否允許？或 Cancel 僅在 idle 狀態可用？
5. **錯誤復原流程：** API 失敗後，使用者修改欄位值時是否應清除錯誤訊息？
6. **無障礙驗證：** SegmentedControl 的鍵盤導航（左右箭鍵、Tab）是否納入驗收？

---

## 10. Reference

- **Goal:** `.devflow/goal/g02-personal-interface-settings.md` — purpose、scope、success condition  
- **Design Spec:** `.devflow/design/README.md` §5.2 — layout、state model、events、data contract  
- **Design Mockup:** `.devflow/design/Personal Settings.html` — visual reference  
- **Related Goal:** `g01-authentication-access-management` — login、logout、session management
