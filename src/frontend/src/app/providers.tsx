import { createContext, useContext, useEffect, useMemo, useState, type ReactNode } from "react";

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

export type ThemeMode = "light" | "dark" | "system";

type AppSettings = {
  locale: Locale;
  setLocale: (locale: Locale) => void;
  theme: ThemeMode;
  setTheme: (theme: ThemeMode) => void;
  conversationContext: string;
  setConversationContext: (value: string) => void;
};

const AppSettingsContext = createContext<AppSettings | null>(null);

export function AppProviders({ children }: { children: ReactNode }) {
  const [locale, setLocaleState] = useState<Locale>(() => readStoredLocale());
  const [theme, setThemeState] = useState<ThemeMode>(() => readStoredTheme());
  const [conversationContext, setConversationContext] = useState("");

  function setLocale(nextLocale: Locale) {
    window.localStorage.setItem("sia.locale", nextLocale);
    setLocaleState(nextLocale);
  }

  function setTheme(nextTheme: ThemeMode) {
    window.localStorage.setItem("sia.theme", nextTheme);
    setThemeState(nextTheme);
  }

  useEffect(() => {
    document.documentElement.lang = locale;
    document.documentElement.dir = locale === "ar" ? "rtl" : "ltr";
  }, [locale]);

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
  }, [theme]);

  const value = useMemo(
    () => ({ locale, setLocale, theme, setTheme, conversationContext, setConversationContext }),
    [conversationContext, locale, theme],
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

function readStoredTheme(): ThemeMode {
  const stored = window.localStorage.getItem("sia.theme");
  if (stored === "light" || stored === "dark" || stored === "system") {
    return stored;
  }
  return "light";
}
