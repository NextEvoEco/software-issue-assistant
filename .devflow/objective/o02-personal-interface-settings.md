# Objective: 個人化介面設定功能實作

**ID:** o02-personal-interface-settings  
**Goal Ref:** `.devflow/goal/g02-personal-interface-settings.md`  
**Intent Ref:** `.devflow/intent/g02-personal-interface-settings.md`  
**Interview Ref:** `.devflow/interview/g02-personal-interface-settings.md`  
**Design Ref:** `.devflow/design/README.md` §5.2  
**Date:** 2026-07-30  
**Status:** ready-for-development

---

## 1. Objective Statement

實作 Personal Settings 頁面（`/settings` 路由），讓已登入使用者可以調整與保存個人資料、介面語言及外觀主題。此功能為 Software Issue Assistant v2 的基礎設施層級需求，支撐跨工作階段的個性化體驗。

---

## 2. Scope

### 2.1 Frontend Implementation

#### Account Card
- [x] 顯示使用者頭像（56×56 圓形）、顯示名稱、電子郵件（唯讀）
- [x] 頭像上傳功能：前端驗證（≤2 MB、PNG/JPG）、自動縮放/裁剪至 256×256
- [x] 上傳失敗時顯示 inline 錯誤（卡片內部）、允許立即重試
- [x] 刪除頭像功能（Remove 按鈕）
- [x] 顯示名稱編輯欄位（TextField）、可編輯

#### Language Card
- [x] SegmentedControl 元件顯示可用語言（zh-TW、zh-CN、en、ja、ko 等）
- [x] 使用者選擇語言後立即標記為 dirty
- [x] 儲存後 reload 頁面，介面語言隨之改變

#### Appearance Card
- [x] SegmentedControl 元件顯示三個選項：Light、Dark、System
- [x] 每個選項附帶 18×13 主題預覽色塊
- [x] 下方 Live Preview 區塊（132×78 mini-window）展示選定主題效果
- [x] 選項切換時 Live Preview 採淡入/淡出動畫（200ms）

#### State & Persistence
- [x] 未儲存狀態：footer 顯示警告 "Unsaved changes are discarded when you leave this page."
- [x] Save 按鈕：primary 樣式、儲存中禁用、顯示進度指示
- [x] Cancel 按鈕：secondary 樣式、儲存中禁用、點擊後復原並導航至 `/`
- [x] 成功儲存後顯示確認 toast；清除 dirty 旗標
- [x] API 失敗時顯示 inline 錯誤、保留表單值、允許重試
- [x] 修改表單時自動清除錯誤訊息

#### Keyboard & Accessibility
- [x] SegmentedControl 支援鍵盤操作：Tab 進入、Left/Right 箭鍵移動、Space/Enter 選擇
- [x] 所有輸入欄位提供 aria-label
- [x] 錯誤欄位標記 aria-invalid
- [x] 暫不實現屏幕閱讀器動態宣告

### 2.2 Backend Implementation

#### API Endpoints
- [x] `GET /api/me` — 返回登入使用者資料（displayName、email、locale、theme、avatarUrl 等）
- [x] `PATCH /api/me` — 更新顯示名稱、語言、主題；返回更新後的使用者資料
- [x] `POST /api/me/avatar` — 上傳/替換頭像（multipart/form-data）；後端驗證大小與格式
- [x] `DELETE /api/me/avatar` — 移除頭像
- [x] `POST /api/auth/logout` — 清除工作階段、導航至 `/login`

#### Data Persistence
- [x] 個人設定與登入使用者 ID 綁定
- [x] 跨工作階段保留設定（儲存至資料庫或永久快取）
- [x] 語言與主題變更立即對該使用者生效

#### Validation
- [x] 前端驗證：頭像大小≤2 MB、格式 PNG/JPG、尺寸（建議 256×256）
- [x] 後端驗證：重複檢查頭像大小、格式；自動縮放/裁剪
- [x] displayName：長度限制（待確認具體數值）
- [x] locale：只接受已支援的語言代碼（zh-TW、zh-CN、en、ja、ko）
- [x] theme：只接受 light、dark、system

### 2.3 Internationalization (i18n)

- [x] 建立翻譯檔案結構：`src/i18n/locales/{locale}.json`
- [x] 實作 i18n provider（例如 i18next、React-i18next）
- [x] 翻譯內容：Personal Settings 頁面標籤、按鈕、提示、錯誤訊息
- [x] 支援語言：zh-TW、zh-CN、en、ja、ko（初期全部）
- [x] 語言變更流程：選擇 → 標記 dirty → Save → API 儲存 → Reload → 介面切換

