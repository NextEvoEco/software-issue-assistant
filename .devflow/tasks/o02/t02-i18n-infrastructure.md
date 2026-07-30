# Task: i18n 基礎設施與翻譯檔案結構

**ID:** t03-i18n-infrastructure  
**Phase:** 1 - Foundation  
**Priority:** 🔴 Critical  
**Status:** ⬜ todo  
**Objective Ref:** `.devflow/objective/o02-personal-interface-settings.md` §2.3  
**Interview Ref:** `.devflow/interview/g02-personal-interface-settings.md` §2.2-2.5  
**Date Created:** 2026-07-30  

---

## 1. Objective

建立國際化 (i18n) 基礎設施，支援多語言介面。建立翻譯檔案結構、實作 i18n provider（例如 i18next、React-i18next），並準備初期五種語言（zh-TW、zh-CN、en、ja、ko）的翻譯檔案。

---

## 2. Scope

### 2.1 i18n 庫選擇與配置

**推薦方案：i18next + React-i18next**
- 業界標準，支援命名空間、複數形、變數插值
- React Context 整合，支援動態語言切換
- 支援遞延加載翻譯檔案

**替代方案：其他 i18n 庫** （如 `next-intl`、`lingui` 等）
- 若團隊已有既定選擇，應遵循既有慣例
- 確認新選擇與現有架構相容

**決定：** [待確認] 使用哪個 i18n 庫

### 2.2 翻譯檔案結構

**檔案位置與命名：**
```
src/
├── i18n/
│   ├── locales/
│   │   ├── zh-TW.json    # 繁體中文
│   │   ├── zh-CN.json    # 簡體中文
│   │   ├── en.json       # 英文
│   │   ├── ja.json       # 日文
│   │   └── ko.json       # 韓文
│   └── config.ts         # i18n 初始化與配置
├── hooks/
│   └── useTranslation.ts # 自訂 hook（可選）
└── types/
    └── i18n.ts          # TypeScript 類型（可選）
```

**翻譯檔案格式（JSON）：**
```json
{
  "settings": {
    "title": "Personal Settings",
    "accountCard": {
      "title": "Account",
      "displayName": "Display name",
      "email": "Email",
      "emailHint": "Managed by SSO",
      "avatar": {
        "help": "PNG or JPG, up to 2 MB",
        "change": "Change photo",
        "remove": "Remove"
      }
    },
    "languageCard": {
      "title": "Language",
      "help": "Applies to the interface. Document content is unaffected."
    },
    "appearanceCard": {
      "title": "Appearance",
      "help": "System follows your device setting.",
      "preview": "Live preview"
    },
    "actions": {
      "save": "Save",
      "cancel": "Cancel",
      "unsavedWarning": "Unsaved changes are discarded when you leave this page."
    },
    "errors": {
      "avatarTooLarge": "File size cannot exceed 2 MB",
      "avatarInvalidFormat": "Only PNG or JPG formats are supported",
      "avatarInvalidSize": "Recommended size is 256×256 pixels",
      "saveFailed": "Failed to save settings. Please try again.",
      "loadFailed": "Failed to load settings."
    },
    "success": {
      "saved": "Settings saved successfully"
    }
  },
  "languages": {
    "zhTW": "繁體中文",
    "zhCN": "簡體中文",
    "en": "English",
    "ja": "日本語",
    "ko": "한국어"
  },
  "themes": {
    "light": "Light",
    "dark": "Dark",
    "system": "System"
  }
}
```

### 2.3 i18n Provider 實作

**React Context / Hook 提供：**
```typescript
// hooks/useTranslation.ts
export const useTranslation = (namespace?: string) => {
  const { t, i18n } = useTranslationLib(namespace);
  return { t, currentLocale: i18n.language };
};

// 或直接使用 i18next 的 useTranslation hook
```

**初始化配置：**
```typescript
// i18n/config.ts
import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import zhTW from './locales/zh-TW.json';
import zhCN from './locales/zh-CN.json';
import en from './locales/en.json';
import ja from './locales/ja.json';
import ko from './locales/ko.json';

i18n.use(initReactI18next).init({
  resources: { zhTW, zhCN, en, ja, ko },
  lng: 'zh-TW', // 預設語言
  fallbackLng: 'en',
  interpolation: { escapeValue: false },
});

export default i18n;
```

### 2.4 使用示例

**在 React 元件中：**
```tsx
const PersonalSettings = () => {
  const { t, currentLocale } = useTranslation('settings');
  
  return (
    <div>
      <h1>{t('title')}</h1>
      <p>{t('accountCard.displayName')}</p>
      <button>{t('actions.save')}</button>
    </div>
  );
};
```

**語言切換：**
```tsx
const changeLanguage = (locale) => {
  i18n.changeLanguage(locale);
  // Personal Settings 頁面 Save 後應呼叫此函式
};
```

### 2.5 Namespace（可選）

