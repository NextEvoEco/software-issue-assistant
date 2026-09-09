# Dark Theme Design Screens

Dark-theme counterpart to `docs/design/` — every screen in every supported locale,
rendered with the **Nocturne** design system
(`_ds/nocturne-6b04358e-71dc-453f-b01e-6692185bd7f1/`).

## Structure

```
dark/
├── _dark.css            ← single dark-theme stylesheet (Nocturne tokens)
├── README.md            ← this file
│
├── App.html             ← dark design index (English)
├── login.html
├── issue_trace_chat.html
├── … (16 screens)
│
├── ar/                  ← Arabic (RTL)  — 16 screens
├── es/                  ← Spanish       — 16 screens
├── fr/                  ← French        — 16 screens
├── ja/                  ← Japanese      — 16 screens
├── ko/                  ← Korean        — 16 screens
├── ru/                  ← Russian       — 16 screens
├── zh-cn/               ← Simplified Chinese  — 16 screens
└── zh-tw/               ← Traditional Chinese — 16 screens
```

Total: **1 CSS + 144 HTML** files (16 screens × 9 targets).

## How it was generated

Each dark HTML file is a direct derivative of its light counterpart:

1. The inline `<style>` block is stripped.
2. `<link rel="stylesheet" href="_dark.css">` (or `../_dark.css` for locale
   subdirs) is injected before `</head>`.
3. `issue_trace_chat.html` (a bundled component in all locales) becomes a
   lightweight dark placeholder linking back to the locale's `App.html`.

HTML markup, ARIA attributes, and text content are **identical** to the light
source; only the CSS layer changes.

## Dark theme tokens (`_dark.css`)

| Token | Value | Role |
|---|---|---|
| `--color-bg` | `#161826` | Page ground (Nocturne) |
| `--color-nav` | `#1d2035` | Sidebar surface |
| `--color-surface` | `#232532` | Card / workspace (Nocturne) |
| `--color-text` | `#e9e9ed` | Body text (Nocturne) |
| `--color-heading` | `#f3f5fe` | Heading text |
| `--color-muted` | `#9397ab` | Subdued / label text |
| `--color-primary` | `#9184d9` | Accent — blurple (Nocturne) |
| `--color-primary-strong` | `#b5abfc` | Readable accent on dark |
| `--color-border` | `#3f424d` | Default border |
| `--color-success` | `#4ade80` | Positive state |
| `--color-danger` | `#f87171` | Error / destructive |
| `--color-warning` | `#fbbf24` | Warning state |

All values are derived from the Nocturne tonal ramps (OKLCH-generated,
shared perceptual lightness scale). See `_ds/nocturne-*/readme.md` for the
full design rationale.

## Updating

To regenerate after editing a light-theme source screen, run the generation
script stored in the project scratchpad, or re-apply the same steps manually:

```bash
# from repo root
python gen_dark.py   # if the script is available locally
```

To change a color or spacing value across **all** dark screens, edit
`_dark.css` — it is the single source of truth for this theme.
