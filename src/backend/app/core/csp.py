"""Content Security Policy values shared by HTTP middleware."""

# CAS-FE-INT-004 — no wildcards, no extra sources.
FONT_SRC_CSP = "font-src 'self' https://fonts.googleapis.com https://fonts.gstatic.com"
