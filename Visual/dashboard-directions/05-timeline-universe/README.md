# 05 — Timeline Universe

**Status:** `1.0.0-visual` — complete visual package, ready for Mac-Codi handoff.

Past memory, current state and future plans share one continuous temporal axis.
Decisions can expose forecasts, dependencies and possible consequences.

Best for: projects, routines, decisions, planning and reflection.

## Current work

- [`TIMELINE_UNIVERSE_THEME_SPEC.md`](./TIMELINE_UNIVERSE_THEME_SPEC.md) defines
  the desktop theme, state language, responsive limits and acceptance gate.
- [`FUNCTION_PARITY_MATRIX.md`](./FUNCTION_PARITY_MATRIX.md) maps every original
  Dashboard function to desktop, tablet-remote and mobile-remote profiles.
- [`theme-manifest.json`](./theme-manifest.json) is the machine-readable visual
  registry; [`THEME_INTEGRATION_HANDOFF.md`](./THEME_INTEGRATION_HANDOFF.md)
  defines the safe field-level integration boundary.
- [`index.html`](./index.html) is the first standalone static Dashboard PREVIEW.
- [`timeline-universe.css`](./timeline-universe.css) contains the theme tokens and
  desktop composition.
- [`timeline-universe-dashboard-static-v1.png`](./timeline-universe-dashboard-static-v1.png)
  is the first browser-rendered visual baseline.
- [`timeline-universe-dashboard-static-v2.png`](./timeline-universe-dashboard-static-v2.png)
  adds the shared clock, date, weather and location controls.
- [`timeline-universe-dashboard-full-menu-v1.png`](./timeline-universe-dashboard-full-menu-v1.png)
  shows the complete canonical desktop function rail.
- [`timeline-universe-context-weather-v1.png`](./timeline-universe-context-weather-v1.png)
  demonstrates one of the four interactive context panels.
- [`project-decisions.html`](./project-decisions.html) compares three future
  decision branches without presenting any forecast as live system truth.
- [`timeline-universe-decisions-v1.png`](./timeline-universe-decisions-v1.png)
  is the browser-rendered baseline of the decision comparison surface.
- [`memory-evidence.html`](./memory-evidence.html) is the user-controlled memory
  and evidence timeline, with source, retention and revocation PREVIEW states.
- [`state-lab.html`](./state-lab.html) defines loading, empty, stale, offline and
  error states without substituting missing live data with fixtures.
- [`remote-control.html`](./remote-control.html) is the simplified tablet/mobile
  remote-control profile, not a scaled-down full desktop Dashboard.
- `timeline-universe-tablet-remote-v1.png` and
  `timeline-universe-mobile-remote-v1.png` are the responsive remote baselines.
- [`timeline-universe-mobile-environment-v1.png`](./timeline-universe-mobile-environment-v1.png)
  shows the combined clock, calendar, weather and location bottom sheet.
- [`timeline-universe-state-error-v1.png`](./timeline-universe-state-error-v1.png)
  is the critical error-state baseline.
- [`TIMELINE_WIDGET_VISUAL_SPEC.md`](./TIMELINE_WIDGET_VISUAL_SPEC.md) defines
  the state-reactive visual inserted into the existing working Widget.
- [`widget-visual.html`](./widget-visual.html) previews the `idle`, `working` and
  `speaking` states without replacing canonical Widget behavior.
- `timeline-widget-visual-idle-v1.png`, `timeline-widget-visual-working-v1.png`
  and `timeline-widget-visual-speaking-v1.png` are the three state baselines.
- [`timeline-universe-high-contrast-v1.png`](./timeline-universe-high-contrast-v1.png)
  is the deterministic high-contrast and reduced-motion desktop baseline.
- [`timeline-universe-keyboard-focus-v1.png`](./timeline-universe-keyboard-focus-v1.png)
  verifies roving keyboard focus across and between project timelines.
- The main concept supports Hungarian by default and English through
  [`index.html?lang=en`](./index.html?lang=en), without duplicating the screen.
- Decision, memory, remote-control and global utility surfaces use the same
  `?lang=en` preview contract through `timeline-subpage-localization.js`.
- [`timeline-universe-dashboard-en-v1.png`](./timeline-universe-dashboard-en-v1.png)
  is the English desktop baseline.
- [`timeline-universe-memory-v1.png`](./timeline-universe-memory-v1.png) is its
  browser-rendered desktop baseline.
- [`utility-center.html`](./utility-center.html) completes the detailed profile,
  personalization, theme, notification and connection PREVIEW panels.
- Its browser-rendered baseline remains an explicit approval gate and is listed
  under `pendingBaselines` in the theme manifest.
- [`ACCESSIBILITY_VISUAL_MATRIX.md`](./ACCESSIBILITY_VISUAL_MATRIX.md) closes the
  visual state, focus, contrast, motion and text-scaling acceptance contract.
- [`FINAL_VISUAL_HANDOFF.md`](./FINAL_VISUAL_HANDOFF.md) is the final scope,
  evidence and field-level integration handoff for Mac-Codi.

This direction is independent from `06-quiet-intelligence` and does not modify
Visual-Codi's active files.
