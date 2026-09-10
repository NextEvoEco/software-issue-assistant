import fs from "node:fs";
import path from "node:path";
import { createElement } from "react";

import { render, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it } from "vitest";

import { App } from "../app/App";
import { FONT_SRC_CSP } from "../shared/csp";
import { initTheme, THEME_STORAGE_KEY } from "../shared/theme/initTheme";

const frontendRoot = process.cwd();
const indexHtmlPath = path.join(frontendRoot, "index.html");
const mainPath = path.join(frontendRoot, "src/main.tsx");
const viteConfigPath = path.join(frontendRoot, "vite.config.ts");
const tokensPath = path.join(frontendRoot, "src/shared/styles/tokens.css");

function cjkStylesheets() {
  return Array.from(document.head.querySelectorAll('link[rel="stylesheet"]')).filter((node) =>
    (node.getAttribute("href") ?? "").includes("fonts.googleapis.com"),
  );
}

function resetBootstrapDom() {
  window.localStorage.clear();
  document.documentElement.removeAttribute("data-theme");
  document.documentElement.removeAttribute("dir");
  for (const node of cjkStylesheets()) {
    node.remove();
  }
  document.head.querySelector("style[data-bootstrap-tokens]")?.remove();
}

function installTokenCss() {
  const style = document.createElement("style");
  style.setAttribute("data-bootstrap-tokens", "true");
  style.textContent = fs.readFileSync(tokensPath, "utf8");
  document.head.appendChild(style);
}

describe("bootstrap", () => {
  beforeEach(() => {
    resetBootstrapDom();
  });

  afterEach(() => {
    resetBootstrapDom();
  });

  it("loads Token CSS as a blocking stylesheet in head before the React entry script", () => {
    const html = fs.readFileSync(indexHtmlPath, "utf8");
    const tokensLink = html.search(/<link\b[^>]*href="\/src\/shared\/styles\/tokens\.css"/);
    const moduleScript = html.search(/<script\b[^>]*src="\/src\/main\.tsx"/);
    expect(tokensLink).toBeGreaterThan(-1);
    expect(moduleScript).toBeGreaterThan(-1);
    expect(tokensLink).toBeLessThan(moduleScript);
    expect(html).toMatch(/rel="stylesheet"/);
  });

  it("keeps initTheme() before createRoot and Token CSS before component CSS", () => {
    const main = fs.readFileSync(mainPath, "utf8");
    const tokenImport = main.indexOf('import "./shared/styles/tokens.css"');
    const appImport = main.indexOf('import "./app/styles.css"');
    const initCall = main.indexOf("initTheme();");
    const createRootCall = main.indexOf("createRoot(document");
    expect(tokenImport).toBeGreaterThan(-1);
    expect(tokenImport).toBeLessThan(appImport);
    expect(initCall).toBeGreaterThan(-1);
    expect(createRootCall).toBeGreaterThan(-1);
    expect(initCall).toBeLessThan(createRootCall);
  });

  it("disables Vite CSS code splitting so Token CSS is not deferred", () => {
    const config = fs.readFileSync(viteConfigPath, "utf8");
    expect(config).toMatch(/cssCodeSplit:\s*false/);
    expect(config).toContain("FONT_SRC_CSP");
    expect(config).toContain("stylesheets-before-module-scripts");
  });

  it("emits production Token CSS before the module script when dist exists", () => {
    const distHtmlPath = path.join(frontendRoot, "dist/index.html");
    if (!fs.existsSync(distHtmlPath)) {
      return;
    }
    const html = fs.readFileSync(distHtmlPath, "utf8");
    const stylesheet = html.search(/<link\b[^>]*rel="stylesheet"/);
    const moduleScript = html.search(/<script\b[^>]*type="module"/);
    expect(stylesheet).toBeGreaterThan(-1);
    expect(moduleScript).toBeGreaterThan(-1);
    expect(stylesheet).toBeLessThan(moduleScript);
    expect(html).toContain(FONT_SRC_CSP);
    expect(html).not.toMatch(/font-src\s+\*/);
  });

  it("declares CSP font-src without wildcards in index.html", () => {
    const html = fs.readFileSync(indexHtmlPath, "utf8");
    expect(FONT_SRC_CSP).toBe(
      "font-src 'self' https://fonts.googleapis.com https://fonts.gstatic.com",
    );
    expect(FONT_SRC_CSP).not.toMatch(/\*/);
    expect(html).toMatch(
      /http-equiv="Content-Security-Policy"/i,
    );
    expect(html).toContain(FONT_SRC_CSP);
    expect(html).not.toMatch(/font-src\s+\*/);
  });

  it("applies dark tokens before React mount, then dir and CJK inject after LocaleManager", async () => {
    installTokenCss();
    window.localStorage.setItem(THEME_STORAGE_KEY, "dark");
    window.localStorage.setItem("sia.locale", "zh-TW");

    expect(() => initTheme()).not.toThrow();
    expect(document.documentElement.getAttribute("data-theme")).toBe("dark");
    expect(getComputedStyle(document.documentElement).getPropertyValue("--color-bg").trim()).toBe(
      "#161826",
    );
    expect(document.documentElement.getAttribute("dir")).toBeNull();
    expect(cjkStylesheets()).toHaveLength(0);

    expect(() => render(createElement(App))).not.toThrow();

    await waitFor(() => {
      expect(document.documentElement.getAttribute("dir")).toBe("ltr");
      expect(document.head.querySelectorAll('link[href*="Noto+Sans+TC"]')).toHaveLength(1);
    });

    expect(document.documentElement.getAttribute("data-theme")).toBe("dark");
    expect(cjkStylesheets()[0]?.getAttribute("href")).toContain("fonts.googleapis.com");
  });
});
