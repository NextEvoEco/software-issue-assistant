import fs from "node:fs";
import path from "node:path";

import { describe, expect, it } from "vitest";

const frontendRoot = process.cwd();
const tokensPath = path.join(frontendRoot, "src/shared/styles/tokens.css");
const repoRoot = path.resolve(frontendRoot, "../..");
const fontsDir = path.join(frontendRoot, "src/assets/fonts");
const mainPath = path.join(frontendRoot, "src/main.tsx");
const lightDesignPath = path.join(repoRoot, "docs/design/components.html");
const darkDesignPath = path.join(repoRoot, "docs/design/dark/_dark.css");

const COLOR_TOKENS = [
  "--color-bg",
  "--color-nav",
  "--color-surface",
  "--color-card",
  "--color-border",
  "--color-border-strong",
  "--color-text",
  "--color-heading",
  "--color-muted",
  "--color-muted-2",
  "--color-primary",
  "--color-primary-strong",
  "--color-primary-soft",
  "--color-success",
  "--color-success-soft",
  "--color-danger",
  "--color-danger-soft",
  "--color-warning",
  "--color-warning-soft",
] as const;

const SPACE_TOKENS = [
  "--space-1",
  "--space-2",
  "--space-3",
  "--space-4",
  "--space-5",
  "--space-6",
  "--space-8",
] as const;

const RADIUS_TOKENS = ["--radius-sm", "--radius-md", "--radius-lg"] as const;

function stripComments(css: string) {
  return css.replace(/\/\*[\s\S]*?\*\//g, "");
}

function extractBraceBlock(source: string, openIndex: number) {
  const start = source.indexOf("{", openIndex);
  if (start === -1) {
    return null;
  }
  let depth = 0;
  for (let i = start; i < source.length; i += 1) {
    if (source[i] === "{") {
      depth += 1;
    } else if (source[i] === "}") {
      depth -= 1;
      if (depth === 0) {
        return source.slice(start + 1, i);
      }
    }
  }
  return null;
}

function parseCustomProperties(block: string) {
  const props: Record<string, string> = {};
  const matches = block.matchAll(/(--[a-z0-9-]+)\s*:\s*([^;]+);/gi);
  for (const match of matches) {
    props[match[1]] = normalizeValue(match[2]);
  }
  return props;
}

function normalizeValue(value: string) {
  return value
    .replace(/\/\*[\s\S]*?\*\//g, "")
    .replace(/\s+/g, " ")
    .replace(/,\s*/g, ",")
    .trim()
    .replace(/rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)(?:\s*,\s*([\d.]+))?\s*\)/gi, (_, r, g, b, a) =>
      a === undefined ? `rgb(${r},${g},${b})` : `rgba(${r},${g},${b},${a})`,
    )
    .toLowerCase();
}

function firstRootBlock(css: string, predicate: (selector: string) => boolean) {
  const source = stripComments(css);
  const re = /:root(?:\[[^\]]+\])?(?::[^\s{]+)?/g;
  let match: RegExpExecArray | null;
  while ((match = re.exec(source))) {
    const selector = match[0];
    const nextNonSpace = source.slice(match.index + selector.length).match(/^\s*/)?.[0].length ?? 0;
    const braceAt = match.index + selector.length + nextNonSpace;
    if (source[braceAt] !== "{") {
      continue;
    }
    if (predicate(selector.trim())) {
      const body = extractBraceBlock(source, braceAt);
      return body ? parseCustomProperties(body) : {};
    }
  }
  return {};
}

