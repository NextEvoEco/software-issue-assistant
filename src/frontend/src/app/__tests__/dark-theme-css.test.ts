import fs from "node:fs";
import path from "node:path";

import { afterEach, describe, expect, it } from "vitest";

const frontendRoot = process.cwd();
const srcRoot = path.join(frontendRoot, "src");
const stylesPath = path.join(frontendRoot, "src/app/styles.css");
const tokensPath = path.join(frontendRoot, "src/shared/styles/tokens.css");
const initThemePath = path.join(frontendRoot, "src/shared/theme/initTheme.ts");

const COLOR_LITERAL = /#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(/;
const LIGHT_HARDCODE = /\b(background|color|border(?:-(?:top|right|bottom|left|inline|block))?)\s*:\s*(?:white|#fff(?:fff)?|#333|#111|#f9fafb|#f4f1ec)\b/i;

function stripComments(css: string) {
  return css.replace(/\/\*[\s\S]*?\*\//g, "");
}

function walkSource(dir: string, acc: string[] = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      if (entry.name === "__tests__" || entry.name === "node_modules") {
        continue;
      }
      walkSource(full, acc);
    } else if (/\.(tsx|ts|css)$/.test(entry.name) && !entry.name.endsWith(".test.ts") && !entry.name.endsWith(".test.tsx")) {
      acc.push(full);
    }
  }
  return acc;
}

function injectThemeCss() {
  const style = document.createElement("style");
  style.dataset.themeFixture = "true";
  style.textContent = `${fs.readFileSync(tokensPath, "utf8")}\n${fs.readFileSync(stylesPath, "utf8")}`;
  document.head.appendChild(style);
  return style;
}

function tokenOnRoot(name: string) {
  return getComputedStyle(document.documentElement).getPropertyValue(name).trim();
}

