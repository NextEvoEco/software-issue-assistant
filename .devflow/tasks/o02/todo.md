# O02 待完成事項

**目標**：O02 個人化介面設定  
**狀態**：待處理  
**檢核日期**：2026-07-31  
**來源**：`.devflow/objective/o02-personal-interface-settings.md`、
`.devflow/tasks/o02/t01-t02`

---

## 說明

目前只有 SegmentedControl 與 i18n 基礎設施具有實作與 evidence。Personal
Settings 頁面、共用表單元件、主題系統、個人設定 API、頭像流程及完整驗收仍未完成。
本清單只列出尚未實作、尚未完成或尚未達標的事項。

## P0：既有基礎元件修正

### T01 SegmentedControl

- [ ] 將 `SegmentedControl.module.css` 中 token layer 以外的 5 處 raw color
      改為設計 token。
- [ ] 補足 selected shadow、disabled chip 等缺少的 light/dark tokens。
- [ ] 修正 user-event focus update 造成的 React `act()` warnings。
- [ ] 重新執行 SegmentedControl unit tests，確認無 console warnings。
- [ ] 重新產生 coverage，確認元件 coverage 仍 ≥85%。
- [ ] 完成 light/dark 視覺驗證並保存 evidence。

### T02 i18n 基礎設施

- [ ] 修正 `src/frontend/src/hooks/useTranslation.ts` 的 i18next namespace
      TypeScript 型別錯誤。
- [ ] 將初始 `<html lang="en">` 改為與預設語系 `zh-TW` 一致，或在 i18n
      初始化完成時立即同步 `document.documentElement.lang`。
- [ ] 確認 `npm run build` 可成功完成。
- [ ] 修正本機 Vitest 執行後無輸出且持續停滯的問題。
- [ ] 重新執行 i18n tests，逐一確認 zh-TW、zh-CN、en、ja、ko 切換、
      fallback 與翻譯鍵均正常。
- [ ] 增加不支援語系輸入時回退至 English 的測試。
- [ ] 增加每次切換後 `<html lang>` 正確更新的測試。
- [ ] 確認測試期間無 missing-key、React `act()` 或其他 console warnings。
- [ ] 檢核五種語言的翻譯 key 結構一致且內容完整。
- [ ] 實作 locale 持久化；目前 reload 後會回到預設 `zh-TW`。
- [ ] Save 成功後保存 locale，reload 時由使用者設定初始化 i18n。
- [ ] 驗證登出再登入後仍會復原使用者保存的 locale。

## P0：所有 UI 多語內容

目前五個 locale 檔案各有 31 個相同翻譯鍵，但只涵蓋 Personal Settings。
以下畫面與共用元件尚未建立完整翻譯內容。

### 共用 App Shell 與元件

- [ ] 建立 sidebar navigation、header、avatar menu、logout、loading、empty、
      error、confirmation dialog 與 toast 的五語翻譯鍵。
- [ ] 建立 Button、TextField、PasswordField、Checkbox、status badge、
      pagination、modal 等共用元件的 accessible labels 與狀態文案翻譯鍵。
- [ ] 將所有使用者可見的 validation 與 API error message 對應到穩定的
      error code，再由前端翻譯，不直接顯示後端英文訊息。
- [ ] 搜尋所有 `.tsx`／`.ts` 使用者可見 literal，移至 locale files；
      語言名稱等核准保留 native script 的選項標籤除外。

### Login

- [ ] 建立品牌標題、欄位 label、placeholder、Show/Hide password、
      Remember me、Forgot password、Sign in、Signing in、Try again 與 footer
      note 的五語翻譯。
- [ ] 建立 sign-in failed banner、incorrect credentials、attempts remaining、
      account locked、validation 與其他登入錯誤的五語翻譯。
- [ ] 驗證登入頁切換或載入已保存語系時，所有文案及 ARIA label 一致更新。

### Personal Settings

- [ ] 確認現有 31 個 Personal Settings 翻譯鍵涵蓋實際完成頁面的所有文案。
- [ ] 補上 loading、saving、retry、avatar upload progress、avatar errors、
      remove confirmation、system theme 說明與 toast 等尚未出現在現有
      locale files 的文案。
- [ ] 檢核日文 `settings.title` 目前使用中文「個人設定」，確認並修正為核准的
      日文譯文。
- [ ] 由產品或翻譯人員審閱 zh-CN、ja、ko 初稿，不只驗證 JSON key 存在。

### Software Issue Assistant／Issue Trace Search

- [ ] 建立頁面 title、subtitle、model/status badge、composer、placeholder、
      send、streaming 與 conversation actions 的五語翻譯。
- [ ] 建立 clarifying、low-confidence、no-results、missing information、
      source、page、section、chunk excerpt 與 Show/Hide full trace 的五語翻譯。
