/**
 * The nine locales required by docs/design/ui-components.md. Arabic is the only
 * right-to-left locale, and the language selector in T04 renders exactly this list.
 */

export type TextDirection = 'ltr' | 'rtl';

export interface LocaleDefinition {
  readonly code: LocaleCode;
  readonly nativeName: string;
  readonly englishName: string;
  readonly direction: TextDirection;
}

export const LOCALE_CODES = ['en', 'zh-TW', 'zh-CN', 'ja', 'ko', 'fr', 'es', 'ru', 'ar'] as const;

export type LocaleCode = (typeof LOCALE_CODES)[number];

export const DEFAULT_LOCALE: LocaleCode = 'en';

export const LOCALES: Readonly<Record<LocaleCode, LocaleDefinition>> = {
  en: { code: 'en', nativeName: 'English', englishName: 'English', direction: 'ltr' },
  'zh-TW': {
    code: 'zh-TW',
    nativeName: '繁體中文',
    englishName: 'Traditional Chinese',
    direction: 'ltr',
  },
  'zh-CN': {
    code: 'zh-CN',
    nativeName: '简体中文',
    englishName: 'Simplified Chinese',
    direction: 'ltr',
  },
  ja: { code: 'ja', nativeName: '日本語', englishName: 'Japanese', direction: 'ltr' },
  ko: { code: 'ko', nativeName: '한국어', englishName: 'Korean', direction: 'ltr' },
  fr: { code: 'fr', nativeName: 'Français', englishName: 'French', direction: 'ltr' },
  es: { code: 'es', nativeName: 'Español', englishName: 'Spanish', direction: 'ltr' },
  ru: { code: 'ru', nativeName: 'Русский', englishName: 'Russian', direction: 'ltr' },
  ar: { code: 'ar', nativeName: 'العربية', englishName: 'Arabic', direction: 'rtl' },
};

export function isLocaleCode(value: unknown): value is LocaleCode {
  return typeof value === 'string' && (LOCALE_CODES as readonly string[]).includes(value);
}

export function directionOf(locale: LocaleCode): TextDirection {
  return LOCALES[locale].direction;
}
