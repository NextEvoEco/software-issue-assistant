import type en from '../i18n/locales/en.json';
import type { AppLocale } from '../i18n/config';

export type TranslationResource = typeof en;

declare module 'i18next' {
  interface CustomTypeOptions {
    defaultNS: 'translation';
    resources: {
      translation: TranslationResource;
    };
  }
}

export type { AppLocale };
