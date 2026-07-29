# Software Issue Assistant Agent — UI Implementation Spec (AI codegen package)

> **Purpose:** a self-contained, machine-readable contract for generating production code for all five screens.
> **Version:** 1.0 · 2026-07-29 · Source of truth = the five `.dc.html` mockups in this project.
> **Screens:** Login · Personal Settings · Problem Trace Search · File List · File Upload
> **Companion:** `Design-Spec.md` v3.0 holds extended narrative detail for the three original screens (chat response variants, rating panel, issue modal). Where the two disagree, **this file wins** for tokens, layout metrics, routing and state models.

---

## 0. How to consume this spec

1. Implement §2 tokens first, as the only source of color/spacing/typography values. No literal hex outside the token layer.
2. Implement §3 primitives. Every screen is assembled from these — do not invent new visual patterns.
3. Implement screens in §5 order. Each screen block gives: route, layout metrics, DOM/component tree, state model, event → effect table, and data contract.
4. §6 routing, §7 motion, §8 a11y, §9 acceptance checklist are cross-cutting and mandatory.

**Framework-agnostic rules**
- Interface language: **English only**. Chinese appears solely as *option labels* (`繁體中文`, `日本語`) and legacy timestamps in file metadata.
- No emoji anywhere. All icons are inline SVG, `stroke-width` 1.2–1.5, `stroke-linecap:round`, `fill:none`.
- All numeric values below are **px** unless marked otherwise. Values are exact, not approximate.
- Every action described as *dummy / prototype* must be wired to a named callback prop, never a hardcoded no-op.

---

## 1. Global frame

| Property                            | Value                                                                             |
| ----------------------------------- | --------------------------------------------------------------------------------- |
| Font stack                          | `'DM Sans','Noto Sans TC',-apple-system,BlinkMacSystemFont,sans-serif`            |
| Mono stack                          | `'DM Mono','Courier New',monospace`                                               |
| Body margin                         | `0`                                                                               |
| Page min-height                     | `100vh`                                                                           |
| Text color default                  | `text.primary`                                                                    |
| Link default / hover                | `#4a6fa5` / `#3c5c8c`                                                             |
| Focus style                         | border-color → `blue.primary`, input bg → `#ffffff`; never `outline`              |
| Layout technique                    | flex / grid + `gap` only. No margin-based sibling spacing, no inline-flow spacing |
| Max content width (settings, forms) | `740`                                                                             |
| Max card width (login)              | `392`                                                                             |

Two chrome archetypes:
- **App shell** (Problem Trace Search, File List, File Upload, Personal Settings): 52px icon sidebar + main column with sticky header.
- **Standalone centered** (Login): no sidebar, vertically+horizontally centered stack, `48px 24px` padding.

---

## 2. Design tokens

### 2.1 Light theme (default)

```json
{
  "bg":      { "page":"#faf8f5", "sidebar":"#eeebe3", "card":"#ffffff", "input":"#faf8f5", "subtle":"#f9f8f5", "track":"#f0ede8", "canvas":"#ece8e0", "readonly":"#f4f1ec", "scrim":"rgba(28,25,23,.5)" },
  "border":  { "sidebar":"#dbd4c8", "card":"#e6dfd6", "row":"#f0ede8", "subtle":"#f4f1ec", "control":"#d8d0c4" },
  "text":    { "primary":"#1c1917", "secondary":"#3d3a36", "body":"#6b6560", "muted":"#a8a29a", "faint":"#bcb5ac", "placeholder":"#c8bfb4", "disabled":"#c4bcb4" },
  "blue":    { "primary":"#4a6fa5", "hoverText":"#3c5c8c", "deep":"#1e3a5f", "light":"#e6eef9" },
  "green":   { "primary":"#16a34a", "light":"#f0fdf4", "border":"#bbf7d0" },
  "amber":   { "accent":"#d97706", "bg":"#fdf9ee", "badgeBg":"#fef3c7", "badgeBorder":"#fcd34d", "text":"#92400e", "warnBg":"#fffbeb" },
  "danger":  { "primary":"#dc2626", "bg":"#fef6f5", "fieldBg":"#fffbfa", "badgeBg":"#fee2e2", "badgeBorder":"#fca5a5", "text":"#991b1b", "textSoft":"#b04a45", "label":"#b91c1c", "ring":"rgba(220,38,38,.1)" },
  "accent":  { "resolution":"#c2410c", "star":"#f59e0b", "starEmpty":"#dcd6cd" }
}
```

### 2.2 Dark theme (Personal Settings → Appearance = Dark)

Dark is a **full token swap**, not a filter. Warm-neutral dark, never blue-black. The accent lightens so it stays legible on dark surfaces, and blue buttons take **dark text**.

