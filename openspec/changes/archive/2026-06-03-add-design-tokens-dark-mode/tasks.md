## 1. Design Token Definitions (App.css)

- [x] 1.1 Add `:root` token block at the top of `App.css` defining all colour tokens (`--color-bg-primary`, `--color-bg-surface`, `--color-bg-header`, `--color-text-primary`, `--color-text-muted`, `--color-text-faint`, `--color-border`, `--color-accent-primary`, `--color-accent-hover`, `--color-error`, `--color-error-bg`, `--color-error-border`, `--color-error-text`, `--color-overdue-bg`) and radius tokens (`--radius-sm`, `--radius-md`, `--radius-lg`, `--radius-pill`)
- [x] 1.2 Replace all hardcoded hex colour literals and border-radius values throughout `App.css` with `var(--*)` references — verify zero raw hex values remain outside `:root` / `[data-theme="dark"]` blocks

## 2. Dark Mode Token Overrides (App.css)

- [x] 2.1 Add `[data-theme="dark"]` block in `App.css` with dark-palette overrides for every colour token defined in task 1.1
- [x] 2.2 Manually verify dark palette values look good (sufficient contrast, readable text) across header, cards, table, forms, modal, and error states

## 3. Flash-of-Wrong-Theme Prevention (index.html)

- [x] 3.1 Add an inline `<script>` block inside `<head>` in `frontend/index.html` (before any stylesheet link) that reads `localStorage["theme"]` and, if absent, checks `prefers-color-scheme: dark`, then sets `document.documentElement.setAttribute("data-theme", value)` synchronously

## 4. Theme Toggle Logic (App.tsx)

- [x] 4.1 On app mount, read `localStorage["theme"]`; if absent, check `matchMedia("(prefers-color-scheme: dark)")` to determine initial theme; apply `data-theme` to `document.documentElement` and store in React state
- [x] 4.2 Implement `toggleTheme` handler that flips `data-theme` on `document.documentElement`, updates React state, and writes the new value to `localStorage["theme"]`
- [x] 4.3 Add a theme-toggle button to the app header (next to the existing nav buttons) that calls `toggleTheme` and displays a label or icon reflecting the current mode (e.g. "Dark" / "Light")

## 5. Verification

- [x] 5.1 Smoke-test light mode: check all pages (dashboard, meeting form, extraction review, import) look correct with no layout regressions
- [x] 5.2 Smoke-test dark mode: toggle to dark and verify all surfaces, text, borders, error states, and the modal render correctly
- [x] 5.3 Verify persistence: toggle dark, reload, confirm dark mode is restored; toggle light, reload, confirm light mode is restored
- [x] 5.4 Verify OS preference: clear `localStorage`, set OS to dark, reload — confirm dark mode is auto-applied without a flash