### 2.4 Theme System

- [x] CSS 變數（custom properties）實作，使用 token 值
- [x] Light 主題：使用 `.devflow/design/§2.1` token
- [x] Dark 主題：使用 `.devflow/design/§2.2` token
- [x] System 主題：監聽 `prefers-color-scheme` 媒體查詢、偵測變更時重新套用
- [x] 主題變更後 reload 頁面，全站色彩切換

### 2.5 Not in Scope

- 登入、登出、帳號啟停、角色管理 → `g01-authentication-access-management`
- 文件內容翻譯；語言設定僅影響介面
- 跨分頁主題同步；重新整理後才同步
- 屏幕閱讀器動態宣告
- 圖片裁剪工具；後端自動縮放/裁剪

---

## 3. Constraints

### 3.1 Design & Layout
- 路由：`/settings`
- 外殼：應用 shell（邊欄 + sticky header + 主內容）；無 nav 項目主動
- 版面：`padding: 24 32 26`、`max-width: 740`、`gap: 16` 垂直堆疊三個卡片
- 顏色系統：全部透過 token 層；淺色與深色均須實作
- 按鈕：Save = primary（full-width）、Cancel = secondary、radius 7、padding 8 18

### 3.2 Technical
- 前端框架：React（基於 SPA 方向）
- i18n 庫：自行選擇或遵循既有慣例
- 主題系統：CSS 變數 + matchMedia 監聽
- 資料快取：無快取；每次進入重新呼叫 `GET /api/me`
- 跨分頁同步：不自動同步；重新整理後才生效
- 鍵盤導航：基本操作（Tab、箭鍵、Space/Enter），無迴圈或快速跳轉

### 3.3 Data & Security
- 資料權限：僅讀取/修改登入使用者資料
- 電子郵件：唯讀；由身分系統管理
- 頭像：檔案大小 ≤2 MB、格式 PNG/JPG；後端進行最終驗證與最佳化

---

## 4. Success Criteria

### 4.1 Functional
- ✓ 使用者開啟 `/settings` 時，看到目前的頭像、顯示名稱、電子郵件、語言選擇及主題選擇
- ✓ 修改顯示名稱後 Save，API 儲存成功、toast 確認、dirty 旗標清除
- ✓ 上傳頭像（≤2 MB、PNG/JPG）成功；預覽立即更新；超過限制時顯示 inline 錯誤
- ✓ 切換語言後 Save，頁面 reload、介面語言立即改變
- ✓ 切換主題後 Save，頁面 reload、全站色彩切換；Live Preview 動畫平順
- ✓ 選擇 System 主題，系統偏好變更時應用程式自動跟隨
- ✓ 未儲存變更時顯示警告；Click Cancel 復原並導航至 `/`
- ✓ API 失敗時顯示 error、保留表單值、允許重試；修改表單時錯誤自動清除

### 4.2 Accessibility & UX
- ✓ SegmentedControl 支援鍵盤導航（Tab、Left/Right、Space/Enter）
- ✓ 所有輸入欄位與按鈕可透過鍵盤聚焦與激活
- ✓ 錯誤訊息清晰、位置明確（inline 於卡片內）
- ✓ 重試流程簡單（修改後直接 Save，無額外確認步驟）

### 4.3 Cross-Session Persistence
- ✓ 終止工作階段後（登出），個人設定在下次登入時被復原
- ✓ 頭像、語言、主題、顯示名稱均跨工作階段保留

### 4.4 Visual & Motion
- ✓ 淺色與深色主題視覺對比達到無障礙標準（≥4.5:1 body text、≥3:1 accent）
- ✓ Live Preview 切換時淡入/淡出 200ms 過渡
- ✓ 所有色彩、間距、字型均符合 `.devflow/design/§2` token

### 4.5 Internationalization
- ✓ 支援 zh-TW、zh-CN、en、ja、ko 初期五種語言
- ✓ 語言變更後所有標籤、按鈕、提示、錯誤訊息均切換
- ✓ 新增語言時無需修改控制項邏輯，僅追加 i18n 對照檔

---

## 5. Task Breakdown

### Phase 1: Foundation (Core Components & i18n)
- **T1:** 實作 SegmentedControl 元件（含鍵盤導航）
- **T2:** 實作 TextField 元件（含錯誤狀態與唯讀模式）
- **T3:** 建立 i18n 基礎設施、建立翻譯檔案結構、支援 zh-TW、zh-CN、en、ja、ko
- **T4:** 建立 Theme Provider 與 CSS 變數系統（light、dark、system）

