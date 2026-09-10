#!/usr/bin/env node
/**
 * PR-blocking color literal scan (STS-TC-INT-014 / CAS-FE-ASSURE-001).
 *
 * Allowed exceptions:
 * - CSS custom-property definitions in src/shared/styles/** (Token Repository hex/rgba)
 *
 * Path note: specs say frontend/src/; this package root is src/frontend, so we scan ./src.
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const frontendRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const srcRoot = path.join(frontendRoot, "src");
const COLOR_RE = /#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(/g;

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

function isCustomPropertyValue(source, index) {
  const before = source.slice(Math.max(0, index - 240), index);
  return /--[a-z0-9-]+\s*:\s*[^;{]*$/i.test(before);
}

const stray = [];
const tokenDefs = [];

for (const file of walkCss(srcRoot)) {
  const rel = posixRel(file);
  const original = fs.readFileSync(file, "utf8");
  const source = stripComments(original);
  const offsetMap = buildCommentOffsetMap(original, source);
  COLOR_RE.lastIndex = 0;
  let match;
  while ((match = COLOR_RE.exec(source))) {
    const inStyles = rel.startsWith("shared/styles/");
    const allowedToken = inStyles && isCustomPropertyValue(source, match.index);
    const line = lineNumber(original, mapToOriginal(offsetMap, match.index));
    const hit = { file: rel, line, text: match[0] };
    if (allowedToken) {
      tokenDefs.push(hit);
    } else {
      stray.push(hit);
    }
  }
}

function buildCommentOffsetMap(original, stripped) {
  // Approximate: walk original, skip comments, record stripped->original.
  const map = [];
  let i = 0;
  let j = 0;
  while (i < original.length) {
    if (original.startsWith("/*", i)) {
      const end = original.indexOf("*/", i + 2);
      i = end === -1 ? original.length : end + 2;
      continue;
    }
    map[j] = i;
    i += 1;
    j += 1;
  }
  if (stripped.length !== j && stripped.length !== 0) {
    return null;
  }
  return map;
}

function mapToOriginal(offsetMap, strippedIndex) {
  if (!offsetMap) {
    return strippedIndex;
  }
  return offsetMap[strippedIndex] ?? strippedIndex;
}

function lineNumber(source, index) {
  return source.slice(0, index).split("\n").length;
}

console.log(`lint:colors scanned CSS under ${path.relative(frontendRoot, srcRoot) || "src"}`);
console.log(`token-definition literals (allowed): ${tokenDefs.length}`);
console.log(`stray literals: ${stray.length}`);

if (stray.length > 0) {
  for (const hit of stray) {
    console.error(`  ${hit.file}:${hit.line}: ${hit.text}`);
  }
  process.exit(1);
}
