# Cognitive Landscape — theme specification

**Status:** visual PREVIEW; no live system data, learning claim or Core wiring.

## Theme idea

Cognitive Landscape turns reasoning into a legible terrain. Verified facts are
stable elevated plateaus, hypotheses are translucent formations, uncertainty is
visible fog, conflicts form warm fault lines and the proposed answer appears as
a distinct synthesis basin. The user can inspect why an answer exists without
mistaking a visual relationship for verified causality.

## Desktop composition

- A wide central reasoning terrain replaces the ordinary content grid.
- The left edge contains the complete canonical function rail without a visual
  divider; labels remain readable over the landscape.
- The top context band carries owner, theme, search, time, date, weather,
  location, connection and Widget entry without a framed header.
- Evidence sources enter from the left, pass through claims and hypotheses, and
  converge on the proposed synthesis at the right.
- A floating evidence inspector is the only strongly bounded surface.
- Chat floats translucently from the lower-right and grows upward while typing.
- Open function windows float above the terrain and may be moved, resized,
  docked, collapsed and restored through the canonical window system.

## State language

| Meaning | Geometry | Colour | Required label |
| --- | --- | --- | --- |
| Verified fact | solid faceted plateau | emerald | VERIFIED / ELLENŐRZÖTT |
| Evidence | small anchored source node | cyan | SOURCE / FORRÁS |
| Hypothesis | translucent contour | blue-violet | HYPOTHESIS / HIPOTÉZIS |
| Uncertainty | dotted fog field | neutral blue | UNCERTAINTY / BIZONYTALANSÁG |
| Conflict | split fault line | coral | CONFLICT / ELLENTMONDÁS |
| Proposed synthesis | open luminous basin | pale gold | PROPOSED / JAVASOLT |
| Missing data | hollow break in terrain | neutral | UNAVAILABLE / NEM ELÉRHETŐ |

Confidence is always written as text and percentage. Size, light or opacity may
support meaning but never replace the explicit value and provenance.

## Core visual tokens

```css
--cl-bg: #05080e;
--cl-surface: rgba(12, 18, 29, .82);
--cl-text: #edf4f4;
--cl-muted: #72818c;
--cl-cyan: #70d8dd;
--cl-verified: #78d2a4;
--cl-hypothesis: #8a86e8;
--cl-proposed: #e6cc8b;
--cl-conflict: #ef796f;
--cl-line: rgba(170, 197, 206, .17);
--cl-window-radius: 20px;
```

The visual world is mineral, atmospheric and calm. It must not resemble a
neon network diagram or make unverified reasoning appear mechanically certain.

## Interaction rules

- Selecting a formation reveals provenance, confidence and permissions.
- A Fact / Hypothesis / Uncertainty filter changes emphasis, not source data.
- Enter opens the focused formation; Escape closes the topmost inspector.
- Keyboard arrow keys move among related formations using the same relationship
  order shown in the linear accessible view.
- Hover/focus reveals short keyboard hints above controls when enabled.
- Reduced motion removes drifting fog and contour travel.
- PREVIEW formations may be inspected but never approved or executed.

## Context and responsive profiles

- Clock, date, weather and location are real top-level buttons and open the
  shared focused panels without leaving the landscape.
- Desktop receives the complete Cognitive Landscape theme.
- Tablet receives a simplified evidence/answer remote-control profile.
- Mobile receives approvals, chat, essential states and a combined environment
  control; it does not receive the full reasoning terrain.
- Tablet/mobile do not claim reasoning or learning activity beyond verified
  Core snapshots supplied during later integration.

## Widget visual

The canonical Widget keeps all existing structure and behaviour. This theme
will provide only a compact central terrain visual:

- `idle`: one quiet verified plateau and a dim synthesis basin;
- `working`: evidence light travels toward the basin;
- `speaking`: the basin responds with restrained concentric contours.

No extra labels are drawn into the central artwork.

## Acceptance gate

1. Every canonical desktop function remains discoverable.
2. Facts, hypotheses, uncertainty and proposals survive greyscale inspection.
3. Provenance and confidence remain explicit text.
4. HU/EN labels fit at 130% preview scaling.
5. Reduced motion and high contrast preserve all meaning.
6. Every fixture is marked PREVIEW and never presented as live cognition.
7. Mac-Codi integrates visual fields without replacing live Core components.
