export type CjkLocale = "zh-TW" | "zh-CN" | "ja" | "ko";
export type StyleLocale = "en" | "zh-TW" | "zh-CN" | "ja" | "ko" | "ar" | "es" | "fr" | "ru";
export type CjkScript = "TC" | "SC" | "JP" | "KR";

const CJK_SCRIPT: Record<CjkLocale, CjkScript> = {
  "zh-TW": "TC",
  "zh-CN": "SC",
  ja: "JP",
  ko: "KR",
};

function notoSansCdnUrl(script: CjkScript): string {
  return `https://fonts.googleapis.com/css2?family=Noto+Sans+${script}:wght@400;500;700&display=swap`;
}

/** Nine-locale CDN map. Non-CJK locales have no Noto Sans URL (CAS-FE-INT-003). */
export const LOCALE_CDN_URLS: Record<StyleLocale, string | null> = {
  en: null,
  "zh-TW": notoSansCdnUrl("TC"),
  "zh-CN": notoSansCdnUrl("SC"),
  ja: notoSansCdnUrl("JP"),
  ko: notoSansCdnUrl("KR"),
  ar: null,
  es: null,
  fr: null,
  ru: null,
};

export function isCjkLocale(value: string): value is CjkLocale {
  return Object.prototype.hasOwnProperty.call(CJK_SCRIPT, value);
}

function stylesheetWithHref(href: string): Element | null {
  return Array.from(document.head.querySelectorAll('link[rel="stylesheet"]')).find(
    (node) => node.getAttribute("href") === href,
  ) ?? null;
}

/**
 * Inject a Noto Sans CJK Google Fonts stylesheet for a CJK locale.
 * Non-CJK values are a no-op. Repeating the same locale does not add a second link.
 */
export function loadCJKFont(locale: string): void {
  if (!isCjkLocale(locale)) {
    return;
  }
  const href = LOCALE_CDN_URLS[locale];
  if (!href || stylesheetWithHref(href)) {
    return;
  }
  const link = document.createElement("link");
  link.rel = "stylesheet";
  link.href = href;
  document.head.appendChild(link);
}

export const FontLoader = {
  loadCJKFont,
};
