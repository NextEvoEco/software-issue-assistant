import { useCallback, useEffect, useMemo, useState, type ReactNode } from 'react';

import {
  DARK_SCHEME_QUERY,
  DEFAULT_THEME_PREFERENCE,
  isThemePreference,
  resolveTheme,
  type ThemePreference,
} from '@shared/theme/theme';

import { ThemeContext, type ThemeContextValue } from '@shared/theme/themeContext';

const STORAGE_KEY = 'sia.theme-preference';

function readStoredPreference(): ThemePreference {
  const stored = globalThis.localStorage?.getItem(STORAGE_KEY);
  return isThemePreference(stored) ? stored : DEFAULT_THEME_PREFERENCE;
}

function prefersDark(): boolean {
  return globalThis.matchMedia?.(DARK_SCHEME_QUERY).matches ?? false;
}

export interface ThemeProviderProps {
  children: ReactNode;
  initialPreference?: ThemePreference;
}

export function ThemeProvider({ children, initialPreference }: ThemeProviderProps) {
  const [preference, setPreferenceState] = useState<ThemePreference>(
    () => initialPreference ?? readStoredPreference(),
  );
  const [systemPrefersDark, setSystemPrefersDark] = useState<boolean>(prefersDark);

  // `system` has to keep tracking the OS after mount, not just read it once.
  useEffect(() => {
    const query = globalThis.matchMedia?.(DARK_SCHEME_QUERY);
    if (!query) {
      return;
    }
    const onChange = (event: MediaQueryListEvent) => setSystemPrefersDark(event.matches);
    query.addEventListener('change', onChange);
    return () => query.removeEventListener('change', onChange);
  }, []);

  const resolved = resolveTheme(preference, systemPrefersDark);

  useEffect(() => {
    document.documentElement.dataset['theme'] = resolved;
  }, [resolved]);

  const setPreference = useCallback((next: ThemePreference) => {
    setPreferenceState(next);
    globalThis.localStorage?.setItem(STORAGE_KEY, next);
  }, []);

  const value = useMemo<ThemeContextValue>(
    () => ({ preference, resolved, setPreference }),
    [preference, resolved, setPreference],
  );

  return <ThemeContext value={value}>{children}</ThemeContext>;
}