```json
{
  "bg":     { "page":"#1a1815", "sidebar":"#141210", "card":"#221f1b", "header":"#211e1a", "input":"#1a1815", "subtle":"#1c1a17", "track":"#191714", "menu":"#26231e", "segActive":"#2f2b25" },
  "border": { "sidebar":"#2e2a25", "card":"#302c26", "control":"#3a352e", "track":"#2b2822", "row":"#332f29" },
  "text":   { "primary":"#f5f2ec", "secondary":"#e5e0d8", "body":"#c4bcb4", "muted":"#a8a29a", "faint":"#8a837b", "disabled":"#5f584f", "icon":"#7a736a" },
  "blue":   { "primary":"#6d92c9", "on":"#12100e", "light":"#25313f", "text":"#8fb0dd" },
  "shadow": { "card":"0 4px 16px rgba(0,0,0,.28)", "menu":"0 12px 28px rgba(0,0,0,.45)" }
}
```

Mapping rule for any element not listed: `bg.card → dark.bg.card`, `border.card → dark.border.card`, `text.primary → dark.text.primary`, `text.muted → dark.text.faint`, `blue.primary` as a *surface* → `dark.blue.light`, `blue.primary` as *text/icon* → `dark.blue.text`, `blue.primary` as *button fill* → `dark.blue.primary` with `dark.blue.on` label.

### 2.3 Radius / shadow / elevation

| Token               | Value                                                    | Applies to                                    |
| ------------------- | -------------------------------------------------------- | --------------------------------------------- |
| `radius.frame`      | `14`                                                     | Screen frame, login card, modal               |
| `radius.card`       | `12`                                                     | Settings cards, rating panel                  |
| `radius.list`       | `10`                                                     | List card, segmented track, preview mock      |
| `radius.control`    | `8`                                                      | Inputs, primary button, segmented option      |
| `radius.button`     | `7`                                                      | Header buttons (Save / Cancel / Upload Files) |
| `radius.chip`       | `6`                                                      | Small text chips                              |
| `radius.pill`       | `20`                                                     | Status pills                                  |
| `radius.tag`        | `4`                                                      | Mono field-key tags                           |
| `radius.bubbleUser` | `16 16 4 16`                                             | Chat user bubble                              |
| `radius.bubbleAI`   | `4 16 16 16`                                             | Chat AI card, alert banner                    |
| `shadow.card`       | `0 1px 3px rgba(0,0,0,.05), 0 4px 16px rgba(0,0,0,.06)`  | Cards                                         |
| `shadow.soft`       | `0 1px 4px rgba(0,0,0,.06)`                              | Chat cards, rating panel                      |
| `shadow.frame`      | `0 1px 3px rgba(0,0,0,.06), 0 10px 30px rgba(0,0,0,.07)` | Screen frame in comparison views              |
| `shadow.menu`       | `0 2px 6px rgba(0,0,0,.06), 0 12px 28px rgba(0,0,0,.12)` | Avatar dropdown                               |
| `shadow.modal`      | `0 24px 64px rgba(0,0,0,.32)`                            | New Issue modal                               |
| `shadow.toast`      | `0 8px 28px rgba(0,0,0,.28)`                             | Toast                                         |
| `shadow.brandMark`  | `0 2px 8px rgba(74,111,165,.28)`                         | Login logo tile                               |
| `shadow.avatarRing` | `0 0 0 2px <surface>, 0 0 0 3.5px <accent>`              | Clickable avatar ring                         |

### 2.4 Typography scale

| Role                        | Size    | Weight  | Extra                                            |
| --------------------------- | ------- | ------- | ------------------------------------------------ |
| Brand title (login)         | 20      | 600     | `letter-spacing:-.02em`                          |
| Page title (header)         | 18      | 600     | `letter-spacing:-.015em`                         |
| Section title / modal title | 15      | 600     | —                                                |
| Card title                  | 13–14.5 | 600     | —                                                |
| Body                        | 13      | 400     | —                                                |
| Field label                 | 12–12.5 | 500     | —                                                |
| Supporting / helper         | 11.5    | 400     | `line-height:1.55–1.65`                          |
| Meta                        | 11      | 400     | —                                                |
| Badge / pill                | 10.5–11 | 500     | —                                                |
| Uppercase status badge      | 9       | 700     | `letter-spacing:.06em; text-transform:uppercase` |
| Mono section label          | 10.5    | 700     | `letter-spacing:.1em`, mono                      |
| Mono field key / source     | 9.5–10  | 400–600 | mono                                             |
| Caption                     | 10–11   | 400     | —                                                |

### 2.5 Spacing

