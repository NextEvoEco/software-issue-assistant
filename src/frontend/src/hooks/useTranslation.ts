import { useTranslation as useI18nextTranslation } from 'react-i18next';
import type { AppLocale } from '../i18n/config';
import { changeAppLanguage } from '../i18n/config';

export function useTranslation(namespace: 'translation' = 'translation') {
  const { t, i18n, ready } = useI18nextTranslation(namespace);
  return {
    t,
    i18n,
    ready,
    currentLocale: i18n.language as AppLocale,
    changeLanguage: (locale: AppLocale) => changeAppLanguage(locale),
  };
}

export default useTranslation;