### Phase 2: Frontend Pages
- **T5:** 實作 Personal Settings 頁面版面與三個卡片（Account、Language、Appearance）
- **T6:** 實作 Account Card（頭像、顯示名稱、電子郵件）
- **T7:** 實作 Language Card 與語言切換邏輯
- **T8:** 實作 Appearance Card、主題選項、Live Preview 動畫
- **T9:** 實作狀態管理（dirty、saving、error）與 Save/Cancel 邏輯
- **T10:** 整合頁面與 API 呼叫（GET/PATCH /api/me）

### Phase 3: Backend APIs
- **T11:** 實作 `GET /api/me` 端點
- **T12:** 實作 `PATCH /api/me` 端點（displayName、locale、theme 更新）
- **T13:** 實作 `POST /api/me/avatar` 與檔案驗證邏輯
- **T14:** 實作 `DELETE /api/me/avatar` 端點
- **T15:** 實作 `POST /api/auth/logout` 端點

### Phase 4: Integration & Polish
- **T16:** 頭像上傳、預覽、刪除完整流程
- **T17:** 語言變更、儲存、reload 完整流程
- **T18:** 主題切換、全站著色、System 監聽完整流程
- **T19:** 錯誤恢復、重試流程測試
- **T20:** 無障礙驗收（鍵盤導航、色彩對比、ARIA 標籤）

### Phase 5: Testing & Documentation
- **T21:** 前端單元測試（元件、hooks、狀態管理）
- **T22:** 後端單元測試（驗證、權限檢查）
- **T23:** 整合測試（前後端協作流程）
- **T24:** 使用者故事與文件撰寫

---

## 6. Data Contracts (Finalized)

### GET `/api/me`
```json
{
  "id": "string",
  "displayName": "string",
  "email": "string",
  "initials": "string",
  "avatarUrl": "string | null",
  "locale": "zh-TW | zh-CN | en | ja | ko",
  "theme": "light | dark | system",
  "ssoManaged": true
}
```

### PATCH `/api/me`
**Request:**
```json
{
  "displayName"?: "string",
  "locale"?: "zh-TW | zh-CN | en | ja | ko",
  "theme"?: "light | dark | system"
}
```
**Response:** 同 `GET /api/me`

### POST `/api/me/avatar`
**Request:** `multipart/form-data { file: PNG | JPG, ≤2 MB }`  
**Response:**
```json
{
  "avatarUrl": "string"
}
```

### DELETE `/api/me/avatar`
**Response:**
```json
{
  "success": true
}
```

### POST `/api/auth/logout`
**Response:**
```json
{
  "success": true
}
```

---

## 7. Interview Decisions Summary

| 決策           | 確認值                                   |
| -------------- | ---------------------------------------- |
| 頭像驗證       | 前端驗證                                 |
| 頭像尺寸       | 推薦 256×256、自動縮放/裁剪              |
| 上傳失敗       | Inline 錯誤、可立即重試                  |
| i18n 方案      | 對照檔（src/i18n/locales/{locale}.json） |
| 支援語言       | zh-TW、zh-CN、en、ja、ko（初期全部）     |
| 語言變更       | 存檔後 reload                            |
| 主題同步       | 重新整理後才同步                         |
| Save 中 Cancel | 禁用                                     |
| API 失敗恢復   | 保留表單值 + inline 錯誤 + 允許重試      |
| 錯誤自動清除   | 修改表單時自動清除                       |
| 鍵盤操作       | 基本操作（Tab、Left/Right、Space/Enter） |
| 屏幕閱讀器     | 暫不實現動態宣告                         |
| 資料快取       | 無快取；每次都重新呼叫 GET /api/me       |
| 主題動畫       | 淡入/淡出 200ms                          |

---

## 8. Reference

- **Goal:** `.devflow/goal/g02-personal-interface-settings.md`
- **Intent:** `.devflow/intent/g02-personal-interface-settings.md`
- **Interview:** `.devflow/interview/g02-personal-interface-settings.md`
- **Design Spec:** `.devflow/design/README.md` §5.2 — layout、state model、components
- **Design Mockup:** `.devflow/design/Personal Settings.html`
- **Related Goal:** `g01-authentication-access-management`

---

## 9. Readiness Checklist

- [x] Goal 與 Intent 均已確認
- [x] Interview 已完成，所有開放問題均獲得回答
- [x] Scope 明確，不含歧義
- [x] Design constraints 與 token 系統已確認
- [x] Data contracts 已定版
- [x] Task breakdown 可供任務分配
- [x] 無需進一步 clarification；可進入實作階段

**下一步：** 根據 Task Breakdown 建立具體的任務清單，分配責任，排定時程。
