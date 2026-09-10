import { afterEach, describe, expect, it } from "vitest";

import { THEME_STORAGE_KEY, applyThemeAttribute, initTheme } from "../initTheme";

function resetThemeDom() {
  document.documentElement.removeAttribute("data-theme");
  window.localStorage.removeItem(THEME_STORAGE_KEY);
}

describe("initTheme", () => {
  afterEach(() => {
    resetThemeDom();
  });

  it("sets data-theme=light when localStorage theme is light", () => {
    window.localStorage.setItem(THEME_STORAGE_KEY, "light");
    expect(() => initTheme()).not.toThrow();
    expect(document.documentElement).toHaveAttribute("data-theme", "light");
    expect(document.body.getAttribute("data-theme")).toBeNull();
  });

  it("sets data-theme=dark when localStorage theme is dark", () => {
    window.localStorage.setItem(THEME_STORAGE_KEY, "dark");
    initTheme();
    expect(document.documentElement).toHaveAttribute("data-theme", "dark");
  });

  it("removes data-theme when localStorage theme is system", () => {
    document.documentElement.setAttribute("data-theme", "dark");
    window.localStorage.setItem(THEME_STORAGE_KEY, "system");
    initTheme();
    expect(document.documentElement).not.toHaveAttribute("data-theme");
  });

  it("defaults to system (no data-theme) when storage is missing or invalid", () => {
    initTheme();
    expect(document.documentElement).not.toHaveAttribute("data-theme");

    window.localStorage.setItem(THEME_STORAGE_KEY, "sepia");
    applyThemeAttribute("dark");
    initTheme();
    expect(document.documentElement).not.toHaveAttribute("data-theme");
  });

  it("defaults to system and does not throw when localStorage getItem throws", () => {
    document.documentElement.setAttribute("data-theme", "light");
    const original = window.localStorage.getItem.bind(window.localStorage);
    window.localStorage.getItem = () => {
      throw new Error("blocked");
    };
    try {
      expect(() => initTheme()).not.toThrow();
      expect(document.documentElement).not.toHaveAttribute("data-theme");
    } finally {
      window.localStorage.getItem = original;
    }
  });
});
