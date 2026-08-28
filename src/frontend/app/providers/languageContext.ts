import { createContext, useContext } from 'react';

import type { LocaleCode, LocaleDefinition, TextDirection } from '@shared/i18n/locales';

export interface LanguageContextValue {
  locale: LocaleCode;
  direction: TextDirection;
  available: readonly LocaleDefinition[];
  setLocale: (locale: LocaleCode) => void;
}

export const LanguageContext = createContext<LanguageContextValue | null>(null);

export function useLanguage(): LanguageContextValue {
  const value = useContext(LanguageContext);
  if (!value) {
    throw new Error('useLanguage must be used inside LanguageProvider');
  }
  return value;
}
