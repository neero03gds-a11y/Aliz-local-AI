# Shared context utilities contract

**Scope:** every ALL-is-One Dashboard theme.

Every theme must expose the same contextual utility group. The visual treatment
may change with the theme, but the information, behavior, accessibility and
privacy rules remain consistent.

## Required top-level items

1. **Clock** — current time and timezone.
2. **Date** — localized date and short calendar status.
3. **Temperature/weather** — current temperature and condition.
4. **Location** — the location profile used by time and weather services.

Each item is a real button, not decorative text. Selecting it opens the matching
focused panel without leaving the current Dashboard context.

## Required panels

### Clock

- world clock;
- alarms;
- timer and stopwatch entry points;
- 12/24-hour format and timezone settings.

### Calendar

- month/day view;
- current-day timeline;
- upcoming events;
- new-event and full-calendar entry points.

### Weather

- current condition and feels-like temperature;
- precipitation, wind and humidity;
- hourly and multi-day forecast;
- managed weather locations.

### Location

- active location profile and timezone;
- city-level/manual versus precise/automatic mode;
- location source and data-route disclosure;
- location and privacy settings.

## Shared behavior

- Only one context panel may be open at a time.
- Clicking the active item, its close control or pressing Escape closes it.
- Keyboard focus moves into the opened panel and returns to its trigger on close
  in the canonical implementation.
- Panels overlay the Dashboard without rearranging the primary workspace.
- Minden támogatott macOS, Windows és Linux desktop kompozícióban mind a négy
  funkció elérhető. Kisebb desktop ablakban közös kompakt környezeti gombba
  rendezhetők, de egyik funkció sem veszhet el.
- Offline, loading, unavailable and permission-denied states are mandatory.

## Data and privacy

- Fixture-based concepts say `PREVIEW` and may not imply live weather or GPS.
- Precise location is off by default and requires explicit platform permission.
- Manual city selection must remain available without precise location access.
- Location history is not implied or stored by the visual theme.
- Weather source, update time and stale state must be available in the detailed
  panel when live integration is added.

## Theme rule

Themes may change shape, material, motion, typography and placement within the
header, but must not remove or rename the four capabilities. State meaning and
privacy language remain stable across every theme.
