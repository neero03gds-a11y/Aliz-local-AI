# Timeline Universe — final visual handoff

**Package version:** `1.0.0-visual`
**Status:** visual implementation complete; ready for Mac-Codi field-level integration
**Scope:** `Visual/dashboard-directions/05-timeline-universe` only

## Completed visual scope

- Full desktop Dashboard composition with the complete canonical function rail.
- Past / verified present / possible future timeline language.
- Decision branches, consequence comparison and explicit user gates.
- User-controlled memory and evidence history with provenance and revocation UI.
- Loading, empty, stale, offline and error state language.
- Clock, calendar, weather and location context surfaces.
- Profile, font scale, density, translucency, motion, voice and sound controls.
- Theme selection, theme addition entry and active palette treatment.
- Notification timeline, connection state and device-state panels.
- Tablet and mobile remote-control profiles with a combined environment sheet.
- Canonical Widget core artwork for `idle`, `working` and `speaking` without
  replacing Widget structure or behaviour.
- HU and EN preview strings on overview, decisions, memory, data states, remote
  control and global utilities.
- High-contrast, reduced-motion, keyboard timeline and non-colour state rules.
- Function parity, accessibility matrix and integration boundary documentation.

## Canonical integration boundary

Mac-Codi integrates this package field-by-field. The visual sources must not be
copied over live Core-backed Presentation components at file level.

The package intentionally contains no:

- Core or Gateway wiring;
- provider/model execution logic;
- live weather, location, device or system telemetry;
- persistence implementation;
- authorization, approval or external-action execution;
- replacement for the canonical Dashboard Widget shell.

All sample content remains labelled PREVIEW until a canonical live contract
supplies the value.

## Required integration checks

1. Preserve all live Core-backed windows and their typed data sources.
2. Map the theme tokens and component treatments, not whole PREVIEW files.
3. Keep provider/model choice in the canonical AI Providers settings surface.
4. Persist personal settings through the existing settings contract.
5. Preserve current Widget drag, collapse, chat, dock and persistence behaviour.
6. Insert only the Timeline core artwork into the existing Widget visual slot.
7. Use canonical localization keys in place of the preview text dictionaries.
8. Bind accessibility settings to platform and user preferences.
9. Keep tablet/mobile as remote-control profiles, not full Dashboard copies.
10. Replace every PREVIEW fixture only when a verified live source is available.

## Evidence registry

The registered visual baselines are listed in `theme-manifest.json`. The new
global-utilities composition is complete in code; its screenshot remains listed
as a capture-only evidence task because the current secure browser environment
does not permit opening local files. This does not block field-level integration,
but the image must be captured before final visual acceptance.

## Ownership after handoff

- Visual theme source and visual corrections: Dashboard-Codi / Visual scope.
- Canonical Dashboard integration and live contracts: Mac-Codi.
- Final product acceptance: user.