- [ ] 建立固定 13 個 Issue Trace 欄位、三個 section label、empty-field
      placeholder 及 confidence/similarity labels 的五語翻譯。
- [ ] 建立 Answer Rating 的 dimensions、notes、stars、tags、comment、
      character counter、submit 與 thank-you state 的五語翻譯。
- [ ] 建立 New Issue modal 的 metadata、13 個欄位、Cancel、Create Issue
      及成功 toast 的五語翻譯。

### File List

- [ ] 建立頁面 title、file count、Upload Files、file metadata、Not analyzed、
      parsed field tags、overflow、empty、loading 與 error states 的五語翻譯。
- [ ] 處理單複數與數量插值，例如 `1 file`／`N files`。

### File Upload

- [ ] 建立頁面 title、View File List、drop-zone instructions、Browse files、
      file validation 與 queue actions 的五語翻譯。
- [ ] 建立 Upload、Parsing、Indexing、Ready、failed、retry、remove、
      progress 與 parsed fields 等狀態的五語翻譯。
- [ ] 驗證上傳進行中切換語系時，只更新顯示文案，不中斷 queue state。

### 多語完整性自動檢查

- [ ] 建立 locale schema/key parity test，以 English 為基準檢查缺少與多餘 key。
- [ ] 建立禁止未翻譯 key 或 fallback key 直接出現在畫面的測試。
- [ ] 建立主要畫面的參數化測試，逐一以五種 locale render。
- [ ] 驗證日期、時間、檔案大小、數字與複數形使用目前 locale 格式化。
- [ ] 驗證切換語系不會清除表單、對話、上傳 queue 或其他使用者狀態。
- [ ] 驗證 reload、登出／登入及新工作階段均載入保存的使用者語系。

## P0：DevFlow 任務與狀態修正

- [ ] 統一 O02 任務編號；目前檔名為
      `t02-i18n-infrastructure.md`，但文件內部 ID 為
      `t03-i18n-infrastructure`。
- [ ] 依實際執行順序修正 objective 的 Task Breakdown 與 task references。
- [ ] 為後續工作建立獨立 task 文件，避免只在 objective 中宣告。
- [ ] 將 `.devflow/objective/o02-personal-interface-settings.md` 中尚未實作的
      scope、success criteria 與 task checkbox 改回未完成。
- [ ] 將 O02 objective 狀態由 `ready-for-development` 更新為符合實際進度的
      `in-progress`。
- [ ] 更新 `.devflow/status.md`，使 Current Task、Progress、Resume Point 與
      實際結果一致。

## P0：前端共用基礎

### 表單元件

- [ ] 實作符合 `.devflow/design/README.md` §3.2 的 `TextField`。
- [ ] 支援 label、value、onChange、placeholder、readOnly、error、suffix。
- [ ] 支援 read-only、focus、error、`aria-invalid` 與
      `aria-describedby` 狀態。
- [ ] 建立 TextField unit tests 與 light/dark 視覺驗證。

### Theme Provider

- [ ] 建立 light、dark、system 三種模式的 Theme Provider。
- [ ] 由 `.devflow/design/README.md` §2.1、§2.2 建立完整 token layer。
- [ ] 實作 `prefers-color-scheme` 初始偵測與變更監聽。
- [ ] 套用主題至整個 application，而非只切換 preview host。
- [ ] 驗證 sidebar、header、cards、inputs、segmented controls、menus、
      buttons 與 preview strip 均完整換色。
- [ ] 驗證 body text 對比 ≥4.5:1、accent 對比 ≥3:1。

## P0：Personal Settings 頁面

### App Shell 與路由

- [ ] 建立 `/settings` private route。
- [ ] 實作 52px sidebar、sticky header、main content 與 footer action bar。
- [ ] `/settings` 不標示任何 nav icon active，改由 avatar 顯示 active ring。
- [ ] 依設計使用 `max-width:740px`、`padding:24px 32px 26px` 與
      `gap:16px`。

### Account Card

- [ ] 顯示 56×56 頭像、顯示名稱與唯讀 email。
- [ ] 支援 `emailEditable` flag，預設為 false。
- [ ] 實作 Change photo 與 Remove 操作。
- [ ] 前端驗證 PNG/JPG、檔案大小 ≤2 MB。
- [ ] 實作頭像預覽及 inline error/retry。
- [ ] 確認是否由前端或後端負責 256×256 resize/crop，並統一 objective
      中互相矛盾的描述。

### Language Card

- [ ] 以資料陣列提供語言選項，不在 SegmentedControl 寫死選項數量。
- [ ] 將語言選擇接入 form state 並標記 dirty。
- [ ] 依確認後的產品範圍顯示 zh-TW、zh-CN、en、ja、ko；若與設計
      `zh-Hant | en | 日本語 Soon` 不同，先在 objective 記錄核准偏差。