function systemDarkBlock(css: string) {
  const source = stripComments(css);
  const mediaIndex = source.search(/@media\s*\(\s*prefers-color-scheme\s*:\s*dark\s*\)/);
  expect(mediaIndex).toBeGreaterThan(-1);
  const mediaBody = extractBraceBlock(source, mediaIndex);
  expect(mediaBody).toBeTruthy();
  const inner = mediaBody as string;
  expect(inner).toMatch(/:root:not\(\[data-theme=["']light["']\]\)/);
  const notIndex = inner.search(/:root:not\(\[data-theme=["']light["']\]\)/);
  const body = extractBraceBlock(inner, notIndex);
  expect(body).toBeTruthy();
  return parseCustomProperties(body as string);
}

function parseDesignLight(html: string) {
  const match = html.match(/:root\{([^}]+)\}/);
  expect(match).toBeTruthy();
  const body = (match?.[1] ?? "").trim();
  return parseCustomProperties(body.endsWith(";") ? body : `${body};`);
}

function parseDesignDark(css: string) {
  const source = stripComments(css);
  const rootIndex = source.search(/:root\s*\{/);
  expect(rootIndex).toBeGreaterThan(-1);
  const body = extractBraceBlock(source, rootIndex);
  expect(body).toBeTruthy();
  return parseCustomProperties(body as string);
}

describe("token completeness", () => {
  const tokensCss = fs.readFileSync(tokensPath, "utf8");
  const lightDesign = parseDesignLight(fs.readFileSync(lightDesignPath, "utf8"));
  const darkDesign = parseDesignDark(fs.readFileSync(darkDesignPath, "utf8"));
  const light = firstRootBlock(tokensCss, (selector) => selector === ":root");
  const dark = firstRootBlock(tokensCss, (selector) => selector === ':root[data-theme="dark"]');

  it("defines all 19 light --color-* tokens from docs/design/components.html", () => {
    expect(COLOR_TOKENS).toHaveLength(19);
    for (const name of COLOR_TOKENS) {
      expect(light[name], name).toBe(lightDesign[name]);
    }
  });

  it("defines spacing, radius, and --font-sans on :root only", () => {
    for (const name of SPACE_TOKENS) {
      expect(light[name], name).toBe(lightDesign[name]);
    }
    for (const name of RADIUS_TOKENS) {
      expect(light[name], name).toBe(lightDesign[name]);
    }
    expect(light["--font-sans"]).toBe(lightDesign["--font-sans"]);
    expect(light["--focus-ring"]).toBe(lightDesign["--focus-ring"]);
    for (const name of [...SPACE_TOKENS, ...RADIUS_TOKENS, "--font-sans"]) {
      expect(dark[name], `${name} must not be redeclared in dark`).toBeUndefined();
    }
  });

  it("overrides all 19 dark --color-* tokens from docs/design/dark/_dark.css", () => {
    for (const name of COLOR_TOKENS) {
      expect(dark[name], name).toBe(darkDesign[name]);
    }
    expect(dark["--color-bg"]).toBe("#161826");
    expect(dark["--color-primary"]).toBe("#9184d9");
    expect(dark["--focus-ring"]).toBe(darkDesign["--focus-ring"]);
  });

  it("bundles DM Sans from same-origin woff2 files, not Google Fonts CDN", () => {
    expect(tokensCss).toMatch(/@font-face\s*\{/);
    expect(tokensCss).not.toMatch(/fonts\.googleapis\.com|fonts\.gstatic\.com/i);
    const srcUrls = [...tokensCss.matchAll(/src:\s*url\(([^)]+)\)/g)].map((match) => match[1].replace(/['"]/g, ""));
    expect(srcUrls.length).toBeGreaterThan(0);
    for (const url of srcUrls) {
      expect(url.startsWith("http"), url).toBe(false);
      expect(url).toMatch(/DM-Sans-.*\.woff2/);
    }
    const fontFiles = [
      "DM-Sans-latin-wght-normal.woff2",
      "DM-Sans-latin-ext-wght-normal.woff2",
      "DM-Sans-latin-wght-italic.woff2",
      "DM-Sans-latin-ext-wght-italic.woff2",
    ];
    for (const file of fontFiles) {
      const full = path.join(fontsDir, file);
      expect(fs.existsSync(full), file).toBe(true);
      expect(fs.statSync(full).size).toBeGreaterThan(1000);
    }
  });

  it("imports token CSS before component CSS in the Vite entry", () => {
    const main = fs.readFileSync(mainPath, "utf8");
    const tokenImport = main.indexOf('import "./shared/styles/tokens.css"');
    const appImport = main.indexOf('import "./app/styles.css"');
    expect(tokenImport).toBeGreaterThan(-1);
    expect(appImport).toBeGreaterThan(-1);
    expect(tokenImport).toBeLessThan(appImport);
  });

  it("exposes light and dark tokens through getComputedStyle", () => {
    const style = document.createElement("style");
    style.textContent = tokensCss;
    document.head.appendChild(style);
    const root = document.documentElement;
    const previousTheme = root.getAttribute("data-theme");
    try {
      root.removeAttribute("data-theme");
      expect(getComputedStyle(root).getPropertyValue("--color-bg").trim()).toBe("#f4f1ec");
      expect(getComputedStyle(root).getPropertyValue("--color-primary").trim()).toBe("#4a6fa5");
      root.setAttribute("data-theme", "dark");
      expect(getComputedStyle(root).getPropertyValue("--color-bg").trim()).toBe("#161826");
      expect(getComputedStyle(root).getPropertyValue("--color-primary").trim()).toBe("#9184d9");
      root.setAttribute("data-theme", "light");
      expect(getComputedStyle(root).getPropertyValue("--color-bg").trim()).toBe("#f4f1ec");
    } finally {
      style.remove();
      if (previousTheme === null) {
        root.removeAttribute("data-theme");
      } else {
        root.setAttribute("data-theme", previousTheme);
      }
    }
  });
});

describe("system mode", () => {
  const tokensCss = fs.readFileSync(tokensPath, "utf8");
  const darkDesign = parseDesignDark(fs.readFileSync(darkDesignPath, "utf8"));
  const light = firstRootBlock(tokensCss, (selector) => selector === ":root");
  const dark = firstRootBlock(tokensCss, (selector) => selector === ':root[data-theme="dark"]');
  const systemDark = systemDarkBlock(tokensCss);

  function resolvedColorBg(dataTheme: "light" | "dark" | null, prefers: "light" | "dark") {
    if (dataTheme === "dark") {
      return dark["--color-bg"];
    }
    if (dataTheme !== "light" && prefers === "dark") {
      return systemDark["--color-bg"];
    }
    return light["--color-bg"];
  }

  it("applies dark tokens when data-theme is absent and prefers-color-scheme is dark", () => {
    for (const name of COLOR_TOKENS) {
      expect(systemDark[name], name).toBe(darkDesign[name]);
    }
    expect(resolvedColorBg(null, "dark")).toBe("#161826");
  });

  it("keeps light tokens when data-theme=light even if prefers-color-scheme is dark", () => {
    expect(resolvedColorBg("light", "dark")).toBe("#f4f1ec");
  });

  it("keeps dark tokens when data-theme=dark regardless of prefers-color-scheme", () => {
    expect(resolvedColorBg("dark", "light")).toBe("#161826");
    expect(resolvedColorBg("dark", "dark")).toBe("#161826");
  });
});
