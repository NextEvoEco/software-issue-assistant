import '@testing-library/jest-dom/vitest';

import { cleanup } from '@testing-library/react';
import { afterEach, beforeEach, vi } from 'vitest';

type MediaQueryListener = (event: MediaQueryListEvent) => void;

const listeners = new Set<MediaQueryListener>();
let systemPrefersDark = false;

/** Lets a test drive the operating-system theme, which jsdom does not implement. */
export function setSystemPrefersDark(value: boolean): void {
  systemPrefersDark = value;
  const event = { matches: value, media: '(prefers-color-scheme: dark)' } as MediaQueryListEvent;
  listeners.forEach((listener) => listener(event));
}

beforeEach(() => {
  systemPrefersDark = false;
  listeners.clear();
  window.localStorage.clear();
  document.documentElement.removeAttribute('data-theme');
  document.documentElement.removeAttribute('dir');

  vi.stubGlobal(
    'matchMedia',
    vi.fn((query: string) => ({
      media: query,
      get matches() {
        return query.includes('dark') && systemPrefersDark;
      },
      addEventListener: (_: string, listener: MediaQueryListener) => listeners.add(listener),
      removeEventListener: (_: string, listener: MediaQueryListener) => listeners.delete(listener),
      addListener: (listener: MediaQueryListener) => listeners.add(listener),
      removeListener: (listener: MediaQueryListener) => listeners.delete(listener),
      onchange: null,
      dispatchEvent: () => false,
    })),
  );
});

afterEach(() => {
  cleanup();
  vi.unstubAllGlobals();
});
