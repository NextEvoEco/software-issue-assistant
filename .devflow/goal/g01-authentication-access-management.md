# Goal: 登入及人員權限管理

**ID:** g01-authentication-access-management
**Track:** requirement
**Date:** 2026-07-29
**Status:** draft
**Roadmap Ref:** `.devflow/goal/roadmap.md`
**Interview Ref:** not yet created

---

## 1. Purpose

建立 Software Issue Assistant 的第一個功能版本基線：使用者必須能登入、登出，系統必須能保護受限制功能，管理者必須能治理人員帳號、角色與存取權限。此 goal 對應 roadmap `v1`，重構自舊 `g5-authentication-access-management`。

---

## 2. Scope

### Covers

* 使用者登入、登入失敗、登出與工作階段處理。
* 未驗證使用者導向 `/login`，登入成功後進入主要 Issue Trace Search。
* 受保護前端路由與後端 API 授權檢查。
* 人員帳號的檢視、建立或維護、啟用、停用、鎖定與解鎖。
* 角色與權限模型，以及管理者進行人員、角色與權限指派的流程。
* 登入嘗試、帳號狀態與重要權限異動的稽核需求。
* Login 與 User Management UI 依循 `.devflow/design/` 規格。

### Does Not Cover

* 個人語言、主題、顯示名稱與頭像偏好；這些屬於 `g02-personal-interface-settings`。
* 檔案上傳、檔案列表、問答對話或知識回饋。
* 未經確認的公開註冊、社群登入、magic link 或第三方登入按鈕。
* 未經 technical track 確認的 SSO、身分供應商或目錄服務選型。
* 進階企業核准工作流程、組織階層或跨租戶治理。

---

## 3. Confirmed Decisions

* 系統必須要求經驗證的身分才能存取受保護功能。
* Login 畫面的版面、欄位、錯誤狀態與互動以 `.devflow/design/README.md` 和 `.devflow/design/Login.html` 為 UI 契約。
* User Management 畫面以 `.devflow/design/User Management.html` 為 UI 契約。
* 登入成功後進入主要 Issue Trace Search；登出後回到 `/login`。
* 權限必須在後端 API 強制執行，不能只依賴前端隱藏控制項。
* 權限模型至少要能區分一般使用者與管理人員；最終角色集合及權限矩陣需由下游 Interview 或 Objective 確認。
* 帳號、角色與重要權限異動必須可追溯。
* 驗證方式、工作階段機制、密碼策略、SSO 與安全控制屬於 technical track 決策。

---

## 4. Downstream Artifacts

| Artifact                               | Path                                                                         |
| -------------------------------------- | ---------------------------------------------------------------------------- |
| Intent                                 | `.devflow/intent/g01-authentication-access-management.md`                    |
| Interview                              | `.devflow/interview/g01-authentication-access-management.md`                 |
| Objective                              | `.devflow/objective/o01-authentication-access-management.md`                 |
| Tasks                                  | `.devflow/tasks/o01/t{NN}-{slug}.md`                                         |
| Context updates (technical track only) | not applicable                                                               |

---

## 5. Success Condition

* [ ] 使用者可以依 Login 設計完成登入、看到提交中與失敗狀態，並在成功後進入主要功能。
* [ ] 登出會清除有效工作階段並導向 `/login`。
* [ ] 未驗證或權限不足的要求會在前端路由與後端 API 得到一致且安全的處理。
* [ ] 管理人員可以檢視與管理人員帳號狀態。
* [ ] 已確認的角色與權限矩陣可被指派、撤銷並由系統強制執行。
* [ ] 登入失敗、帳號狀態與重要權限變更具有可驗證的稽核記錄。
* [ ] Login 與 User Management UI 已依 `.devflow/design/` 完成視覺、互動、錯誤狀態與無障礙驗證。
* [ ] 安全、隱私、測試與技術支援需求已透過 downstream Objective 或 technical interview 確認。

---

## 6. Cross-Track Reference

**Originating artifact:** none
**Related artifacts:** `g5-authentication-access-management`、`g02-personal-interface-settings`
