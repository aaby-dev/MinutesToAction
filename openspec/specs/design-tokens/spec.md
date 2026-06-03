# Spec: Design Tokens

## Purpose

Defines requirements for CSS custom properties (design tokens) that centralise all visual design values — colours, border-radius — as named variables on `:root` in `App.css`. This is the foundation for consistent theming across the application.

## Requirements

### Requirement: CSS custom property token definitions
The system SHALL define all visual design values as CSS custom properties on the `:root` selector in `App.css`. Tokens SHALL be grouped by semantic role: background colours (`--color-bg-*`), text colours (`--color-text-*`), border colours (`--color-border-*`), accent/interactive colours (`--color-accent-*`), error-state colours (`--color-error-*`), and border-radius values (`--radius-*`). No hardcoded hex, rgb, or named colour literals SHALL appear in any rule that was previously hardcoded.

#### Scenario: Light mode token block present
- **WHEN** the browser loads `App.css`
- **THEN** a `:root` rule block defining at minimum `--color-bg-primary`, `--color-text-primary`, `--color-accent-primary`, `--color-error`, `--radius-sm`, and `--radius-md` SHALL be present at the top of the file

#### Scenario: All colour literals replaced
- **WHEN** `App.css` is parsed
- **THEN** no rule outside the `:root` or `[data-theme="dark"]` blocks SHALL contain a raw hex colour literal (e.g. `#1a1a2e`, `#4f46e5`)

#### Scenario: Token references cascade correctly
- **WHEN** a component rule sets `background: var(--color-bg-primary)`
- **THEN** the rendered background SHALL match the value defined for `--color-bg-primary` on `:root` in light mode

### Requirement: Border-radius token scale
The system SHALL define at least three named radius tokens (`--radius-sm`, `--radius-md`, `--radius-lg`, `--radius-pill`) replacing the current magic numbers (6px, 8px, 10px, 12px, 20px) used across `App.css`.

#### Scenario: Radius token usage
- **WHEN** any element previously styled with a hardcoded `border-radius` pixel value is rendered
- **THEN** its `border-radius` SHALL resolve through a `var(--radius-*)` reference
