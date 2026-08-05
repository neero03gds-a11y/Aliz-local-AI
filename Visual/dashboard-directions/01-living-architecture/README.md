# 01 — Living Architecture

**Status:** active visual development — simplified architectural system.

Latest saved status and continuation point:
`WORK_STATUS_2026-08-03.md`.

**Canonical visual reference:** `concept.png`. Its material, lighting,
typography and architectural interface language define the theme. Layout may
vary. `living-atrium-3d-v1.png` remains the current Atrium base and every later
room render must visibly belong to the same world as the reference.

`living-atrium-3d-v2-archive.png` is the active Atrium version. It physically
includes the illuminated `ARCHIVE` basement stair rather than representing it
only as an interface hotspot.

`living-atrium-3d-v3-labeled.png` is the active labelled Atrium. Room names and
lock glyphs are physically rendered into walls and lintels; HTML provides only
invisible accessible interaction hotspots.

`living-atrium-3d-v4-core-room.png` is the active corrected Atrium. CORE is a
separate recessed glass room in the lower-right architecture, not a floor object
or reflection.

`living-atrium-3d-v5-levels.png` is the active level-corrected Atrium: MEMORY
and RELATIONSHIPS occupy the upper floor; PROJECTS, OPERATIONS and GARAGE remain
at ground level; ARCHIVE, CORE and MACHINE ROOM belong to the protected lower
technical level.

`living-atrium-3d-v9-dual-pillars.png` is the active authoritative Atrium
render. It contains exactly the ten final component destinations and uses
architectural running light instead of shuttles. Neither central side pillar
contains a baked-in lamp. The left pillar carries vertical clickable light
icons for owner/settings, search and Widget; the right pillar carries time,
date, location and weather without duplicating them in a header.

Atrium room discovery uses one pixel-identical brightened copy of this source
render rather than separately scaled crops or CSS glow blobs. Interior masks,
the base render and all ten hit areas share one clipped 16:9 cover plane. This
prevents hover jumps and screen overflow after resize; the Storage mask starts
inside the stairwell and explicitly excludes the Atrium floor.

`room-ai-providers-doorway-v3-holographic-menus.png` is the active full doorway-view room render.
The Atrium camera approaches the AI Providers entrance before crossfading into
this high-detail interior. Four holographic menu sheets rise from physical
emitters in the central routing table, while the surrounding racks and monitors
remain secondary diagnostic equipment.
Their digital submenus appear on the selected holographic sheet;
canonical windows only open after a submenu action requires one.
The submenu names remain legible on the physical displays. Hover produces a
short light flash; selection runs a fixed camera close-up and then opens that
same surface as a navigable full digital display with a dedicated room-return
control.

`room-capabilities-library-doorway-v7-readable-function-wall.png` is the active Capability
Library render. The canonical `KOMMUNIKÁCIÓ`, `ALKALMAZÁSVEZÉRLÉS`,
`DOKUMENTUMKEZELÉS` and `ÖNÁLLÓ AUTOMATIZÁLÁS` function labels are rendered
directly onto four large recessed bays in a readable two-by-two arrangement on the front-facing rear
wall; the side walls remain bookshelves. The HTML layer contains no visible
duplicate text and is anchored to the exact rendered 16:9 image plane, so
resize/cropping cannot detach hover light from a bay. The opened display
materializes from that bay's own transform origin and retains its cyan glass, scan-line,
grid, chamfer and edge-light language instead of becoming a generic window.

System domains become connected rooms. Doors represent permissions, levels
represent information depth and environmental changes communicate system state.

Best for: immersive navigation and a strong, memorable spatial identity.

## Simplified direction

The approved direction is a guided 3D building without free camera control. One
central Atrium is surrounded by functional community spaces. Selecting a door
runs a fixed zoom-and-turn camera transition to its viewpoint and reveals the
room's work surface. Canonical Dashboard windows open above this world.

- `LIVING_ARCHITECTURE_THEME_SPEC.md` defines the simplified metaphor.
- `FUNCTION_PARITY_MATRIX.md` maps every canonical Dashboard function.
- `index.html` and `living-architecture.css` contain the first desktop PREVIEW.
- `living-atrium-3d-v1.png` is the first genuine rendered 3D Atrium environment;
  accessible HTML controls remain a separate interaction layer above it.
- `INTERACTIVE_OBJECT_MAP.md` places functions into shelves, drawers, cabinets,
  terminals, tables, device lockers, vehicle bays and protected machinery.
- `HOLOGRAPHIC_CONVERSATION_SYSTEM.md` defines the unified surface-anchored
  speech, dictation, transcript and response projection used in every room.
- `LEGACY_COMPONENT_PLACEMENT.md` relocates the established orbital components
  into rooms, objects and local holographic models without changing Blender.
- `ATRIUM_10_COMPONENT_PLAN.md` is the authoritative ten-destination Atrium
  layout: Storage in the Basement, ALL-is-One in the central hologram, AI
  Providers in the Server Room and Security in a wall safe.
- `DATA_FLOW_LIGHT_SYSTEM.md` replaces orbital shuttles with directional running
  light embedded into floors, walls, glass routes and stair rails.
- `PHYSICAL_INTERACTION_GRAMMAR.md` requires every room to derive labels,
  hover, motion, camera, submenu material and navigation from the selected
  physical object instead of reusing a generic overlay.
- `theme-manifest.json` records the safe visual boundary.