若翻譯檔案過大，可按功能分命名空間：
```
locales/
├── zh-TW/
│   ├── common.json      # 通用文案
│   ├── settings.json    # Personal Settings 專用
│   └── errors.json      # 錯誤訊息
├── en/
│   ├── common.json
│   ├── settings.json
│   └── errors.json
...
```

---

## 3. Acceptance Criteria

- ✓ i18n 庫選定並安裝（package.json 已更新）
- ✓ 翻譯檔案結構位於 `src/i18n/locales/{locale}.json`
- ✓ 初期五種語言（zh-TW、zh-CN、en、ja、ko）的翻譯檔案已建立（英文完整；其他語言可為佔位符或機器翻譯初稿）
- ✓ i18n 初始化配置完成，預設語言為 zh-TW
- ✓ i18n Provider 在 React 應用根節點初始化（如 App.tsx 或 _app.tsx）
- ✓ useTranslation hook 可在元件中使用
- ✓ 語言切換功能可正常運作（changeLanguage API 可用）
- ✓ 無 console 警告或錯誤

---

## 4. Technical Details

### 4.1 Dependencies
- `i18next` v23+
- `react-i18next` v13+
- （可選）`i18next-http-middleware` 若需 backend 支援

### 4.2 File Location
- Config: `src/i18n/config.ts`
- Locales: `src/i18n/locales/*.json`
- Types: `src/types/i18n.ts` (TypeScript 類型定義)
- Hook: `src/hooks/useTranslation.ts` (若需包裝)

### 4.3 TypeScript Support
定義翻譯鍵的類型，以提供開發時的 IDE 自動完成：
```typescript
// src/types/i18n.ts
type TranslationKeys = 'settings.title' | 'settings.accountCard.displayName' | ...

// 使用 i18next 的 Namespace 類型：
declare module 'i18next' {
  interface CustomTypeOptions {
    resources: {
      settings: typeof import('../i18n/locales/en.json');
    };
  }
}
```

### 4.4 Dynamic Language Change
當使用者在 Personal Settings 中選擇語言並點擊 Save 時：
1. Frontend 呼叫 PATCH `/api/me` 更新 locale
2. API 返回成功後，呼叫 `i18n.changeLanguage(newLocale)`
3. 頁面 reload（根據 interview 決策）
4. 介面語言隨新設定重新渲染

---

## 5. Deliverables

- [x] i18n/config.ts — i18n 初始化與配置
- [x] i18n/locales/en.json — 英文翻譯（完整）
- [x] i18n/locales/zh-TW.json — 繁體中文翻譯（完整）
- [x] i18n/locales/zh-CN.json — 簡體中文翻譯（初稿）
- [x] i18n/locales/ja.json — 日文翻譯（初稿）
- [x] i18n/locales/ko.json — 韓文翻譯（初稿）
- [x] hooks/useTranslation.ts（可選）— 自訂 hook
- [x] types/i18n.ts（可選）— TypeScript 類型定義
- [x] App 根節點初始化 — i18n Provider 配置

---

## 6. Dependencies & Blockers

- **依賴：** 設計文案確認（Personal Settings 頁面標籤、按鈕、提示）
- **依賴：** T01、T02、T04 可並行；無依序要求

---

## 7. Estimation & Timeline

- **估算：1.5 天**
  - 庫選定 & 初始化：0.5 天
  - 翻譯檔案結構 & 英文內容：0.5 天
  - 其他語言初稿 & 測試：0.5 天

---

## 8. Review Checklist

- [ ] i18n 庫正確安裝與配置
- [ ] 五種語言翻譯檔案已建立
- [ ] 英文翻譯內容完整、準確
- [ ] 其他語言翻譯初稿已建立（可由翻譯團隊後續改進）
- [ ] useTranslation hook 在元件中可正常使用
- [ ] 語言切換時 UI 即時更新
- [ ] 無 console 警告或缺失鍵的錯誤
- [ ] TypeScript 類型推論正確

---

## 9. Post-Implementation Notes

### 翻譯維護
- **英文內容：** 工程團隊負責更新與維護
- **其他語言：** 可由翻譯團隊維護；使用 i18n 平臺工具（如 Crowdin、Phrase）加速
- **新增語言：** 僅需在 `src/i18n/locales/` 加入 `{locale}.json` 檔案，無需修改元件或配置邏輯

### 擴展策略
若未來需要支援更多頁面翻譯：
1. 現有結構已支援新增命名空間（namespaces）
2. 新頁面可建立對應的 namespace 檔案
3. useTranslation hook 可指定 namespace

---

## 10. Notes

- 初期五種語言中，en 與 zh-TW 為優先級最高；其他可為機器翻譯初稿，日後改進
- 若團隊無翻譯資源，建議使用機器翻譯工具（Google Translate API）生成初稿
- 確保所有翻譯鍵不含特殊字符或無效字符，避免 JSON parse 錯誤