| Context                                        | Value                                                    |
| ---------------------------------------------- | -------------------------------------------------------- |
| Sidebar width / icon / gap                     | `52` / `36×36` / `4`                                     |
| Header padding                                 | `14 32`                                                  |
| Content padding                                | `24 32 26`                                               |
| Card padding                                   | `20 22` (settings) · `24 24 22` (login) · `16–20` (chat) |
| Card stack gap                                 | `16`                                                     |
| Field group gap                                | `6` (label→field) · `14–16` (group→group)                |
| Grid (settings label/value)                    | `150px 1fr`, gap `14 20`                                 |
| Segmented track padding / option padding / gap | `4` / `9 12` / `4`                                       |
| List row padding                               | `14 20`                                                  |
| Chat message gap                               | `18`                                                     |

---

## 3. Primitives

Each primitive is one component. Props listed are the required minimum.

### 3.1 `Button`
`variant: primary | secondary`, `size: md`, `icon?`, `disabled?`, `onClick`.

| Variant            | Light                                                                                                                   | Dark                                                                                    |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| primary            | bg `blue.primary`, text `#fff`, no border, radius `7` (header) / `8` (form), padding `8 18` / `11 16`, size 12.5–13/500 | bg `dark.blue.primary`, text `dark.blue.on`                                             |
| secondary          | bg `bg.card`, text `text.body`, border `1px border.card`, hover bg `bg.page`                                            | bg `dark.bg.card`, text `dark.text.body`, border `dark.border.control`, hover `#2a2622` |
| disabled (primary) | bg `#ede9e3`, text `#bcb5ac`, `cursor:not-allowed`                                                                      | bg `#2a2622`, text `dark.text.disabled`                                                 |

Hover on primary: `opacity:.88`. Icon slot: 11–13px SVG, `gap:6–7`.

### 3.2 `TextField`
`label`, `value`, `onChange`, `placeholder?`, `readOnly?`, `error?`, `suffix?`.

- Field: `font-size:13`, bg `bg.input`, border `1px border.card`, radius `8`, padding `10 12`, `width:100%`, `box-sizing:border-box`.
- Focus: border `blue.primary`, bg `#ffffff`.
- Read-only: bg `bg.readonly`, text `text.faint`, optional lock icon `14×14` + right-side note (11 / `text.muted`).
- Error: border `danger.primary`, bg `danger.fieldBg`, `box-shadow:0 0 0 3px danger.ring`; label row gains right-aligned message (11 / 500 / `danger.label`).
- Label row: `space-between` when an error message or hint is present.

### 3.3 `PasswordField`
Extends `TextField`. Right-inset toggle button at `right:8`, padding `5 8`, radius `6`, hover bg `bg.readonly`, containing eye icon + text label.
- Hidden state: eye icon `text.muted`, label `Show` (11 / 400 / `text.muted`), input `type=password`.
- Shown state: eye-with-slash icon `blue.primary`, label `Hide` (11 / 500 / `blue.primary`), input `type=text`.
- Input reserves `padding-right:92` for the toggle.

### 3.4 `Checkbox`
16×16, radius `4`, `flex-shrink:0`.
- Checked: bg + border `blue.primary`, white 10×8 check path, `stroke-width:1.6`.
- Unchecked: bg `#ffffff`, border `1px border.control`.
- Whole label row is the hit area (`cursor:pointer; user-select:none; gap:8`), label 12.5 / `text.secondary`.

### 3.5 `SegmentedControl`
`options[]`, `value`, `onChange`, `optionSlot?` (leading 18×13 preview swatch), `disabledOption?`.
- Track: `display:flex; gap:4; padding:4; border-radius:10;` bg `bg.track` (dark: bg `dark.bg.track` + `1px dark.border.track`), `max-width:420`.
- Option base: `flex:1`, center, `gap:7`, padding `9 12`, radius `8`, 12.5px, `cursor:pointer`, `transition: background .12s, border-color .12s`.
- **Selected (light):** bg `#ffffff`, border `1px blue.primary`, text `text.primary`, weight 600, `box-shadow:0 1px 3px rgba(0,0,0,.08)`.
- **Selected (dark):** bg `dark.bg.segActive`, border `1px dark.blue.primary`, text `dark.text.primary`, weight 600, `box-shadow:0 1px 4px rgba(0,0,0,.4)`.
- **Unselected:** transparent bg, `1px solid transparent` border (prevents reflow), text `text.body` / `dark.text.muted`, weight 500.
- **Disabled option:** text `text.disabled`, `cursor:not-allowed`, trailing `Soon` chip (9.5px, bg `#e6e1d9` / dark `#262320`).
- Selection must be conveyed by **border + surface**, not color of text alone.

