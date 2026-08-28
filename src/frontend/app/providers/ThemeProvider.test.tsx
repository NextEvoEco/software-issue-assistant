import { act, render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it } from 'vitest';

import { setSystemPrefersDark } from '../../test-setup';
import { ThemeProvider } from './ThemeProvider';
import { useTheme } from '@shared/theme/themeContext';

function ThemeProbe() {
  const { preference, resolved, setPreference } = useTheme();
  return (
    <div>
      <output data-testid="preference">{preference}</output>
      <output data-testid="resolved">{resolved}</output>
      <button type="button" onClick={() => setPreference('dark')}>
        dark
      </button>
      <button type="button" onClick={() => setPreference('system')}>
        system
      </button>
    </div>
  );
}

describe('ThemeProvider', () => {
  it('defaults to the system preference', () => {
    render(
      <ThemeProvider>
        <ThemeProbe />
      </ThemeProvider>,
    );

    expect(screen.getByTestId('preference')).toHaveTextContent('system');
    expect(screen.getByTestId('resolved')).toHaveTextContent('light');
  });

  it('applies the resolved theme to the document root', async () => {
    render(
      <ThemeProvider>
        <ThemeProbe />
      </ThemeProvider>,
    );

    await userEvent.click(screen.getByRole('button', { name: 'dark' }));

    expect(screen.getByTestId('resolved')).toHaveTextContent('dark');
    expect(document.documentElement.dataset['theme']).toBe('dark');
  });

  it('follows operating system changes while the preference is system', () => {
    render(
      <ThemeProvider initialPreference="system">
        <ThemeProbe />
      </ThemeProvider>,
    );

    expect(screen.getByTestId('resolved')).toHaveTextContent('light');

    act(() => setSystemPrefersDark(true));

    expect(screen.getByTestId('resolved')).toHaveTextContent('dark');
    expect(document.documentElement.dataset['theme']).toBe('dark');
  });

  it('keeps an explicit choice when the operating system changes', async () => {
    render(
      <ThemeProvider initialPreference="light">
        <ThemeProbe />
      </ThemeProvider>,
    );

    act(() => setSystemPrefersDark(true));

    expect(screen.getByTestId('resolved')).toHaveTextContent('light');

    await userEvent.click(screen.getByRole('button', { name: 'system' }));

    expect(screen.getByTestId('resolved')).toHaveTextContent('dark');
  });

  it('persists the preference across mounts', async () => {
    const { unmount } = render(
      <ThemeProvider>
        <ThemeProbe />
      </ThemeProvider>,
    );
    await userEvent.click(screen.getByRole('button', { name: 'dark' }));
    unmount();

    render(
      <ThemeProvider>
        <ThemeProbe />
      </ThemeProvider>,
    );

    expect(screen.getByTestId('preference')).toHaveTextContent('dark');
  });
});