- [ ] Save 成功後保存 locale、套用語言並依 interview 決策 reload。

### Appearance Card

- [ ] 顯示 Light、Dark、System 三個選項。
- [ ] 每個選項提供 18×13 preview swatch。
- [ ] 實作 132×78 Live Preview mini-window。
- [ ] 實作確認過的 200ms preview 淡入／淡出；此動畫與 design README
      「不使用 page/card entrance animation」不得衝突。
- [ ] 切換選項時立即預覽整個 application theme，Cancel 時可還原。

### 表單狀態與操作

- [ ] 實作 loading、dirty、saving、error 與 last-persisted state。
- [ ] Save 時呼叫 API、禁用重複提交並顯示 saving 狀態。
- [ ] Save 成功後清除 dirty 並顯示 confirmation toast。
- [ ] Save 失敗時保留表單值、顯示 inline error 並允許重試。
- [ ] 修改表單時自動清除對應錯誤。
- [ ] Cancel 時還原已保存值並導航至 `/`。
- [ ] Save 與 File List 的 Upload Files 使用相同 primary button 樣式。

## P0：後端個人設定 API

- [ ] 擴充 user model 與 migration，保存 `display_name`、`locale`、`theme`
      與 `avatar_url` 等必要欄位。
- [ ] 實作 `GET /api/me`，只回傳目前登入使用者資料。
- [ ] 實作 `PATCH /api/me`，驗證並更新 displayName、locale、theme。
- [ ] 確認 displayName 的最小／最大長度，目前 objective 尚未定案。
- [ ] locale 僅接受確認後的支援語言代碼。
- [ ] theme 僅接受 `light`、`dark`、`system`。
- [ ] 實作 `POST /api/me/avatar` multipart upload、格式與大小驗證。
- [ ] 實作頭像 resize/crop、儲存與舊檔清理策略。
- [ ] 實作 `DELETE /api/me/avatar`。
- [ ] 將既有 `POST /api/auth/logout` 接入前端 avatar menu。
- [ ] 確認所有個人設定操作只能讀寫目前登入使用者資料。

## P1：整合、無障礙與瀏覽器驗證

- [ ] 驗證重新登入後 displayName、avatar、locale 與 theme 均能復原。
- [ ] 驗證每次進入 `/settings` 都重新呼叫 `GET /api/me`。
- [ ] 驗證未登入進入 `/settings` 會導向 `/login`。
- [ ] SegmentedControl 支援 arrow keys、Space、Enter 與可見 focus。
- [ ] 所有輸入與按鈕均可由鍵盤聚焦及操作。
- [ ] Avatar menu 支援 click、outside click、Esc 與焦點返回。
- [ ] Inline error 具備 `aria-invalid` 與正確的 `aria-describedby`。
- [ ] 驗證 Chrome、Edge 及專案確認的其他支援瀏覽器。
- [ ] 依 `.devflow/design/Personal Settings.html` 進行視覺比對。
- [ ] 記錄所有核准的 design deviation。

## P1：測試與文件

- [ ] 建立 Personal Settings component/unit tests。
- [ ] 建立 Theme Provider 與 system preference tests。
- [ ] 建立 form dirty/save/cancel/error recovery tests。
- [ ] 建立 avatar validation、upload、replace、remove tests。
- [ ] 建立個人設定 API 權限、validation 與 persistence tests。
- [ ] 建立前後端整合測試，涵蓋 load、save、reload 與重新登入。
- [ ] 確認 frontend test suite 全部穩定通過且無 console warnings。
- [ ] 確認 `npm run build`、type-check 與 lint 全部通過。
- [ ] 為每個完成 task 建立繁體中文 DevFlow evidence。
- [ ] `docs/` 下的使用者及 API 文件使用英文。

---

## O02 完成條件

- [ ] O02 所有必要 task 均已建立、實作並通過 review checklist。
- [ ] `/settings` 頁面與 `.devflow/design/README.md` §5.2、
      `.devflow/design/Personal Settings.html` 相符。
- [ ] 五種語言、light/dark/system、個人資料與頭像皆可保存並跨工作階段復原。
- [ ] Login、Personal Settings、Software Issue Assistant、File List、File
      Upload 與共用 App Shell 的所有使用者可見文案均具備五語翻譯。
- [ ] 五種語系可即時切換，且 reload、登出／登入後仍能載入保存的語系。
- [ ] Locale key parity、五語 render、fallback、格式化與狀態保留測試全部通過。
- [ ] 前後端 validation、權限、安全、無障礙與瀏覽器驗證全部通過。
- [ ] Frontend tests、coverage、build、type-check 與 lint 全部通過。
- [ ] 所有完成宣告均有可追溯 evidence，objective、task、status 狀態一致。
