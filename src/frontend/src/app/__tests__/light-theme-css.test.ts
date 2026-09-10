import fs from "node:fs";
import path from "node:path";

import { describe, expect, it } from "vitest";

const frontendRoot = process.cwd();
const stylesPath = path.join(frontendRoot, "src/app/styles.css");
const tokensPath = path.join(frontendRoot, "src/shared/styles/tokens.css");

function stripComments(css: string) {
  return css.replace(/\/\*[\s\S]*?\*\//g, "");
}

describe("light theme component CSS", () => {
  const styles = fs.readFileSync(stylesPath, "utf8");
  const tokens = fs.readFileSync(tokensPath, "utf8");
  const stripped = stripComments(styles);

  it("uses token references instead of color literals", () => {
    expect(stripped).not.toMatch(/#[0-9a-fA-F]{3,8}\b/);
    expect(stripped).not.toMatch(/rgba?\(/);
    expect(stripped).not.toMatch(/hsla?\(/);
    expect(stripped).toMatch(/var\(--color-bg\)/);
    expect(stripped).toMatch(/var\(--font-sans\)/);
    expect(stripped).toMatch(/outline:\s*2px\s+solid\s+var\(--color-primary\)/);
    expect(stripped).toMatch(/outline-offset:\s*2px/);
    expect(stripped).not.toMatch(/outline\s*:\s*(0|none)\b/);
  });

  it("uses logical properties instead of physical horizontal spacing", () => {
    expect(stripped).not.toMatch(/\b(padding|margin|border)-(left|right)\s*:/);
    expect(stripped).toMatch(/border-inline-end/);
    expect(stripped).toMatch(/padding-inline-start/);
  });

  it("declares the four design breakpoints", () => {
    expect(stripped).toMatch(/@media\s*\(\s*max-width:\s*1040px\s*\)/);
    expect(stripped).toMatch(/@media\s*\(\s*max-width:\s*820px\s*\)/);
    expect(stripped).toMatch(/@media\s*\(\s*max-width:\s*720px\s*\)/);
    expect(stripped).toMatch(/@media\s*\(\s*max-width:\s*520px\s*\)/);
  });

  it("keeps wide tables scrolling inside their container", () => {
    expect(stripped).toMatch(/\.table-wrap[\s\S]*overflow-x:\s*auto/);
    expect(stripped).toMatch(/html\s*\{[\s\S]*overflow-x:\s*hidden/);
  });

  it("keeps html 14px and DM Sans in the token font stack", () => {
    expect(tokens).toMatch(/html\s*\{\s*font-size:\s*14px\s*;/);
    expect(tokens).toMatch(/--font-sans:[^;]*DM Sans/);
  });
});
