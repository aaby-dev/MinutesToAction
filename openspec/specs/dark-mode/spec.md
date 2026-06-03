# Spec: Dark Mode

## Purpose

Defines requirements for dark mode support: CSS token overrides via `[data-theme="dark"]`, OS preference auto-detection via `prefers-color-scheme`, a manual toggle button in the app header, `localStorage` persistence of the user's choice, and flash-of-wrong-theme prevention via an inline script. Depends on the `design-tokens` capability for the token layer it overrides.

## Requirements

### Requirement: Dark mode token overrides
The system SHALL provide a `[data-theme="dark"]` selector block in `App.css` that overrides every colour token defined on `:root` with dark-palette equivalents. When `data-theme="dark"` is set on the `<html>` element, all styled surfaces SHALL render with the dark palette without any additional CSS class changes.

#### Scenario: Dark token block present
- **WHEN** `App.css` is parsed
- **THEN** a `[data-theme="dark"]` rule block overriding at minimum `--color-bg-primary`, `--color-text-primary`, `--color-accent-primary`, `--color-error`, and all surface background tokens SHALL be present

#### Scenario: Dark palette applied via attribute
- **WHEN** `data-theme="dark"` is set on `<html>`
- **THEN** all page surfaces SHALL use dark background colours and light text colours as defined in the `[data-theme="dark"]` block

### Requirement: OS dark mode preference auto-detection
The system SHALL automatically apply the dark palette when the user's operating system preference is dark (`prefers-color-scheme: dark`) and no stored user preference exists in `localStorage`.

#### Scenario: Auto dark on OS preference
- **WHEN** the app initialises and `localStorage` has no `"theme"` key
- **AND** `window.matchMedia("(prefers-color-scheme: dark)").matches` is `true`
- **THEN** `data-theme="dark"` SHALL be applied to `<html>` before first paint

#### Scenario: Stored preference overrides OS preference
- **WHEN** the app initialises and `localStorage["theme"]` is `"light"`
- **AND** the OS preference is dark
- **THEN** `data-theme="light"` (no attribute) SHALL be applied and light tokens SHALL render

### Requirement: Manual dark mode toggle in app header
The system SHALL render a theme-toggle button in the application header that switches between light and dark mode when clicked. The button SHALL reflect the current active theme (e.g. different label or icon for each mode).

#### Scenario: Toggle switches to dark mode
- **WHEN** the user clicks the theme-toggle button while light mode is active
- **THEN** `data-theme="dark"` SHALL be set on `<html>` and the page SHALL immediately re-render in dark palette

#### Scenario: Toggle switches to light mode
- **WHEN** the user clicks the theme-toggle button while dark mode is active
- **THEN** the `data-theme` attribute SHALL be removed (or set to `"light"`) and the page SHALL immediately re-render in light palette

### Requirement: Theme preference persistence
The system SHALL persist the user's manual theme selection in `localStorage` under the key `"theme"` so the chosen theme is restored on subsequent page loads.

#### Scenario: Preference written to localStorage
- **WHEN** the user toggles the theme
- **THEN** `localStorage.setItem("theme", <"light"|"dark">)` SHALL be called with the new theme value

#### Scenario: Preference restored on reload
- **WHEN** the user reloads the page after having toggled the theme
- **THEN** the previously selected theme SHALL be applied before the first paint and the toggle button SHALL reflect the stored state

### Requirement: Flash-of-wrong-theme prevention
The system SHALL include an inline `<script>` in `index.html` (before any stylesheet or bundle) that reads `localStorage["theme"]` (or OS preference) and sets `data-theme` on `<html>` synchronously, preventing a visible flash to the wrong theme on page load.

#### Scenario: No flash on direct load with stored dark preference
- **WHEN** the user loads the page with `localStorage["theme"] = "dark"` stored
- **THEN** the page SHALL render in dark mode from the very first frame with no perceptible flash of light mode
