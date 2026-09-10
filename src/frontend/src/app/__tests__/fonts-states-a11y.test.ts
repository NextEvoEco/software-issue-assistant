import fs from "node:fs";
import path from "node:path";

import { describe, expect, it } from "vitest";

import { LOCALE_CDN_URLS, loadCJKFont } from "../../shared/fonts/FontLoader";

const frontendRoot = process.cwd();
const stylesPath = path.join(frontendRoot, "src/app/styles.css");
const tokensPath = path.join(frontendRoot, "src/shared/styles/tokens.css");
const cspPath = path.join(frontendRoot, "src/shared/csp.ts");

function stripComments(css: string) {
  return css.replace(/\/\*[\s\S]*?\*\//g, "");
}

describe("fonts, component states, and a11y CSS", () => {
  const styles = stripComments(fs.readFileSync(stylesPath, "utf8"));
  const tokens = fs.readFileSync(tokensPath, "utf8");
  const csp = fs.readFileSync(cspPath, "utf8");

  it("keeps DM Sans self-hosted and does not request Google Fonts for Latin", () => {
    expect(tokens).toMatch(/@font-face\s*\{/);
    expect(tokens).toMatch(/--font-sans:[^;]*DM Sans/);
    expect(tokens).not.toMatch(/fonts\.googleapis\.com|fonts\.gstatic\.com/i);
    expect(tokens).not.toMatch(/family=DM\+Sans|family=DM Sans/);
    expect(styles).toMatch(/font-family:\s*var\(--font-sans\),\s*"Noto Sans Arabic"/);
  });

  it("maps CJK locales to one Noto Sans CDN URL each and leaves ar without a CDN", () => {
    expect(LOCALE_CDN_URLS.en).toBeNull();
    expect(LOCALE_CDN_URLS.es).toBeNull();
    expect(LOCALE_CDN_URLS.fr).toBeNull();
    expect(LOCALE_CDN_URLS.ru).toBeNull();
    expect(LOCALE_CDN_URLS.ar).toBeNull();
    expect(LOCALE_CDN_URLS["zh-TW"]).toContain("Noto+Sans+TC");
    expect(LOCALE_CDN_URLS["zh-CN"]).toContain("Noto+Sans+SC");
    expect(LOCALE_CDN_URLS.ja).toContain("Noto+Sans+JP");
    expect(LOCALE_CDN_URLS.ko).toContain("Noto+Sans+KR");

    loadCJKFont("ar");
    loadCJKFont("en");
    expect(
      Array.from(document.head.querySelectorAll('link[rel="stylesheet"]')).filter((node) =>
        (node.getAttribute("href") ?? "").includes("fonts.googleapis.com"),
      ),
    ).toHaveLength(0);
  });

  it("allows Google Fonts CJK hosts in CSP font-src", () => {
    expect(csp).toMatch(/font-src 'self' https:\/\/fonts\.googleapis\.com https:\/\/fonts\.gstatic\.com/);
  });

  it("uses a 2px primary outline for :focus-visible instead of outline:0", () => {
    expect(styles).toMatch(/:focus-visible\s*\{[^}]*outline:\s*2px\s+solid\s+var\(--color-primary\)/);
    expect(styles).toMatch(/:focus-visible\s*\{[^}]*outline-offset:\s*2px/);
    expect(styles).not.toMatch(/outline\s*:\s*(0|none)\b/);
    expect(styles).not.toMatch(/box-shadow:\s*var\(--focus-ring\)/);
  });

  it("defines tokenized hover, active, disabled, spinner, skeleton, and field-error states", () => {
    expect(styles).toMatch(/\.primary-button:hover:not\(:disabled\)[\s\S]*background:\s*var\(--color-primary-strong\)/);
    expect(styles).toMatch(/\.primary-button:active:not\(:disabled\)/);
    expect(styles).toMatch(/cursor:\s*not-allowed/);
    expect(styles).toMatch(/opacity:\s*0\.48/);
    expect(styles).toMatch(/\.nav-item:hover:not\(\.active\)[\s\S]*background:\s*var\(--color-border\)/);
    expect(styles).toMatch(/\.spinner\s*\{[\s\S]*width:\s*14px/);
    expect(styles).toMatch(/\.spinner\s*\{[\s\S]*height:\s*14px/);
    expect(styles).toMatch(/\.spinner\s*\{[\s\S]*border:\s*2px\s+solid\s+var\(--color-on-primary\)/);
    expect(styles).toMatch(/\.skeleton\s*\{[\s\S]*var\(--color-border\)/);
    expect(styles).toMatch(/\.skeleton\s*\{[\s\S]*var\(--color-surface\)/);
    expect(styles).toMatch(/input\.field-error[\s\S]*border-color:\s*var\(--color-danger\)/);
    expect(styles).toMatch(/\.helper\.err[\s\S]*color:\s*var\(--color-danger\)/);
    expect(styles).toMatch(/\.callout\.error[\s\S]*var\(--color-danger\)/);
    expect(styles).toMatch(/\.callout\.success[\s\S]*var\(--color-success\)/);
    expect(styles).toMatch(/\.callout\.warn[\s\S]*var\(--color-warning\)/);
    expect(styles).not.toMatch(/#[0-9a-fA-F]{3,8}\b/);
    expect(styles).not.toMatch(/rgba?\(/);
  });
});