### 3.6 `Badge` / `Pill`
| Kind                 | Style                                                                                                                                                                                                                                                                    |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Count / context pill | bg `blue.light`, text `blue.primary`, 11/500, padding `2 9`, radius `20`                                                                                                                                                                                                 |
| Neutral meta pill    | bg `#f6f3ee`, border `1px border.sidebar`, text `text.faint`, 10.5, radius `20`                                                                                                                                                                                          |
| Status uppercase     | 9/700, padding `2 8`, radius `10`, uppercase, `letter-spacing:.06em`; palettes: clarifying = `amber.badgeBg`/`amber.badgeBorder`/`amber.text`; failure = `danger.badgeBg`/`danger.badgeBorder`/`danger.text`; auto-scored = `green.light`/`green.border`/`green.primary` |
| Mono field tag       | bg `bg.tagField #edeae5`, text `text.secondary`, 9.5, mono, radius `4`, padding `2 7`                                                                                                                                                                                    |
| Not-analyzed         | bg `bg.readonly`, border `1px border.card`, text `text.disabled`, 11, radius `6`                                                                                                                                                                                         |
| Conf / Sim           | `Conf NN%` bg `blue.light` text `blue.primary`; `Sim NN%` bg `green.light` text `green.primary`; 9.5, radius `3–4`                                                                                                                                                       |

### 3.7 `AlertBanner`
`tone: warning | danger`, `badge`, `title`, `body?`.
- Shape: `border-left:3px solid <tone.accent>`, `border-radius:4px 10px 10px 10px`, padding `12 14`, `display:flex; gap:10; align-items:flex-start`, leading 14×14 icon.
- `danger`: bg `danger.bg`, accent `danger.primary`, badge palette failure, title 12/500 `danger.text`, body 11.5 `danger.textSoft`, `line-height:1.6`.
- `warning`: bg `amber.bg`, accent `amber.accent`, title `amber.text`.
- Same geometry as the chat AI bubble, so alerts read as part of the family.

### 3.8 `Card`
bg `bg.card`, radius `12` (`10` for the list card), `shadow.card`, padding `20 22`, `display:flex; flex-direction:column; gap:14–16`. Dark adds `1px dark.border.card`. Optional header: title 13/600 + helper 11.5 `text.muted`, `gap:3`.

### 3.9 `Sidebar`
`items[] {icon, href, title, active}`, `avatar`.
- `width:52`, bg `bg.sidebar`, `border-right:1px border.sidebar`, `height:100vh`, `position:sticky; top:0`, `flex-direction:column; align-items:center; padding:14 0; gap:4`, `z-index:10`.
- Logo mark: 28×28, bg `blue.primary`, radius `6`, `margin-bottom:20`, white 14×10 glyph.
- Nav item: `36×36`, radius `8`; active → bg `blue.primary` + white icon; inactive → transparent + icon `text.muted`, hover bg `#e3dfd5`.
- Spacer `flex:1`, then the avatar pinned bottom.
- Avatar: `30×30` circle, bg `blue.primary`, initials 10/600 `#fff`, `shadow.avatarRing` using the sidebar bg as the inner ring. It is **interactive** — see §3.10.

### 3.10 `AvatarMenu`
Anchored popover, `position:absolute; left:44; bottom:-4; width:178; z-index:20`, bg `bg.card`, `1px border.card`, radius `12`, `shadow.menu`, padding `6`, `gap:2`.
- Identity block: name 12.5/600, email 10.5 `text.muted`, `padding:8 10 9`, `border-bottom:1px border.row`, `margin-bottom:4`.
- Item: `display:flex; gap:9; padding:8 10; radius:8`, 12.5px, 13px leading icon.
  - `Personal Settings` — active/current: bg `blue.light`, text `blue.primary` 600, gear icon. → route `/settings`.
  - `Log out` — text `text.secondary`, hover bg `bg.page`, exit icon. → route `/login`.
- Open on avatar click, close on second click, outside click, or `Esc`. Dark variant swaps to `dark.bg.menu` / `dark.border.card` / `shadow.menu` dark / active item bg `dark.blue.light` with `dark.blue.text`.

### 3.11 `ThemePreview`
Static mini-window used by Appearance. `132×78`, radius `8`, `overflow:hidden`, `display:flex`. Children: 16px rail, then column of a 16px top bar and an 8px-padded body containing a 7px accent line (80% width) and two 5px neutral lines (60% / 70%), all radius `3`, `gap:5`.

