import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { beforeEach, describe, expect, it } from 'vitest';
import App from '../../App';
import i18n, { changeAppLanguage } from '../config';

describe('i18n infrastructure', () => {
  beforeEach(async () => {
    await changeAppLanguage('zh-TW');
  });

  it('defaults to zh-TW and renders translated settings title', async () => {
    render(<App />);
    expect(i18n.language).toBe('zh-TW');
    expect(await screen.findByRole('heading', { name: '個人設定' })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: '儲存' })).toBeInTheDocument();
  });

  it('switches UI language via changeLanguage', async () => {
    const user = userEvent.setup();
    render(<App />);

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
