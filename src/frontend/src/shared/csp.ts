/**
 * CAS-FE-INT-004 font-src allowlist. Do not add wildcards or extra sources.
 * Stylesheet requests to fonts.googleapis.com are not limited unless default-src
 * is set; this header only restricts font file origins plus the documented CDN.
 */
export const FONT_SRC_CSP =
  "font-src 'self' https://fonts.googleapis.com https://fonts.gstatic.com";