| theme  | frame                                                                    | rail                               | bar                                                      | accent                                                   | line                                                     |
| ------ | ------------------------------------------------------------------------ | ---------------------------------- | -------------------------------------------------------- | -------------------------------------------------------- | -------------------------------------------------------- |
| light  | `#faf8f5` + `1px #d8d0c4`                                                | `#eeebe3` + right `1px #dbd4c8`    | `#ffffff` + bottom `1px #e6dfd6`                         | `#4a6fa5`                                                | `#e0dad1`                                                |
| dark   | `#1a1815` + `1px #3a352e`                                                | `#141210` + right `1px #2e2a25`    | `#211e1a` + bottom `1px #302c26`                         | `#6d92c9`                                                | `#3a352e`                                                |
| system | `linear-gradient(105deg,#faf8f5 0 50%,#1a1815 50% 100%)` + `1px #9d968c` | `linear-gradient(#eeebe3,#141210)` | `linear-gradient(105deg,#ffffff 0 50%,#211e1a 50% 100%)` | `linear-gradient(105deg,#4a6fa5 0 50%,#6d92c9 50% 100%)` | `linear-gradient(105deg,#e0dad1 0 50%,#3a352e 50% 100%)` |

The segmented option swatch is the same idea at `18×13`, radius `3`: light = white + `1px #d8d0c4` with two gray bars; dark = `#2b2823` + `1px #4a443c` with two lighter bars; system = the 105° half/half gradient.

---

## 4. Screen inventory

| Screen               | Route           | Chrome                                             | Auth    | File                           |
| -------------------- | --------------- | -------------------------------------------------- | ------- | ------------------------------ |
| Login                | `/login`        | standalone centered                                | public  | `Login.dc.html`                |
| Problem Trace Search | `/`             | app shell (chat active)                            | private | `Problem-Trace-Search.dc.html` |
| File List            | `/files`        | app shell (files active)                           | private | `File-List.dc.html`            |
| File Upload          | `/files/upload` | app shell (upload active)                          | private | `File-Upload.dc.html`          |
| Personal Settings    | `/settings`     | app shell (no nav item active; avatar highlighted) | private | `Settings.dc.html`             |

---

## 5. Screen specs

### 5.1 Login — `/login`

**Layout:** centered column, `max-width:392`, `gap:22`, page bg `bg.page`, padding `48 24`.

**Tree**
```
LoginScreen
├── Identity (column, center, gap:12)
│   ├── LogoTile 44×44, bg blue.primary, radius 11, shadow.brandMark, 22×16 white glyph
│   └── Text block (gap:4, center) — "Software Issue Assistant Agent" 20/600 · "Sign in to search and trace your case documents" 12.5 text.muted
├── Card (bg.card, radius 14, shadow.card, padding 24 24 22, gap:16)
│   ├── [error] AlertBanner tone=danger        ← only in failure state
│   ├── TextField  label="Email" placeholder="you@example.com" type=email
│   ├── PasswordField label="Password" placeholder="••••••••"
│   ├── Row (space-between)
│   │   ├── Checkbox "Remember me" (default checked)
│   │   └── Link "Forgot password?" 12 blue.primary, hover underline
│   └── Button primary full-width — icon(exit-arrow 13×13) + "Sign in" / "Try again"
└── Footer note 11 text.muted center — "Access is managed by your workspace administrator."
```

**State model**
```
{ email: string, password: string, passwordShown: boolean, remember: boolean,
  status: 'idle' | 'submitting' | 'error', errorCode?: string, attemptsLeft?: number }
```

**Events**
| Event           | Effect                                                                                                                      |
| --------------- | --------------------------------------------------------------------------------------------------------------------------- |
| toggle password | `passwordShown = !passwordShown` (icon + label + input type all change)                                                     |
| toggle remember | `remember = !remember`                                                                                                      |
| submit          | validate → `status='submitting'` (button label `Signing in…`, disabled) → success: navigate `/` · failure: `status='error'` |
| success         | navigate to `/` (Problem Trace Search)                                                                                      |
| forgot password | route/modal hook — not designed; keep as a callback                                                                         |

**Failure state (designed)** — mockup renders it as a second frame:
- `AlertBanner` at the top of the card: badge `SIGN-IN FAILED`, title `Email or password is incorrect`, body `Check your credentials and try again. N attempts remain before this account is locked for 15 minutes.`
- Password field switches to error styling; its label row shows `Incorrect password` (11/500 `danger.label`).
- Email field keeps its value; password value is preserved but masked. Primary button label becomes `Try again`.
- `Forgot password?` gains weight 500 + underline (raised affordance after failure).
- Error clears on any keystroke in either field.

**Out of scope by decision:** sign-up, SSO/third-party buttons, magic-link. Do not add them.

---

### 5.2 Personal Settings — `/settings`

