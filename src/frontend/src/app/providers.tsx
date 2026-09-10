import { createContext, useContext, useLayoutEffect, useMemo, useState, type ReactNode } from "react";

import { LocaleManager } from "../shared/locale/LocaleManager";

export type Locale =
  | "en-US"
  | "zh-TW"
  | "zh-CN"
  | "ja-JP"
  | "ko-KR"
  | "fr-FR"
  | "es-ES"
  | "ru"
  | "ar";

type AppSettings = {
  locale: Locale;
  setLocale: (locale: Locale) => void;
  conversationContext: string;
  setConversationContext: (value: string) => void;
};

const AppSettingsContext = createContext<AppSettings | null>(null);

export function AppProviders({ children }: { children: ReactNode }) {
  const [locale, setLocaleState] = useState<Locale>(() => readStoredLocale());
  const [conversationContext, setConversationContext] = useState("");

  function setLocale(nextLocale: Locale) {
    window.localStorage.setItem("sia.locale", nextLocale);
    setLocaleState(nextLocale);
  }

  useLayoutEffect(() => {
    document.documentElement.lang = locale;
    LocaleManager.init(locale);
  }, [locale]);

  const value = useMemo(
    () => ({ locale, setLocale, conversationContext, setConversationContext }),
    [conversationContext, locale],
  );

  return <AppSettingsContext.Provider value={value}>{children}</AppSettingsContext.Provider>;
}

export function useAppSettings() {
  const context = useContext(AppSettingsContext);
  if (!context) {
    throw new Error("useAppSettings must be used inside AppProviders");
  }
  return context;
}

function readStoredLocale(): Locale {
  const stored = window.localStorage.getItem("sia.locale");
  if (
    stored === "en-US" ||
    stored === "zh-TW" ||
    stored === "zh-CN" ||
    stored === "ja-JP" ||
    stored === "ko-KR" ||
    stored === "fr-FR" ||
    stored === "es-ES" ||
    stored === "ru" ||
    stored === "ar"
  ) {
    return stored;
  }
  return "en-US";
}
