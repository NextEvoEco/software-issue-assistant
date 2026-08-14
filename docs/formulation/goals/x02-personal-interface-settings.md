# Goal: 個人化介面設定

**ID:** g02-personal-interface-settings
**Track:** requirement
**Date:** 2026-07-29
**Status:** draft
**Roadmap Ref:** `.devflow/goal/roadmap.md`
**Interview Ref:** not yet created

---

## 1. Purpose

建立 Software Issue Assistant 的第二個功能版本基線：已登入使用者可以調整並保存個人顯示資料、介面語言與外觀主題，並在不同工作階段獲得一致的使用體驗。此 goal 對應 roadmap `v2`，重構自舊 `g6-personal-interface-settings`。

---

## 2. Scope

### Covers

* 個人設定頁與目前使用者資料載入。
* 顯示名稱的編輯與儲存。
* 個人頭像的上傳、替換與移除。
* `zh-Hant` 與 `en` 介面語言選擇與偏好持久化。
* Light、Dark 與 System 外觀主題。
* 主題即時預覽、全站套用與系統主題變更監聽。
* 未儲存變更、儲存中、成功、失敗與取消流程。
* 個人設定 API 與登入使用者資料的權限邊界。
* Personal Settings UI 依循 `.devflow/design/` 規格。

### Does Not Cover

* 登入、登出、帳號啟停、角色或權限管理；這些屬於 `g01-authentication-access-management`。
* 檔案上傳、檔案列表、問答對話或知識回饋。
* 未確認的通知、搜尋、模型或工作區偏好。
* 文件內容的自動翻譯；語言設定只影響介面。
* 任意自訂色彩、版面配置或使用者建立主題。
* 未經確認的電子郵件修改；預設視為身分系統管理且唯讀。

---

## 3. Confirmed Decisions

* Personal Settings 的版面、狀態、互動與資料契約以 `.devflow/design/README.md` 和 `.devflow/design/Personal Settings.html` 為 UI 契約。
* 顯示名稱由使用者管理並可編輯。
* 電子郵件預設為唯讀；是否允許編輯由身分管理能力決定。
* 頭像只接受設計規格允許的圖片格式與大小。
* 介面語言至少支援 `zh-Hant` 與 `en`；新增語系時應擴充選項資料，不應硬編碼固定數量。
* 外觀至少支援 `light`、`dark` 與 `system`，並套用至整個應用程式。
* `system` 必須跟隨裝置色彩偏好並在偏好變更時重新套用。
* 個人偏好必須與目前登入使用者綁定並跨工作階段保留。
* 個人設定只能讀取或修改目前使用者獲授權的資料。
* 設定的實際儲存方式、快取與同步策略屬於 technical track 決策。

---

## 4. Downstream Artifacts

| Artifact                               | Path                                                                         |
| -------------------------------------- | ---------------------------------------------------------------------------- |
| Intent                                 | `.devflow/intent/g02-personal-interface-settings.md`                         |
| Interview                              | `.devflow/interview/g02-personal-interface-settings.md`                      |
| Objective                              | `.devflow/objective/o02-personal-interface-settings.md`                      |
| Tasks                                  | `.devflow/tasks/o02/t{NN}-{slug}.md`                                         |
| Context updates (technical track only) | not applicable                                                               |

---

## 5. Success Condition

* [ ] 已登入使用者可以開啟個人設定頁並看到目前的個人資料與偏好。
* [ ] 使用者可以修改顯示名稱及符合限制的頭像，並得到成功或失敗回饋。
* [ ] 使用者可以切換 `zh-Hant` 與 `en`，且介面語言依偏好更新。
* [ ] 使用者可以切換 Light、Dark 與 System，且整個應用程式依設計 token 正確更新。
* [ ] System 主題會追蹤裝置設定變更。
* [ ] 未儲存變更、Save、Cancel、載入中與儲存失敗狀態均有明確行為。
* [ ] 個人設定跨工作階段保留，且不會修改其他使用者資料。
* [ ] Personal Settings UI 已依 `.devflow/design/` 完成視覺、響應式、互動與無障礙驗證。
* [ ] 個人設定的安全、測試、非功能與技術支援需求已在下游 Objective 或 technical interview 中確認。

---

## 6. Cross-Track Reference

**Originating artifact:** none
**Related artifacts:** `g6-personal-interface-settings`、`g01-authentication-access-management`