**Chrome:** app shell. No nav icon is active; the sidebar avatar carries the blue ring and the avatar menu shows `Personal Settings` as the active item.

**Header:** title `Personal Settings` 18/600 + context pill `Account`.

**Body:** `padding:24 32 26`, `max-width:740`, `gap:16`, three cards.

**Card 1 — Account**
```
Card (title "Account")
├── Row (gap:16, align:center)
│   ├── Avatar 56×56 circle bg blue.primary, initials 19/600 #fff
│   └── Column gap:6 — helper "PNG or JPG, up to 2 MB" 11.5 text.body
│       └── Row gap:8 — chip "Change photo" (bg blue.light / text blue.primary / 500)
│                      chip "Remove" (bg card / 1px border.card / text.body)
└── Grid 150px 1fr, gap 14 20
    ├── "Display name" → TextField, editable, max-width 320
    └── "Email"        → read-only field (lock icon + value) + note "Managed by SSO" 10.5 text.muted
```
Rationale to preserve: display name is user-owned and editable; email is identity-owned (SSO) and therefore read-only. If a deployment has local accounts, expose email editing behind a `emailEditable` flag — default `false`.

**Card 2 — Language**
Title `Language` + helper `Applies to the interface. Document content is unaffected.`
`SegmentedControl` with options `繁體中文` (`zh-Hant`, default), `English` (`en`), and a disabled expansion slot `日本語` + `Soon` chip. Track `max-width:420`. Adding a locale = appending an option; the control must not hardcode three items.

**Card 3 — Appearance**
Title `Appearance` + helper `System follows your device setting.`
`SegmentedControl` `Light | Dark | System`, each option carrying an 18×13 preview swatch (§3.11). Below it, a preview strip: `1px border.card`, radius `10`, padding `12`, bg `bg.input`, containing `ThemePreview` + a label column — `Live preview — {Light | Dark | System · follows device}` (12/600) and `Surfaces, borders and the accent blue all shift with the selected theme.` (11.5 `text.muted`).

**Footer action bar:** `border-top:1px border.card`, bg `bg.card`, padding `14 32`, `space-between`.
Left: `Unsaved changes are discarded when you leave this page.` 11.5 `text.muted`.
Right: `Cancel` (secondary → route `/`) + `Save` (primary, same style as the File-List `Upload Files` button).

**State model**
```
{ displayName: string, email: string (read-only),
  locale: 'zh-Hant' | 'en',
  theme: 'light' | 'dark' | 'system',
  dirty: boolean, saving: boolean }
```

**Events**
| Event                        | Effect                                                                                           |
| ---------------------------- | ------------------------------------------------------------------------------------------------ |
| change name / locale / theme | update value, `dirty = true`, live-apply theme to the whole app immediately (optimistic)         |
| Save                         | `saving=true` → PATCH profile → on success `dirty=false` + confirmation toast (reuse §5.3 toast) |
| Cancel                       | revert to last-persisted values, navigate `/`                                                    |
| Log out (avatar menu)        | clear session, navigate `/login`                                                                 |

**Dark mode requirement:** selecting `Dark` must re-theme the entire application (sidebar, header, cards, inputs, segmented controls, menus, buttons) using §2.2. `System` follows `prefers-color-scheme` and re-evaluates on change. The mockup ships both themes side by side as the visual contract for every surface.

**Data contract**
```
GET  /api/me            → { id, displayName, email, initials, avatarUrl|null, locale, theme, ssoManaged:true }
PATCH /api/me           ← { displayName?, locale?, theme? }
POST /api/me/avatar     ← multipart file (≤2 MB, png|jpg)
DELETE /api/me/avatar
POST /api/auth/logout
```

---

### 5.3 Problem Trace Search — `/`

Chat surface. Full behavioural detail in `Design-Spec.md` §4.1 / §4.4 / §4.5; the contract summary:

**Layout:** app shell; main = sticky header (title + subtitle + model badge + status dot) / scrolling chat area (`flex:1`, `gap:18`, padding `24 32`) / sticky composer at bottom.

**AI response variants — the frontend only picks a template; all decisions come from the backend.**

| `response.type`                | Renders                                                                                                              | Rating panel |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------------- | ------------ |
| `clarifying`                   | Interview card: bg `amber.bg`, `border-left:3px amber.accent`, badge `CLARIFYING`, numbered questions                | no           |
| `Software Issue Assistant`                   | Result card: source tags → title/meta → summary (solution + version pills) → `Show/Hide full trace` → 3-section tree | yes          |
| `Software Issue Assistant` + `lowConfidence` | Same as above, preceded by a `warning` AlertBanner; tree collapsed by default                                        | yes          |
| `no_results`                   | Dashed empty state (`1.5px dashed #d4ccc4`, radius 12) + actions `Upload files` → `/files/upload`, `Rephrase query`  | no           |

