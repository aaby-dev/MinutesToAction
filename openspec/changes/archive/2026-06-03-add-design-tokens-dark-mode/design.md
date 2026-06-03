## Context

`frontend/src/App.css` (98 lines) uses ~20 hardcoded hex colour values and a handful of repeated magic numbers for spacing and border-radius. There is no theming layer, so dark mode would require duplicating every colour rule. The React root component (`App.tsx`) currently has no theme-state logic.

## Goals / Non-Goals

**Goals:**
- Replace every hardcoded colour, spacing, and radius constant in `App.css` with a CSS custom property reference.
- Define light-mode token values on `:root` and dark-mode overrides on `[data-theme="dark"]`.
- Auto-apply dark tokens when `prefers-color-scheme: dark` is detected.
- Add a toggle button to the app header that flips `data-theme` on `<html>` and stores the choice in `localStorage`.

**Non-Goals:**
- No CSS-in-JS, Tailwind, or PostCSS pipeline changes.
- No component-scoped tokens; all tokens live in `App.css` on `:root`.
- No server-side theme persistence.
- No animations or transitions on theme switch beyond what already exists.

## Decisions

### 1. CSS custom properties on `:root` vs CSS-in-JS

**Chosen:** CSS custom properties.

CSS custom properties require zero new dependencies, are natively cascading (dark overrides simply win by specificity), and are readable in browser DevTools without extra plugins. CSS-in-JS adds a runtime dependency and complicates the build.

### 2. `data-theme` attribute on `<html>` vs a CSS class

**Chosen:** `data-theme="dark"` attribute on `<html>`.

Attributes signal semantic state rather than visual utility. Using `<html>` (not `<body>`) means the attribute is readable before `<body>` paint, avoiding flash-of-wrong-theme in SSR scenarios (not relevant now but good practice). A class like `.dark` would work equally well functionally — the attribute is marginally more readable.

Alternative considered: toggling a class on `<body>` — rejected because `<html>` is higher in the cascade and avoids any specificity collision with body-level rules.

### 3. Token naming convention

**Chosen:** semantic names (`--color-bg-primary`, `--color-text-primary`) over raw names (`--indigo-600`).

Semantic names let the same token name mean different values in light vs dark mode. Raw palette names force every consumer to know which raw shade to use in each context.

Token groups:
- `--color-bg-*` — surface/background colours
- `--color-text-*` — text colours
- `--color-border-*` — border colours
- `--color-accent-*` — interactive/brand colours
- `--color-error-*` — error state colours
- `--radius-*` — border-radius scale
- (spacing uses existing rem literals; no token needed for 4-value shorthand)

### 4. `prefers-color-scheme` + `localStorage` priority

**Chosen:** `localStorage` preference takes precedence over OS preference; OS preference is the default when no stored value exists.

Read order on mount:
1. Read `localStorage.getItem("theme")`.
2. If present, apply it.
3. If absent, check `window.matchMedia("(prefers-color-scheme: dark)").matches`.
4. Apply result; do NOT write to `localStorage` (so OS changes still propagate until user explicitly toggles).

## Risks / Trade-offs

- **Specificity collision** — existing selectors that set `color` or `background` with literals instead of tokens will override token-based rules. Mitigation: audit every literal in `App.css` before the refactor; the file is small enough for a complete sweep.
- **Flash of unstyled theme (FOUT)** — a brief flash to light mode is possible if the JS that reads `localStorage` runs after first paint. Mitigation: add a small inline `<script>` in `index.html` that applies `data-theme` before the React bundle loads.
- **Dark mode colour quality** — generating dark tokens by simply inverting or darkening light tokens can look poor. Mitigation: hand-pick dark values rather than computing them programmatically.

## Migration Plan

1. Refactor `App.css` in place — add `:root` token block, replace literals, add `[data-theme="dark"]` block.
2. Add inline script to `index.html` for early theme application.
3. Add toggle button + state logic to `App.tsx`.
4. Manual smoke test in both modes; verify no regression in existing light-mode layout.
5. No rollback script needed — all changes are CSS/JS; reverting is a git revert.
