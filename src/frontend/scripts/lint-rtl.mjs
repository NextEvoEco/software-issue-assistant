#!/usr/bin/env node
/**
 * PR-blocking physical direction scan (STS-TC-INT-015 / CAS-FE-ASSURE-001).
 *
 * Path note: specs say frontend/src/; this package root is src/frontend, so we scan ./src.
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const frontendRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const srcRoot = path.join(frontendRoot, "src");
const PHYS_RES = [
  /\b(padding|margin|border)-(left|right)\s*:/g,
  /\btext-align\s*:\s*(left|right)\b/g,
  /\bfloat\s*:\s*(left|right)\b/g,
  /(?:^|[{;\s])(left|right)\s*:/g,
  /\[dir\s*=/g,
];

function walkCss(dir, acc = []) {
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

function posixRel(file) {
  return path.relative(srcRoot, file).split(path.sep).join("/");
}

function stripComments(css) {
  return css.replace(/\/\*[\s\S]*?\*\//g, "");
}

function lineNumber(source, index) {
  return source.slice(0, index).split("\n").length;
}

const stray = [];

for (const file of walkCss(srcRoot)) {
  const rel = posixRel(file);
  const original = fs.readFileSync(file, "utf8");
  const source = stripComments(original);
  for (const pattern of PHYS_RES) {
    pattern.lastIndex = 0;
    let match;
    while ((match = pattern.exec(source))) {
      stray.push({ file: rel, line: lineNumber(source, match.index), text: match[0].trim() });
    }
  }
}

console.log(`lint:rtl scanned CSS under ${path.relative(frontendRoot, srcRoot) || "src"}`);
console.log(`stray physical properties: ${stray.length}`);

if (stray.length > 0) {
  for (const hit of stray) {
    console.error(`  ${hit.file}:${hit.line}: ${hit.text}`);
  }
  process.exit(1);
}
