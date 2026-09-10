import { defineConfig, type Plugin } from "vite";
import react from "@vitejs/plugin-react";

import { FONT_SRC_CSP } from "./src/shared/csp";

const cspHeaders = {
  "Content-Security-Policy": FONT_SRC_CSP,
};

function stylesheetsBeforeModuleScripts(): Plugin {
  return {
    name: "stylesheets-before-module-scripts",
    transformIndexHtml: {
      order: "post",
      handler(html) {
        const styles: string[] = [];
        const withoutStyles = html.replace(/<link\b[^>]*rel=["']stylesheet["'][^>]*>\s*/gi, (tag) => {
          styles.push(tag.trim());
          return "";
        });
        if (styles.length === 0) {
          return html;
        }
        const scriptAt = withoutStyles.search(/<script\b/i);
        if (scriptAt === -1) {
          return html;
        }
        return `${withoutStyles.slice(0, scriptAt)}${styles.join("\n    ")}\n    ${withoutStyles.slice(scriptAt)}`;
      },
    },
  };
}

export default defineConfig({
  plugins: [react(), stylesheetsBeforeModuleScripts()],
  build: {
    cssCodeSplit: false,
  },
  server: {
    headers: cspHeaders,
  },
  preview: {
    headers: cspHeaders,
  },
});
