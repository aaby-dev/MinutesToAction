## Why

`App.css` currently uses ~20 hardcoded hex values scattered across 98 lines, making consistent theming and dark mode impossible without duplicating every rule. Centralising colours and spacing as CSS custom properties gives a single source of truth and enables a working dark mode with minimal per-component changes.

## What Changes

- All raw hex colours and key spacing/radius values in `App.css` are replaced with CSS custom properties defined on `:root`.
- A `[data-theme="dark"]` attribute variant on `<html>` (or `body`) overrides those tokens for dark mode.
- `prefers-color-scheme: dark` media query auto-applies dark tokens when the OS preference is dark.
- A toggle button in the app header lets the user switch themes manually; the choice is persisted in `localStorage`.
- `App.tsx` (or equivalent) wires the toggle logic and reads/writes `localStorage`.

## Capabilities

### New Capabilities
- `design-tokens`: CSS custom properties (design tokens) for colour palette, surface colours, border colours, spacing scale, border-radius scale, and typography defined on `:root` in `App.css`.
- `dark-mode`: Dark mode support via `[data-theme="dark"]` token overrides, `prefers-color-scheme` media query auto-detection, a manual toggle button in the header, and `localStorage` persistence of the user's preference.

### Modified Capabilities
<!-- No existing spec-level requirements change; this is additive UI infrastructure. -->

## Impact

- **`frontend/src/App.css`** — refactored to use custom properties; dark-mode overrides added.
- **`frontend/src/App.tsx`** (or equivalent root component) — toggle button added to header; theme state + `localStorage` logic added.
- No backend changes. No new dependencies.
