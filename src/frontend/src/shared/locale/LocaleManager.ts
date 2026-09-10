import { loadCJKFont, type CjkLocale, type CjkScript, type StyleLocale } from "../fonts/FontLoader";

export type { StyleLocale };
export type TextDirection = "ltr" | "rtl";

export type LocaleStyleConfig = {
  dir: TextDirection;
  needsCJK: boolean;
  cjkScript?: CjkScript;
};

export const LOCALE_STYLE_MAP: Record<StyleLocale, LocaleStyleConfig> = {
  en: { dir: "ltr", needsCJK: false },
  "zh-TW": { dir: "ltr", needsCJK: true, cjkScript: "TC" },
  "zh-CN": { dir: "ltr", needsCJK: true, cjkScript: "SC" },
  ja: { dir: "ltr", needsCJK: true, cjkScript: "JP" },
  ko: { dir: "ltr", needsCJK: true, cjkScript: "KR" },
  ar: { dir: "rtl", needsCJK: false },
  es: { dir: "ltr", needsCJK: false },
  fr: { dir: "ltr", needsCJK: false },
  ru: { dir: "ltr", needsCJK: false },
};

/**
 * Existing app locale ids (`en-US`, `ja-JP`, …) map onto the nine style locales.
 * i18n storage keys stay unchanged; only dir / CJK inject use this table.
 */
const LOCALE_ALIASES: Record<string, StyleLocale> = {
  en: "en",
  "en-US": "en",
  "zh-TW": "zh-TW",
  "zh-CN": "zh-CN",
  ja: "ja",
  "ja-JP": "ja",
  ko: "ko",
  "ko-KR": "ko",
  ar: "ar",
  es: "es",
  "es-ES": "es",
  fr: "fr",
  "fr-FR": "fr",
  ru: "ru",
};

export function resolveStyleLocale(value: string): StyleLocale | null {
  return LOCALE_ALIASES[value] ?? null;
}

function applyDir(dir: TextDirection): void {
  document.documentElement.setAttribute("dir", dir);
}

/**
 * Set `<html dir>` from the nine-locale map and notify FontLoader for CJK locales.
 * Unknown values set `dir="ltr"` and do not inject CJK fonts.
 */
export function initLocale(locale: string): void {
  const resolved = resolveStyleLocale(locale);
  if (!resolved) {
    applyDir("ltr");
    return;
  }
  const config = LOCALE_STYLE_MAP[resolved];
  applyDir(config.dir);
  if (config.needsCJK) {
    loadCJKFont(resolved as CjkLocale);
  }
}

export const LocaleManager = {
  init: initLocale,
};
