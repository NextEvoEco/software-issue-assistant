import { useCallback, useEffect, useMemo, useState, type ReactNode } from 'react';

import {
  DEFAULT_LOCALE,
  directionOf,
  isLocaleCode,
  LOCALE_CODES,
  LOCALES,
  type LocaleCode,
} from '@shared/i18n/locales';

import { LanguageContext, type LanguageContextValue } from '@shared/i18n/languageContext';

const STORAGE_KEY = 'sia.locale';

const AVAILABLE = LOCALE_CODES.map((code) => LOCALES[code]);

function readStoredLocale(): LocaleCode {
  const stored = globalThis.localStorage?.getItem(STORAGE_KEY);
  return isLocaleCode(stored) ? stored : DEFAULT_LOCALE;
}

export interface LanguageProviderProps {
  children: ReactNode;
  initialLocale?: LocaleCode;
}

export function LanguageProvider({ children, initialLocale }: LanguageProviderProps) {
  const [locale, setLocaleState] = useState<LocaleCode>(() => initialLocale ?? readStoredLocale());

  const direction = directionOf(locale);

  // Arabic must flip the whole document, not just the text block.
  useEffect(() => {
    document.documentElement.lang = locale;
    document.documentElement.dir = direction;
  }, [locale, direction]);

  const setLocale = useCallback((next: LocaleCode) => {
    setLocaleState(next);
    globalThis.localStorage?.setItem(STORAGE_KEY, next);
  }, []);

  const value = useMemo<LanguageContextValue>(
    () => ({ locale, direction, available: AVAILABLE, setLocale }),
    [locale, direction, setLocale],
  );

  return <LanguageContext value={value}>{children}</LanguageContext>;
}
