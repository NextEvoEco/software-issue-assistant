import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import { loadCJKFont } from "../../fonts/FontLoader";
import { LocaleManager, LOCALE_STYLE_MAP } from "../LocaleManager";

vi.mock("../../fonts/FontLoader", () => ({
  loadCJKFont: vi.fn(),
}));

const loadCJKFontMock = vi.mocked(loadCJKFont);

describe("LocaleManager", () => {
  beforeEach(() => {
    loadCJKFontMock.mockReset();
    document.documentElement.removeAttribute("dir");
  });

  afterEach(() => {
    document.documentElement.removeAttribute("dir");
  });

  it("maps all nine locales to dir and CJK need", () => {
    expect(LOCALE_STYLE_MAP.ar).toEqual({ dir: "rtl", needsCJK: false });
    expect(LOCALE_STYLE_MAP["zh-TW"]).toEqual({ dir: "ltr", needsCJK: true, cjkScript: "TC" });
    expect(LOCALE_STYLE_MAP["zh-CN"]).toEqual({ dir: "ltr", needsCJK: true, cjkScript: "SC" });
    expect(LOCALE_STYLE_MAP.ja).toEqual({ dir: "ltr", needsCJK: true, cjkScript: "JP" });
    expect(LOCALE_STYLE_MAP.ko).toEqual({ dir: "ltr", needsCJK: true, cjkScript: "KR" });
    expect(LOCALE_STYLE_MAP.en).toEqual({ dir: "ltr", needsCJK: false });
    expect(LOCALE_STYLE_MAP.es).toEqual({ dir: "ltr", needsCJK: false });
    expect(LOCALE_STYLE_MAP.fr).toEqual({ dir: "ltr", needsCJK: false });
    expect(LOCALE_STYLE_MAP.ru).toEqual({ dir: "ltr", needsCJK: false });
  });

  it("sets dir=rtl for ar and does not notify FontLoader", () => {
    LocaleManager.init("ar");
    expect(document.documentElement.getAttribute("dir")).toBe("rtl");
    expect(loadCJKFontMock).not.toHaveBeenCalled();
  });

  it("sets dir=ltr and notifies FontLoader for each CJK locale", () => {
    LocaleManager.init("zh-TW");
    expect(document.documentElement.getAttribute("dir")).toBe("ltr");
    expect(loadCJKFontMock).toHaveBeenCalledWith("zh-TW");

    loadCJKFontMock.mockClear();
    LocaleManager.init("zh-CN");
    expect(document.documentElement.getAttribute("dir")).toBe("ltr");
    expect(loadCJKFontMock).toHaveBeenCalledWith("zh-CN");

    loadCJKFontMock.mockClear();
    LocaleManager.init("ja");
    expect(document.documentElement.getAttribute("dir")).toBe("ltr");
    expect(loadCJKFontMock).toHaveBeenCalledWith("ja");

    loadCJKFontMock.mockClear();
    LocaleManager.init("ko");
    expect(document.documentElement.getAttribute("dir")).toBe("ltr");
    expect(loadCJKFontMock).toHaveBeenCalledWith("ko");
  });

  it("sets dir=ltr for en/es/fr/ru and does not notify FontLoader", () => {
    for (const locale of ["en", "es", "fr", "ru"] as const) {
      loadCJKFontMock.mockClear();
      LocaleManager.init(locale);
      expect(document.documentElement.getAttribute("dir")).toBe("ltr");
      expect(loadCJKFontMock).not.toHaveBeenCalled();
    }
  });

  it("resolves existing app locale ids onto the style map", () => {
    LocaleManager.init("en-US");
    expect(document.documentElement.getAttribute("dir")).toBe("ltr");
    expect(loadCJKFontMock).not.toHaveBeenCalled();

    LocaleManager.init("ja-JP");
    expect(document.documentElement.getAttribute("dir")).toBe("ltr");
    expect(loadCJKFontMock).toHaveBeenCalledWith("ja");
  });

  it("defaults unknown locales to ltr without CJK inject", () => {
    LocaleManager.init("de");
    expect(document.documentElement.getAttribute("dir")).toBe("ltr");
    expect(loadCJKFontMock).not.toHaveBeenCalled();
  });
});
