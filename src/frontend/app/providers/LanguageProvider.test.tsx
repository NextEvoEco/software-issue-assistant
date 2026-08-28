import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it } from 'vitest';

import { LOCALE_CODES, type LocaleCode } from '@shared/i18n/locales';

import { LanguageProvider } from './LanguageProvider';
import { useLanguage } from '@shared/i18n/languageContext';

function LanguageProbe() {
  const { locale, direction, available, setLocale } = useLanguage();
  return (
    <div>
      <output data-testid="locale">{locale}</output>
      <output data-testid="direction">{direction}</output>
      <output data-testid="available">{available.length}</output>
      {(['ar', 'ja'] satisfies LocaleCode[]).map((code) => (
        <button key={code} type="button" onClick={() => setLocale(code)}>
          {code}
        </button>
      ))}
    </div>
  );
}

describe('LanguageProvider', () => {
  it('offers the nine supported locales and defaults to English', () => {
    render(
      <LanguageProvider>
        <LanguageProbe />
      </LanguageProvider>,
    );

    expect(LOCALE_CODES).toHaveLength(9);
    expect(screen.getByTestId('available')).toHaveTextContent('9');
    expect(screen.getByTestId('locale')).toHaveTextContent('en');
    expect(document.documentElement.lang).toBe('en');
  });

  it('applies right-to-left direction for Arabic', async () => {
    render(
      <LanguageProvider>
        <LanguageProbe />
      </LanguageProvider>,
    );

    await userEvent.click(screen.getByRole('button', { name: 'ar' }));

    expect(screen.getByTestId('direction')).toHaveTextContent('rtl');
    expect(document.documentElement.dir).toBe('rtl');
    expect(document.documentElement.lang).toBe('ar');
  });

  it('returns to left-to-right for a non-Arabic locale', async () => {
    render(
      <LanguageProvider initialLocale="ar">
        <LanguageProbe />
      </LanguageProvider>,
    );
    expect(document.documentElement.dir).toBe('rtl');

    await userEvent.click(screen.getByRole('button', { name: 'ja' }));

    expect(document.documentElement.dir).toBe('ltr');
    expect(document.documentElement.lang).toBe('ja');
  });

  it('persists the locale across mounts', async () => {
    const { unmount } = render(
      <LanguageProvider>
        <LanguageProbe />
      </LanguageProvider>,
    );
    await userEvent.click(screen.getByRole('button', { name: 'ja' }));
    unmount();

    render(
      <LanguageProvider>
        <LanguageProbe />
      </LanguageProvider>,
    );

    expect(screen.getByTestId('locale')).toHaveTextContent('ja');
  });
});
