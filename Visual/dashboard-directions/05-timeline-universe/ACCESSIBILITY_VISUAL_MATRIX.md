# Timeline Universe — accessibility visual matrix

This matrix covers the visual theme package only. Mac-Codi maps every row to
the canonical component behavior and live data contracts during integration.

## State language

| Meaning | Colour | Required non-colour signal | Motion rule | Text equivalent |
| --- | --- | --- | --- | --- |
| Verified | green | check mark inside a circle | none | Verified / Ellenőrzött |
| Current | cyan | solid core and NOW marker | soft pulse; static in reduced motion | Current / Most |
| Decision | amber | diamond geometry | none | Decision / Döntés |
| Forecast | blue | outlined circle and dashed continuation | directional drift; static in reduced motion | Forecast / Előrejelzés |
| Warning | amber | triangle or exclamation mark | none | Warning / Figyelmeztetés |
| Error | red | cross and explicit error heading | no flashing | Error / Hiba |
| Offline | neutral | disconnected label and broken route | none | Offline / Kapcsolat nélkül |
| Loading | cyan-neutral | progress geometry and loading label | restrained rotation; static placeholder in reduced motion | Loading / Betöltés |

Glow is decorative and may never be the only indication of state.

## Surface matrix

| Surface | Keyboard order | Visible focus | Screen-reader landmark | Reduced-motion expectation | High-contrast expectation |
| --- | --- | --- | --- | --- | --- |
| Main timeline | header → rail → range → timeline nodes → inspector → chat | cyan double ring | `main`, navigation, timeline node labels, inspector aside | no pulse or track drift | solid boundaries and state shapes |
| Context utilities | trigger → close → tabs/content → actions | high-contrast outline | expanded trigger and named panel | static clock/weather art | readable values without translucency |
| Decision branches | global header → local rail → view controls → branch nodes → comparison | amber/cyan ring by meaning | branch map label and named comparison panel | projected paths remain static | branches use line style plus labels |
| Memory/evidence | filters → memory items → inspector rights → chat | cyan ring | memory timeline and selected-item inspector | no timeline entrance motion | evidence states keep icons and words |
| Data-state lab | state selector → retry/details | state-neutral focus ring | explicit loading/empty/stale/offline/error headings | loading becomes static progress label | state text and control boundaries remain visible |
| Remote control | header → cards → safety → chat → bottom navigation | cyan solid outline | remote-control main and environment sheet | no continuous status pulse | cards have opaque background and borders |
| Environment sheet | close → four tabs → active content → action | active-tab underline plus focus ring | labelled sheet, `aria-pressed` tab state | sheet appears without slide animation | opaque sheet and clear selected tab |
| Global utilities | top tabs → local tabs → current panel controls → actions | cyan double ring | named settings navigation and current panel | switches move instantly | controls and value labels remain explicit |
| Widget core visual | canonical Widget controls own focus | provided by canonical Widget | state name belongs to canonical Widget | all orbit animation stops | core silhouette and state geometry remain distinct |

## Personalization bounds

- Font scaling preview range: 90–130%; canonical integration must reflow rather
  than clip controls at 130%.
- Density may change spacing, never target size below 44 × 44 CSS pixels on
  touch profiles.
- Translucency has an opaque fallback; content contrast must not depend on the
  background image.
- Response voice selection must expose the platform voice name as text and must
  not auto-play during keyboard navigation.
- Reduced motion overrides theme motion even when a saved theme profile requests
  animation.
- High contrast overrides decorative palette choices while preserving the
  selected theme identity through geometry and typography.

## Acceptance gate

- [ ] All interactive elements are reachable without pointer input.
- [ ] Focus is never hidden behind chat, inspector, bottom sheet or Window Shelf.
- [ ] Opening a panel moves focus into it; closing returns focus to its trigger.
- [ ] Escape closes only the topmost dismissible surface.
- [ ] Every icon-only control has a localized accessible name.
- [ ] HU and EN labels remain usable at 130% font scale.
- [ ] State meaning survives greyscale and forced/high-contrast profiles.
- [ ] `prefers-reduced-motion` and the personal reduced-motion setting both stop
      continuous theme animation.
- [ ] Tablet/mobile touch targets meet the 44 × 44 CSS-pixel minimum.
- [ ] No PREVIEW fixture is announced as live or verified Core data.
