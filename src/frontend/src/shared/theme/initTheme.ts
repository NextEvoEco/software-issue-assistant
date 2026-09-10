export const THEME_STORAGE_KEY = "theme";
export const THEME_MEDIA_QUERY = "(prefers-color-scheme: dark)";

export type ThemeMode = "light" | "dark" | "system";

export function isThemeMode(value: unknown): value is ThemeMode {
  return value === "light" || value === "dark" || value === "system";
}

export function readStoredTheme(): ThemeMode {
  try {
    const stored = window.localStorage.getItem(THEME_STORAGE_KEY);
    if (isThemeMode(stored)) {
      return stored;
    }
  } catch {
    // Privacy mode / blocked storage: fall through to system.
  }
  return "system";
}

export function persistTheme(theme: ThemeMode): void {
  try {
    window.localStorage.setItem(THEME_STORAGE_KEY, theme);
  } catch {
    // Ignore write failures; attribute application still proceeds.
  }
}

export function applyThemeAttribute(theme: ThemeMode): void {
  const root = document.documentElement;
  if (theme === "system") {
    root.removeAttribute("data-theme");
    return;
  }
  root.setAttribute("data-theme", theme);
}

export function readSystemPrefersDark(): boolean {
  try {
    return window.matchMedia(THEME_MEDIA_QUERY).matches;
  } catch {
    return false;
  }
}

/** Pre-React synchronous theme bootstrap. Must not throw. */
export function initTheme(): void {
  applyThemeAttribute(readStoredTheme());
}
