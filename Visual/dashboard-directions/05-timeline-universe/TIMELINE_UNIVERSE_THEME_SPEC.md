# Timeline Universe — theme specification

**Status:** visual PREVIEW, no live system data and no Core wiring.

## Theme idea

Timeline Universe treats time as the primary spatial material of the Dashboard.
Memory sits to the left, the verified present is anchored by a cyan NOW line,
and plans, decisions and forecasts extend to the right. It is not a calendar:
it is a visual model of how past evidence, current state and future choices are
connected.

## Desktop composition

- Narrow left navigation rail for global system areas.
- Quiet top status line with theme name, PREVIEW state and local connection.
- Main surface dominated by a horizontal past–now–future axis.
- Project streams use events, completed milestones, decisions, dependencies and
  predicted outcomes as distinct marks.
- Selecting a decision opens a right-side consequence inspector.
- Chat remains a translucent command surface in the lower-right corner.
- The top context strip exposes clock, date, weather and location. Each item
  opens its own focused utility panel instead of navigating away from the
  timeline.
- Functional windows may float above the timeline, but only the windows receive
  explicit borders.

## State language

| Meaning | Token | Visual treatment |
| --- | --- | --- |
| Verified/completed | `verified` | emerald ring and check |
| Present/system focus | `now` | luminous cyan line and core |
| Pending decision | `decision` | amber diamond and restrained glow |
| Dependency | `dependency` | neutral square and thin connector |
| Forecast | `forecast` | blue ring and dashed continuation |
| Risk/blocked | `risk` | warm coral, never used decoratively |
| Fixture-only data | `preview` | explicit PREVIEW label |

No future prediction may be presented as fact. Forecast nodes always show
confidence and source status.

## Core tokens

```css
--tu-bg: #020a10;
--tu-surface: rgba(7, 20, 29, .82);
--tu-surface-strong: #071721;
--tu-line: rgba(140, 185, 202, .19);
--tu-text: #e9f7fa;
--tu-muted: #69838d;
--tu-cyan: #41e5f5;
--tu-blue: #459cff;
--tu-amber: #ffbd38;
--tu-emerald: #4fe39d;
--tu-risk: #ff756f;
--tu-radius-window: 18px;
--tu-radius-control: 10px;
```

Typography uses a neutral grotesk system stack. Headings are light and spacious;
labels are uppercase with generous tracking. Body text must remain at least
14 px in production desktop layouts.

## Interaction rules

- Timeline zoom changes Day / Month / Year density, not text size.
- Keyboard arrows move between neighboring timeline events.
- Left/Right moves within a project stream; Up/Down preserves the nearest event
  position while moving between project streams. Roving `tabindex` keeps the
  timeline a single stop in the global tab order.
- Enter opens the event or decision inspector; Escape closes it.
- The NOW command recenters the current moment.
- Reduced-motion removes axis travel, node pulses and panel transitions.
- PREVIEW decisions may be inspected but never executed.
- Clock, calendar, weather and location fixtures are always labeled PREVIEW;
  real location access requires an explicit platform permission during later
  integration.

## Tablet and mobile

Timeline Universe is a full desktop theme. It is not part of the initial mobile
remote-control theme set.

- Tablet remote profile may use a simplified vertical Now / Next / Later list.
- Mobile remote profile receives only a compact activity timeline and approval
  queue, without the spatial universe or forecast canvas.
- Forecast editing, dense dependency inspection and multi-project comparison are
  desktop-only.

## Accessibility

- Every color state also has a unique shape and text label.
- A linear text view describes all project streams and dependencies.
- Focus rings use cyan plus a 2 px outer contrast boundary.
- High-contrast mode removes glow and strengthens connectors.
- The browser PREVIEW exposes the deterministic high-contrast profile through
  `?accessibility=high` for visual acceptance and reduced-motion inspection.
- Forecast confidence is written as text; it is never encoded only by opacity.

## Acceptance gate

1. Desktop overview composition approved.
2. HU and EN labels fit without truncating critical state text.
3. Keyboard and linear timeline navigation demonstrated.
4. Reduced-motion and high-contrast variants documented.
5. All fixtures marked PREVIEW.
6. Only after visual approval may Mac-Codi map the theme to live contracts.
