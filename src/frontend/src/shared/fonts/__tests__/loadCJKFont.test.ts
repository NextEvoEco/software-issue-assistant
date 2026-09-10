import { afterEach, describe, expect, it } from "vitest";

import { LOCALE_CDN_URLS, loadCJKFont } from "../FontLoader";

function cjkStylesheets(): HTMLLinkElement[] {
  return Array.from(document.head.querySelectorAll('link[rel="stylesheet"]')).filter((node) =>
    (node.getAttribute("href") ?? "").includes("fonts.googleapis.com"),
  );
}

function removeInjectedStylesheets() {
  for (const node of cjkStylesheets()) {
    node.remove();
  }
}

describe("loadCJKFont", () => {
  afterEach(() => {
    removeInjectedStylesheets();
  });

  it("injects one Noto Sans TC link when zh-TW is requested twice", () => {
    loadCJKFont("zh-TW");
    loadCJKFont("zh-TW");

    const href = LOCALE_CDN_URLS["zh-TW"];
    const matches = cjkStylesheets().filter((node) => node.getAttribute("href") === href);
    expect(href).toContain("fonts.googleapis.com");
    expect(href).toContain("Noto+Sans+TC");
    expect(href).toContain("display=swap");
    expect(matches).toHaveLength(1);
  });

  it("injects a Noto Sans JP link for ja", () => {
    loadCJKFont("ja");

    const href = LOCALE_CDN_URLS.ja;
    const matches = cjkStylesheets().filter((node) => node.getAttribute("href") === href);
    expect(href).toContain("Noto+Sans+JP");
    expect(matches).toHaveLength(1);
    expect(matches[0]?.getAttribute("href")).toContain("fonts.googleapis.com");
  });

  it("injects independent SC and KR links for zh-CN and ko", () => {
    loadCJKFont("zh-CN");
    loadCJKFont("ko");

    expect(cjkStylesheets().map((node) => node.getAttribute("href"))).toEqual([
      LOCALE_CDN_URLS["zh-CN"],
      LOCALE_CDN_URLS.ko,
    ]);
    expect(LOCALE_CDN_URLS["zh-CN"]).toContain("Noto+Sans+SC");
    expect(LOCALE_CDN_URLS.ko).toContain("Noto+Sans+KR");
  });

  it("does not inject a link for non-CJK locales", () => {
    loadCJKFont("en");
    loadCJKFont("es");
    loadCJKFont("fr");
    loadCJKFont("ru");
    loadCJKFont("ar");

    expect(cjkStylesheets()).toHaveLength(0);
  });

  it("keeps every injected href on fonts.googleapis.com", () => {
    for (const locale of ["zh-TW", "zh-CN", "ja", "ko"] as const) {
      loadCJKFont(locale);
    }

    const hrefs = cjkStylesheets().map((node) => node.getAttribute("href") ?? "");
    expect(hrefs).toHaveLength(4);
    expect(hrefs.every((href) => href.includes("fonts.googleapis.com"))).toBe(true);
  });
});
