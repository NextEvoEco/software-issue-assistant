import { act, render, renderHook, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import { type ReactNode } from "react";

import { THEME_MEDIA_QUERY, THEME_STORAGE_KEY } from "../initTheme";
import { ThemeProvider, useTheme } from "../useTheme";

type MediaListener = (event: MediaQueryListEvent) => void;

function mockMatchMedia(initialMatches: boolean) {
  const listeners = new Set<MediaListener>();
  let matches = initialMatches;
  const media = {
    get matches() {
      return matches;
    },
    media: THEME_MEDIA_QUERY,
    addEventListener: vi.fn((event: string, listener: EventListener) => {
      if (event === "change") {
        listeners.add(listener as MediaListener);
      }
    }),
    removeEventListener: vi.fn((event: string, listener: EventListener) => {
      if (event === "change") {
        listeners.delete(listener as MediaListener);
      }
    }),
    addListener: vi.fn(),
    removeListener: vi.fn(),
    dispatchEvent: vi.fn(),
    onchange: null,
    setMatches(next: boolean) {
      matches = next;
      const event = { matches: next } as MediaQueryListEvent;
      listeners.forEach((listener) => listener(event));
    },
  };
  window.matchMedia = vi.fn().mockImplementation(() => media);
  return media;
}

function wrapper({ children }: { children: ReactNode }) {
  return <ThemeProvider>{children}</ThemeProvider>;
}

function ThemeProbe() {
  const { theme, setTheme, systemPrefersDark } = useTheme();
  return (
    <div>
      <span data-testid="theme">{theme}</span>
      <span data-testid="system-prefers-dark">{String(systemPrefersDark)}</span>
      <button type="button" onClick={() => setTheme("light")}>
        Light
      </button>
      <button type="button" onClick={() => setTheme("dark")}>
        Dark
      </button>
      <button type="button" onClick={() => setTheme("system")}>
        System
      </button>
    </div>
  );
}

describe("useTheme", () => {
  afterEach(() => {
    document.documentElement.removeAttribute("data-theme");
    window.localStorage.removeItem(THEME_STORAGE_KEY);
    vi.restoreAllMocks();
  });

  it("applies light to data-theme and localStorage", () => {
    mockMatchMedia(false);
    const { result } = renderHook(() => useTheme(), { wrapper });
    act(() => {
      result.current.setTheme("light");
    });
    expect(document.documentElement).toHaveAttribute("data-theme", "light");
    expect(window.localStorage.getItem(THEME_STORAGE_KEY)).toBe("light");
  });

  it("applies dark to data-theme and localStorage", () => {
    mockMatchMedia(false);
    const { result } = renderHook(() => useTheme(), { wrapper });
    act(() => {
      result.current.setTheme("dark");
    });
    expect(document.documentElement).toHaveAttribute("data-theme", "dark");
    expect(window.localStorage.getItem(THEME_STORAGE_KEY)).toBe("dark");
  });

  it("removes data-theme in system mode and persists system", () => {
    mockMatchMedia(true);
    const { result } = renderHook(() => useTheme(), { wrapper });
    act(() => {
      result.current.setTheme("dark");
    });
    act(() => {
      result.current.setTheme("system");
    });
    expect(document.documentElement).not.toHaveAttribute("data-theme");
    expect(window.localStorage.getItem(THEME_STORAGE_KEY)).toBe("system");
  });

  it("does not throw and still applies the attribute when localStorage setItem throws", () => {
    mockMatchMedia(false);
    const originalSetItem = window.localStorage.setItem.bind(window.localStorage);
    window.localStorage.setItem = () => {
      throw new Error("quota");
    };
    try {
      const { result } = renderHook(() => useTheme(), { wrapper });
      expect(() => {
        act(() => {
          result.current.setTheme("dark");
        });
      }).not.toThrow();
      expect(document.documentElement).toHaveAttribute("data-theme", "dark");
    } finally {
      window.localStorage.setItem = originalSetItem;
    }
  });

  it("subscribes to prefers-color-scheme in system mode without writing data-theme", async () => {
    const media = mockMatchMedia(false);
    render(<ThemeProbe />, { wrapper });
    await userEvent.click(screen.getByRole("button", { name: "System" }));
    expect(document.documentElement).not.toHaveAttribute("data-theme");
    expect(screen.getByTestId("system-prefers-dark")).toHaveTextContent("false");

    act(() => {
      media.setMatches(true);
    });
    expect(document.documentElement).not.toHaveAttribute("data-theme");
    expect(screen.getByTestId("system-prefers-dark")).toHaveTextContent("true");
    expect(media.addEventListener).toHaveBeenCalledWith("change", expect.any(Function));
  });
});
