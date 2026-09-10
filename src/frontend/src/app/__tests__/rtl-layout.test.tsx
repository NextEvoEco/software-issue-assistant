import fs from "node:fs";
import path from "node:path";

import "@testing-library/jest-dom/vitest";
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it } from "vitest";

import { App } from "../App";
import { LocaleManager } from "../../shared/locale/LocaleManager";

const frontendRoot = process.cwd();
const srcRoot = path.join(frontendRoot, "src");
const stylesPath = path.join(frontendRoot, "src/app/styles.css");
const arDesignDir = path.resolve(frontendRoot, "../../docs/design/ar");
const arDarkDesignDir = path.resolve(frontendRoot, "../../docs/design/dark/ar");

const AR_SCREENS = [
  "login",
  "account_locked",
  "logout_confirmation",
  "forbidden",
  "issue_trace_chat",
  "file_list",
  "file_upload",
  "chat_history",
  "feedback_history",
  "user_management",
  "audit_log",
  "smtp_settings",
  "llm_settings",
  "personal_settings",
  "App",
  "components",
] as const;

function stripComments(css: string) {
  return css.replace(/\/\*[\s\S]*?\*\//g, "");
}

function walkCss(dir: string, acc: string[] = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walkCss(full, acc);
    } else if (entry.name.endsWith(".css")) {
      acc.push(full);
    }
  }
  return acc;
}

describe("ar RTL layout", () => {
  const styles = fs.readFileSync(stylesPath, "utf8");
  const stripped = stripComments(styles);

  afterEach(() => {
    document.documentElement.removeAttribute("dir");
    document.documentElement.removeAttribute("lang");
    window.localStorage.clear();
  });

  it("has all 16 Arabic light and dark design pages", () => {
    for (const screen of AR_SCREENS) {
      expect(fs.existsSync(path.join(arDesignDir, `${screen}.html`)), `ar/${screen}.html`).toBe(true);
      expect(fs.existsSync(path.join(arDarkDesignDir, `${screen}.html`)), `dark/ar/${screen}.html`).toBe(
        true,
      );
    }
  });

  it("mirrors layout with logical properties and no RTL override sheet", () => {
    expect(stripped).not.toMatch(/\[dir\s*=/);
    expect(stripped).not.toMatch(/\b(padding|margin|border)-(left|right)\s*:/);
    expect(stripped).not.toMatch(/\btext-align\s*:\s*(left|right)\b/);
    expect(stripped).not.toMatch(/(?:^|[{;\s])(left|right)\s*:/);
    expect(stripped).toMatch(/border-inline-end/);
    expect(stripped).toMatch(/padding-inline-start/);
    expect(stripped).toMatch(/\.app-shell\s*\{[^}]*flex-direction:\s*row/);
    expect(stripped).toMatch(/\.auth-actions\.end\s*\{[^}]*justify-content:\s*end/);
    expect(stripped).toMatch(/text-align:\s*start/);
  });

  it("keeps every CSS file free of physical horizontal direction", () => {
    const offenders: string[] = [];
    for (const file of walkCss(srcRoot)) {
      const rel = path.relative(srcRoot, file).split(path.sep).join("/");
      const source = stripComments(fs.readFileSync(file, "utf8"));
      if (
        /\b(padding|margin|border)-(left|right)\s*:/.test(source) ||
        /\btext-align\s*:\s*(left|right)\b/.test(source) ||
        /(?:^|[{;\s])(left|right)\s*:/.test(source) ||
        /\[dir\s*=/.test(source)
      ) {
        offenders.push(rel);
      }
    }
    expect(offenders).toEqual([]);
  });

  it("sets dir=rtl for ar and restores dir=ltr for en-US", () => {
    LocaleManager.init("ar");
    expect(document.documentElement.getAttribute("dir")).toBe("rtl");
    LocaleManager.init("en-US");
    expect(document.documentElement.getAttribute("dir")).toBe("ltr");
  });

  it("applies html dir from the language select and restores English", async () => {
    render(<App />);
    const language = screen.getByLabelText("Language");

    await userEvent.selectOptions(language, "ar");
    expect(document.documentElement).toHaveAttribute("lang", "ar");
    expect(document.documentElement).toHaveAttribute("dir", "rtl");

    await userEvent.selectOptions(language, "en-US");
    expect(document.documentElement).toHaveAttribute("lang", "en-US");
    expect(document.documentElement).toHaveAttribute("dir", "ltr");
  });
});
