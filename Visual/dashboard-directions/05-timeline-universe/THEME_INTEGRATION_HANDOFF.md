# Timeline Universe — visual integration handoff

## Purpose

This package defines a Dashboard theme, not a Dashboard fork. Mac-Codi should
map the visuals field-by-field to the current canonical Presentation contracts.
The package must never replace live windows, Gateway behavior or Core-backed
data components at file level.

## Sources of truth

- `theme-manifest.json` — identity, tokens, screen and Widget-state registry;
- `TIMELINE_UNIVERSE_THEME_SPEC.md` — metaphor and visual rules;
- `FUNCTION_PARITY_MATRIX.md` — canonical function coverage;
- `TIMELINE_WIDGET_VISUAL_SPEC.md` — central Widget visual boundary;
- `utility-center.html` — profile, personalization, theme, notification and
  connection panel composition;
- `timeline-utilities.css` / `timeline-utilities.js` — visual treatment and
  PREVIEW-only interaction states for those panels;
- `ACCESSIBILITY_VISUAL_MATRIX.md` — state semantics, focus order and profile
  acceptance rules across every surface;
- `FINAL_VISUAL_HANDOFF.md` — completed visual scope and canonical takeover gate;
- shared contracts in the parent `dashboard-directions` directory.

## Integration boundary

### Theme may provide

- CSS variables and theme-specific component classes;
- background, surface, line, typography and state treatment;
- timeline layouts for compatible Dashboard data;
- the central Widget visual renderer for `idle`, `working`, `speaking`;
- high-contrast and reduced-motion overrides;
- localized labels that are not already canonical application strings.

### Theme may not replace

- `DashboardWidget` structure, controls or persistence;
- chat, provider and Gateway behavior;
- live Core-backed function windows;
- Policy, approval, execution or authorization logic;
- platform adapters, weather/location providers or their permission flow;
- canonical desktop/tablet/mobile availability decisions.

## Proposed adapter surface

```ts
type DashboardTheme = {
  id: "timeline-universe";
  tokens: ThemeTokens;
  surfaces: ThemeSurfaceRegistry;
  widgetVisual: (state: "idle" | "working" | "speaking") => ReactNode;
  accessibility: {
    highContrast: ThemeTokens;
    reducedMotion: boolean;
  };
};
```

This is a visual proposal, not a required implementation API.

## PREVIEW fixtures

All dates, temperatures, locations, confidence values, tasks, memories,
decisions and forecasts in the HTML concepts are fixtures. They must be replaced
only through canonical typed data contracts. Missing or stale live data must
render an explicit unavailable/stale state rather than silently falling back to
the fixture.

## Acceptance checklist

- [ ] No canonical function disappears after theme activation.
- [ ] Current working Widget behavior remains unchanged.
- [ ] Widget core reacts to all three canonical states.
- [ ] Clock, date, weather and location open their canonical surfaces.
- [ ] Connection, owner, theme and Widget entries remain interactive.
- [ ] Font size, density, motion, translucency, response voice and sound
      preferences map to canonical persisted settings rather than PREVIEW state.
- [ ] Notification and connection values come from their existing live sources;
      the utility concept contributes presentation only.
- [ ] Live Core-backed windows are not overwritten by PREVIEW components.
- [ ] Desktop full profile and remote tablet/mobile profiles remain distinct.
- [ ] Keyboard timeline navigation works with visible focus.
- [ ] High contrast passes without glow-only meaning.
- [ ] Reduced-motion contains no continuous timeline or Widget animation.
- [ ] Focus order and modal focus return match `ACCESSIBILITY_VISUAL_MATRIX.md`.
- [ ] HU/EN labels use canonical localization keys.
- [ ] Every fixture-derived field remains marked PREVIEW until replaced.