**Trace tree:** sections in fixed order `RESOLUTION` (accent `accent.resolution`) → `DETERMINATION · Problem` → `DETERMINATION · Diagnosis` (label `blue.deep`, bar `blue.primary`). Mono section label 10.5/700/`.1em` + 2.5px accent bar. Each field key (mono 10/600) owns 0..n entries indented `13`; each entry row = source filename (mono 10 `blue.primary`, `min-width:132`) + value (11.5 `text.secondary`) + `Conf`/`Sim` badges (DETERMINATION only). Empty field → italic `No entries found in indexed files` (`text.disabled`).

**Field taxonomy (13, fixed):**
`RESOLUTION`: solution, workaround, verification, affected_version, fixed_version ·
`DETERMINATION·Problem`: problem_description, observed_symptoms, special_environment, dependencies ·
`DETERMINATION·Diagnosis`: problem_determination_method, candidate_causes, excluded_causes, confirmed_cause.

**Answer Rating panel** (Software Issue Assistant only): read-only AI self-assessment (donut ring `r=40`, track `#edeae5`, progress `green.primary`; five dimensions with gold star bars; rating notes column) + interactive user block (5 stars → score 1–10 with half-star hit zones, comment textarea ≤500 chars with live counter, six feedback tags, `Submit Feedback` disabled until a rating exists, then thank-you state). `New Issue` button in the header opens the modal.

**New Issue modal:** 640px dialog on `bg.scrim`, fixed header/scrolling body/fixed footer; metadata grid (title, type, severity, status, read-only source) + all 13 trace fields pre-filled from the conversation and the matched sources, grouped with accent bars; footer `13 fields · 3 categories` + `Cancel` / `Create Issue` → toast `Issue ISS-… created and added to the log`.

**State model**
```
{ messages: Message[], input: string, streaming: boolean,
  expandedTrace: Set<messageId>, rating: {hover, stars, comment, tags, submitted},
  modalOpen: boolean, issueCreated: boolean }
```

**Data contract**
```
POST /api/chat            ← { query, conversationId? }
                          → { type:'clarifying'|'Software Issue Assistant'|'no_results', lowConfidence?:bool,
                              questions?:string[], sources?:Source[], summary?:…, tree?:Section[],
                              assessment?:{overall, dimensions[], notes[]} }
POST /api/answers/:id/rating ← { score:1..10, tags:string[], comment:string }
POST /api/issues             ← { title, type, severity, status, sourceRef, fields:Record<fieldKey,string> }
```

---

### 5.4 File List — `/files`

**Header:** title `File List` + count pill `N files` + primary `Upload Files` (icon + label) → `/files/upload`.
**Body:** padding `24 32`; single `Card` radius `10`, `overflow:hidden`; rows separated by `1px border.row`.

**Row:** `display:flex; align-items:center; gap:16; padding:14 20`, hover bg `bg.page`, `transition:background .1s`.
```
Row
├── FileTypeTile 36×42, bg blue.light, radius 5, mono 9/700 blue.primary ("MD", "PDF", …)
├── Column flex:1 min-width:0
│   ├── filename 13/500 blue.primary (clickable → document detail)
│   └── meta 11 text.muted — "{mime} · {size} · {uploadedAt}"
└── Status slot (flex-shrink:0)
    ├── unanalyzed → "Not analyzed" badge (§3.6), not clickable
    └── analyzed   → up to 3 mono field tags + "+N" overflow chip (bg blue.light, 600, clickable → expands to all)
```
No analysis triggers on this screen; parsing happens in the upload pipeline.

**Data contract:** `GET /api/files → { files:[{id,name,mime,size,uploadedAt,type,parsedFields:string[]}], total }`.

---

### 5.5 File Upload — `/files/upload`

**Header:** title `File Upload` + secondary `View File List` → `/files`.
**Body:** drop zone + queue.
- **Drop zone:** radius `12`, `1.5px dashed border.control`, bg `bg.subtle`, centered icon + primary copy + `Browse files` action; drag-over → border `blue.primary`, bg `blue.light`.
- **Queue item card** (`Card` radius 10): filename + size + document-type tag, then a **4-stage stepper**: `Upload → Parsing → Indexing → Ready`.

