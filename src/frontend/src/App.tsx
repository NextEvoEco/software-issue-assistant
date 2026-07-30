import { useState } from 'react';
import { SegmentedControl } from './components/SegmentedControl';
import { useTranslation } from './hooks/useTranslation';
import type { AppLocale } from './i18n/config';
import { SUPPORTED_LOCALES } from './i18n/config';

const localeLabels: Record<AppLocale, string> = {
  'zh-TW': '繁體中文',
  'zh-CN': '简体中文',
  en: 'English',
  ja: '日本語',
  ko: '한국어',
};

export default function App() {
  const { t, currentLocale, changeLanguage } = useTranslation();
  const [theme, setTheme] = useState('light');

  return (
    <main style={{ padding: 32, display: 'flex', flexDirection: 'column', gap: 24 }}>
      <h1 style={{ fontSize: 18, fontWeight: 600, margin: 0 }}>{t('settings.title')}</h1>

      <section style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
        <h2 style={{ fontSize: 13, fontWeight: 600, margin: 0 }}>{t('settings.languageCard.title')}</h2>
        <p style={{ margin: 0, fontSize: 11.5, color: 'var(--text-muted)' }}>
          {t('settings.languageCard.help')}
        </p>
        <SegmentedControl
          aria-label={t('settings.languageCard.title')}
          value={currentLocale}
          onChange={(next) => {
            void changeLanguage(next as AppLocale);
          }}
          options={SUPPORTED_LOCALES.map((locale) => ({
            label: localeLabels[locale],
            value: locale,
          }))}
        />
      </section>

      <section style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
        <h2 style={{ fontSize: 13, fontWeight: 600, margin: 0 }}>{t('settings.appearanceCard.title')}</h2>
        <p style={{ margin: 0, fontSize: 11.5, color: 'var(--text-muted)' }}>
          {t('settings.appearanceCard.help')}
        </p>
        <SegmentedControl
          aria-label={t('settings.appearanceCard.title')}
          value={theme}
          onChange={(next) => {
            setTheme(next);
            document.documentElement.setAttribute(
              'data-theme',
              next === 'dark' ? 'dark' : 'light',
            );
          }}
          options={[
            { label: t('themes.light'), value: 'light' },
            { label: t('themes.dark'), value: 'dark' },
            { label: t('themes.system'), value: 'system' },
          ]}
        />
      </section>

      <div style={{ display: 'flex', gap: 12 }}>
        <button type="button">{t('settings.actions.cancel')}</button>
        <button type="button">{t('settings.actions.save')}</button>
      </div>
    </main>
  );
}
