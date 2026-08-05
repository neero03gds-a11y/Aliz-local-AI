# Living Architecture — simplified theme specification

**Status:** visual PREVIEW; no live data, navigation engine or Core wiring.

## Simplified metaphor

The Dashboard is a guided 3D building, not a freely navigable virtual world. A
central Atrium represents the current session and ALL-is-One conversation;
functional community spaces surround it and open canonical Dashboard windows.

Selecting a door starts one predefined camera move: zoom toward the door, turn
onto its viewing axis and reveal the room interior. There is no free orbit,
first-person walking, drag-to-look or user-controlled camera path. A persistent
return control restores the Atrium overview immediately.

## Room system

| Room | Canonical functions | Architectural signal |
| --- | --- | --- |
| Atrium | Overview, conversation, current session | central open light well |
| Studio | Projects, tasks, approvals | active work tables |
| Library | Memory, knowledge, capabilities | layered shelves and green light |
| Observatory | System view, monitors, activity | cool panoramic signal band |
| Connection Hall | Integrations, AI providers, connection | visible routes and permission doors |
| Workshop | Settings, personalization, theme tools | modular tool wall |
| Garage | Devices, remote platforms, vehicles, automation endpoints | wide technical light gate |
| Upper System Gallery | Core state, infrastructure, resources, services | protected system observatory and policy gate |
| Basement Archive | Backups, long-term logs, versions, quarantine | illuminated stair and controlled archive gate |

All rooms are public or collaborative functional spaces: Atrium, Studio,
Library, Observatory, Connection Hall, Workshop, Garage and Upper System Gallery. The theme never represents
bathrooms, bedrooms or other private domestic rooms. Rooms share the same
graphite-stone, warm-threshold and cool-system-light material world.

The Upper System Gallery visualizes system operation but never implies unrestricted
control. Modifying actions remain behind a labelled Core/Policy threshold and
use the canonical approval flow.

The Atrium may include a clearly labelled basement stair. It leads to archival
and recovery functions, never to hidden primary navigation. The stair is calm,
well lit and visibly permission-controlled rather than dark or threatening.

Rooms are discoverable from both the overview and the complete function rail.
No canonical function is available only through spatial memory.

## Canonical menu preservation

The original Dashboard menu remains primary, persistent and familiar. Its item
names, ordering, grouping, badges and availability follow the canonical shell;
the Living theme changes only material, light and focus treatment. Rooms, doors
and objects are optional secondary entry points to those same functions. They
must never rename, hide, reorder or replace the main menu.

Every Atrium doorway has a persistent architectural name plaque. The room name
is always visible; its short function summary appears on hover or keyboard
focus. Plaques are accessible, localizable HTML controls above the 3D render,
not text baked into the image.

Labels sit directly above their physical door or entrance and follow its local
perspective and light direction. They use widely spaced architectural lettering
applied directly to the wall or lintel, like the rendered `ARCHIVE` sign. They
have no card background, frame or detached plaque. Protected entrances pair the
name with a small architectural lock glyph.

## Visual language

`concept.png` is the mandatory style reference, not a fixed layout template.
Room arrangement and camera composition may vary, while material, lighting,
typography and embedded-interface treatment must remain recognizably identical.

- Background: near-black graphite stone.
- Active/data: cool cyan architectural light.
- Verified/stable: restrained emerald light.
- Attention/permission: warm gold doorway light.
- Danger/blocked: coral-red sealed threshold.
- Rooms are not framed like application cards; only opened functional windows
  receive strong boundaries.
- Thin floor-plan lines and material changes define rooms in the overview.

## Interaction

- Selecting a door runs a fixed zoom-and-turn transition and reveals its room.
- Camera destinations and durations are deterministic for every room.
- The user cannot orbit, pan, walk or freely rotate the camera.
- A persistent `Vissza az Átriumba` control skips or reverses the transition.
- Selecting a contained function opens the canonical movable window above the
  room scene; it does not start another navigation mode.
- Door state always includes text and geometry, not colour alone.
- Escape closes the topmost window and returns focus to the originating room.
- A linear list and command search expose the same functions.
- Hover/focus may reveal keyboard hints when the shared help mode is enabled.
- Reduced motion replaces zoom-and-turn with an immediate crossfade.

### Open and doorless spaces

Rooms without a concrete door remain in a restrained night-light state. Pointer
hover or keyboard focus raises only that room's architectural lighting. Click
starts the same deterministic zoom-and-turn camera transition and looks into
the room. Lighting is a discoverability cue, not a capability or live-state
claim.

## Interactive objects

Functions live inside meaningful room objects rather than floating menu cards:
shelves, cabinets, drawers, terminals, light tables, route maps, device lockers,
vehicle bays, gauges and protected machinery. `INTERACTIVE_OBJECT_MAP.md`
defines the complete object-to-function mapping and accessibility fallback.

Objects are thematic entry points only. They open canonical Dashboard windows
and never duplicate live logic, permissions or execution.

The existing ALL-is-One, AI provider, agent, capability, system environment,
tool, automation, security, relationship and storage components are placed
inside these room objects according to `LEGACY_COMPONENT_PLACEMENT.md`.

The final Atrium uses the exact ten-component inventory in
`ATRIUM_10_COMPONENT_PLAN.md`. Discovery and Atlantis are data-flow shuttles,
not component rooms.

The Living theme does not display those shuttles. Their data-flow meaning is
translated into the architectural running-light system specified in
`DATA_FLOW_LIGHT_SYSTEM.md`.

## Global context

Owner, theme, Widget, clock, date, weather, location and connection are visible
as architectural status markers along the top edge. Each remains a real button
and opens the shared detailed surface without leaving the plan.

## Window and chat behaviour

- The architectural plan remains clean until a canonical window opens above it.
- Windows can move, resize, dock, collapse and return through the Window Shelf.
- Chat is translucent, unframed in its resting state, occupies the lower-right
  area and grows upward while typing.
- Chat can close to the right and always retains a reachable reopen control.
- The Widget entry collapses the whole Dashboard into the existing canonical
  Widget; the theme supplies only its central visual.

## Holographic conversation layer

Speech and dictation use one room-independent projection system defined in
`HOLOGRAPHIC_CONVERSATION_SYSTEM.md`. Every projection is physically anchored
to the current room's glass, table, terminal or reading surface. Typography,
state colours, transcript behaviour and controls stay consistent across rooms.

## Responsive profiles

- Desktop: full floor plan and complete Dashboard functions.
- Tablet: simplified remote-control lobby with essential rooms only.
- Mobile: remote-control keys for chat, approvals, active task, environment and
  connection. No miniature building plan.

## Widget core visual

- `idle`: quiet central Atrium light with four dark room traces.
- `working`: light travels from the active room toward the Atrium.
- `speaking`: the Atrium light expands in restrained architectural rings.

No room names or redundant labels appear inside the compact Widget artwork.

## Acceptance gate

1. Full Dashboard function parity remains obvious without spatial exploration.
2. Every door has a fixed, reversible camera destination without free control.
3. Door/permission state survives greyscale and high contrast.
4. Global context utilities remain directly interactive.
5. Tablet/mobile remain remote controls rather than reduced desktop copies.
6. All visual data is labelled PREVIEW until canonical integration.
7. Every room belongs to the same material and lighting family.
8. Only community and functional spaces are represented.