| Stage state | Circle                                                   | Connector      | Detail                                                          |
| ----------- | -------------------------------------------------------- | -------------- | --------------------------------------------------------------- |
| done        | bg `blue.primary`, white check                           | `blue.primary` | —                                                               |
| active      | `2px blue.primary` ring, bg `blue.light`                 | `border.row`   | progress bar (upload %) or spinner (`spin .9s linear infinite`) |
| pending     | `1px border.control`, bg `bg.card`, text `text.disabled` | `border.row`   | —                                                               |
| ready       | bg `green.primary`, white check                          | —              | expandable parsed field tags                                    |

**State model:** `{ queue: [{id, name, size, type, stage, progress, parsedFields[], error?}] , dragOver: boolean }`.
**Data contract:** `POST /api/files` (multipart, progress events) → SSE/poll `GET /api/files/:id/status → {stage, progress, parsedFields[]}`.

---

## 6. Navigation & session map

| From                                       | Trigger                              | To                         |
| ------------------------------------------ | ------------------------------------ | -------------------------- |
| `/login`                                   | `Sign in` success                    | `/`                        |
| any private screen                         | sidebar chat icon                    | `/`                        |
| any private screen                         | sidebar document icon                | `/files`                   |
| any private screen                         | sidebar upload icon                  | `/files/upload`            |
| any private screen                         | sidebar avatar → `Personal Settings` | `/settings`                |
| any private screen                         | sidebar avatar → `Log out`           | `/login` (session cleared) |
| `/files`                                   | `Upload Files`                       | `/files/upload`            |
| `/files/upload`                            | `View File List`                     | `/files`                   |
| `/` no-results card                        | `Upload files`                       | `/files/upload`            |
| `/settings`                                | `Cancel`                             | `/`                        |
| unauthenticated request to a private route | guard                                | `/login`                   |

Sidebar active state is derived from the route. `/settings` sets no nav icon active — the avatar is the active affordance.

---

## 7. Motion

| Name               | Definition                            | Usage                              |
| ------------------ | ------------------------------------- | ---------------------------------- |
| `blink`            | `0%,100%{opacity:1} 50%{opacity:.18}` | typing indicator, 3 dots staggered |
| `spin`             | `0 → 360deg`, `.9s linear infinite`   | pipeline spinner                   |
| control transition | `background .12s, border-color .12s`  | segmented control, checkbox, chips |
| row transition     | `background .1s`                      | list rows, menu items              |
| hover on primary   | `opacity:.88`                         | all primary buttons                |

No entrance animations on cards or page loads. Menus, modals, toasts appear immediately on state change.

---

## 8. Accessibility

- Every icon-only control (`sidebar nav`, `avatar`, `password toggle`, `modal close`) needs `aria-label` / `title`.
- `SegmentedControl` = `role="radiogroup"` with `role="radio" aria-checked`; arrow-key navigation; visible focus ring (2px `blue.primary`, offset 2).
- `Checkbox` = real `<input type="checkbox">` or `role="checkbox"` + `aria-checked`, `Space` toggles.
- `AvatarMenu` = `aria-haspopup="menu" aria-expanded`, focus trapped while open, `Esc` closes and returns focus to the avatar.
- Login errors: `AlertBanner` in `role="alert"`; error field gets `aria-invalid="true"` + `aria-describedby` pointing at the message.
- Password toggle announces state (`Show password` / `Hide password`); never blocks paste.
- Minimum hit target 32×32 in dense chrome, 44×44 on touch layouts.
- Dark theme must keep body text ≥ 4.5:1 and the blue accent ≥ 3:1 against its surface (that is why dark accent lightens to `#6d92c9` and blue buttons use dark text).

---

## 9. Acceptance checklist

1. All colors resolve through the token layer; grepping generated code for raw hex finds only the token definitions.
2. Light and dark render every surface listed in §2.2 — sidebar, header, cards, inputs, segmented tracks, menus, buttons, preview strip.
3. Segmented selection is visible without color perception (border + surface + weight).
4. Password toggle switches icon, label, and input type together.
5. Login failure shows banner + field error + `Try again` label, and clears on keystroke.
6. Settings `Save` is styled identically to File-List `Upload Files`; `Cancel` is the secondary variant.
7. Avatar menu opens/closes by click, outside click, and `Esc`; `Log out` reaches `/login`, `Personal Settings` reaches `/settings`.
8. Chat renders all four response variants from backend payloads alone, with no client-side confidence logic.
9. Rating panel appears only for `Software Issue Assistant` responses; submit is blocked until a score exists.
10. Trace tree keeps the fixed 13-field taxonomy and section order, with empty-field placeholders.
11. No emoji, no gradients other than the three `system`-theme half/half swatches, no invented icon styles.
12. Sibling groups use flex/grid + `gap`; no whitespace- or margin-based spacing between UI siblings.

---

*End of UI Implementation Spec v1.0 — Login · Personal Settings · Problem Trace Search · File List · File Upload*
