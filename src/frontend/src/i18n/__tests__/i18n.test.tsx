import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { beforeEach, describe, expect, it } from 'vitest';
import { SegmentedControl } from '../../components/SegmentedControl';
import { useTranslation } from '../../hooks/useTranslation';
import type { AppLocale } from '../config';
import i18n, { changeAppLanguage, SUPPORTED_LOCALES } from '../config';

const localeLabels: Record<AppLocale, string> = {
  'zh-TW': '繁體中文',
  'zh-CN': '简体中文',
  en: 'English',
  ja: '日本語',
  ko: '한국어',
};

function I18nPreview() {
  const { t, currentLocale, changeLanguage } = useTranslation();
  return (
    <main>
      <h1>{t('settings.title')}</h1>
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
      <button type="button">{t('settings.actions.save')}</button>
    </main>
  );
}

describe('i18n infrastructure', () => {
  beforeEach(async () => {
    await changeAppLanguage('zh-TW');
  });

  it('defaults to zh-TW and renders translated settings title', async () => {
    render(<I18nPreview />);
    expect(i18n.language).toBe('zh-TW');
    expect(await screen.findByRole('heading', { name: '個人設定' })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: '儲存' })).toBeInTheDocument();
  });

  it('switches UI language via changeLanguage', async () => {
    const user = userEvent.setup();
    render(<I18nPreview />);

    await user.click(screen.getByRole('radio', { name: 'English' }));
    await waitFor(() => {
      expect(i18n.language).toBe('en');
    });
    expect(await screen.findByRole('heading', { name: 'Personal Settings' })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Save' })).toBeInTheDocument();
  });

  it('loads all five locale resources', () => {
    for (const locale of ['zh-TW', 'zh-CN', 'en', 'ja', 'ko'] as const) {
      expect(i18n.hasResourceBundle(locale, 'translation')).toBe(true);
    }
  });
});