function ruleUsesToken(css: string, selector: string, property: string, token: string) {
  const hit = css.split("}").some((block) => {
    const brace = block.lastIndexOf("{");
    if (brace === -1) {
      return false;
    }
    const selectors = block
      .slice(0, brace)
      .replace(/@media[^{]+\{/g, "")
      .split(",")
      .map((part) => part.trim());
    const body = block.slice(brace + 1);
    return selectors.includes(selector) && new RegExp(`${property}\\s*:\\s*var\\(${token}\\)`).test(body);
  });
  expect(hit, `${selector} ${property} -> ${token}`).toBe(true);
}

describe("dark theme component CSS", () => {
  const styles = fs.readFileSync(stylesPath, "utf8");
  const tokens = fs.readFileSync(tokensPath, "utf8");
  const strippedStyles = stripComments(styles);
  const initTheme = fs.readFileSync(initThemePath, "utf8");

  afterEach(() => {
    document.documentElement.removeAttribute("data-theme");
    document.body.replaceChildren();
    for (const node of Array.from(document.head.querySelectorAll("style[data-theme-fixture]"))) {
      node.remove();
    }
  });

  it("keeps component CSS on tokens only (no stray light literals)", () => {
    expect(strippedStyles).not.toMatch(COLOR_LITERAL);
    expect(strippedStyles).not.toMatch(LIGHT_HARDCODE);
    expect(strippedStyles).toMatch(/var\(--color-bg\)/);
    expect(strippedStyles).toMatch(/var\(--color-primary\)/);
    expect(strippedStyles).toMatch(/:root\[data-theme="dark"\]\s*\{\s*color-scheme:\s*dark/);
  });

  it("does not hard-code colors in feature TSX/CSS outside the token file", () => {
    const files = walkSource(srcRoot);
    const offenders: string[] = [];
    for (const file of files) {
      const rel = path.relative(srcRoot, file).split(path.sep).join("/");
      if (rel === "shared/styles/tokens.css") {
        continue;
      }
      const source = stripComments(fs.readFileSync(file, "utf8")).replace(/\/\/[^\n]*/g, "");
      if (COLOR_LITERAL.test(source) || LIGHT_HARDCODE.test(source)) {
        offenders.push(rel);
      }
    }
    expect(offenders).toEqual([]);
  });

  it("applies Nocturne tokens to html and maps chrome classes onto those tokens", () => {
    injectThemeCss();
    const root = document.documentElement;
    root.setAttribute("data-theme", "dark");

    expect(tokenOnRoot("--color-bg")).toBe("#161826");
    expect(tokenOnRoot("--color-nav")).toBe("#1d2035");
    expect(tokenOnRoot("--color-surface")).toBe("#232532");
    expect(tokenOnRoot("--color-card")).toBe("#232532");
    expect(tokenOnRoot("--color-text")).toBe("#e9e9ed");
    expect(tokenOnRoot("--color-heading")).toBe("#f3f5fe");
    expect(tokenOnRoot("--color-muted")).toBe("#9397ab");
    expect(tokenOnRoot("--color-primary")).toBe("#9184d9");
    expect(tokenOnRoot("--color-primary-strong")).toBe("#b5abfc");
    expect(tokenOnRoot("--color-danger")).toBe("#f87171");
    expect(tokenOnRoot("--color-success")).toBe("#4ade80");
    expect(getComputedStyle(root).colorScheme).toBe("dark");

    ruleUsesToken(strippedStyles, ".app-shell", "background", "--color-bg");
    ruleUsesToken(strippedStyles, ".side-nav", "background", "--color-nav");
    ruleUsesToken(strippedStyles, ".brand", "background", "--color-primary");
    ruleUsesToken(strippedStyles, ".brand", "color", "--color-on-primary");
    ruleUsesToken(strippedStyles, ".panel", "background", "--color-surface");
    ruleUsesToken(strippedStyles, ".topbar h1", "color", "--color-heading");
    ruleUsesToken(strippedStyles, ".muted", "color", "--color-muted");
    ruleUsesToken(strippedStyles, ".primary-button", "background", "--color-primary");
    expect(strippedStyles).toMatch(/\.auth-card button:not\(\.primary-button\)/);
    expect(strippedStyles).toMatch(/\.dialog button:not\(\.primary-button\)/);
    ruleUsesToken(strippedStyles, "body", "background", "--color-bg");
    ruleUsesToken(strippedStyles, "body", "color", "--color-text");
  });

  it("switches light and dark immediately via data-theme without changing spacing tokens", () => {
    injectThemeCss();
    const host = document.createElement("div");
    host.innerHTML = `<div class="app-shell"><main class="workspace"><h1 class="topbar">Title</h1><section class="panel"></section></main></div>`;
    document.body.appendChild(host);
    const heading = host.querySelector("h1")!;
    const root = document.documentElement;

    root.setAttribute("data-theme", "light");
    const lightFont = getComputedStyle(heading).fontFamily;
    const lightSpace = tokenOnRoot("--space-6");
    expect(tokenOnRoot("--color-bg")).toBe("#f4f1ec");
    expect(tokenOnRoot("--color-primary")).toBe("#4a6fa5");

    root.setAttribute("data-theme", "dark");
    expect(tokenOnRoot("--color-bg")).toBe("#161826");
    expect(tokenOnRoot("--color-primary")).toBe("#9184d9");
    expect(tokenOnRoot("--space-6")).toBe(lightSpace);
    expect(getComputedStyle(heading).fontFamily).toBe(lightFont);
    expect(host.querySelectorAll(".panel")).toHaveLength(1);

    root.setAttribute("data-theme", "light");
    expect(tokenOnRoot("--color-bg")).toBe("#f4f1ec");
    expect(tokenOnRoot("--color-primary")).toBe("#4a6fa5");
    expect(getComputedStyle(heading).fontFamily).toBe(lightFont);
  });

  it("does not rewrite component styles in JS; dark tokens live only in the token sheet", () => {
    expect(initTheme).toMatch(/setAttribute\("data-theme"/);
    expect(initTheme).toMatch(/removeAttribute\("data-theme"\)/);
    expect(initTheme).not.toMatch(/\.style\./);
    expect(tokens).toMatch(/:root\[data-theme="dark"\]/);
    expect(tokens).toMatch(/--color-bg:\s*#161826/);
    expect(tokens).toMatch(/--color-primary:\s*#9184d9/);
    expect(strippedStyles).not.toMatch(/:root\[data-theme="dark"\][^{]*\{[^}]*--color-/);
  });
});
