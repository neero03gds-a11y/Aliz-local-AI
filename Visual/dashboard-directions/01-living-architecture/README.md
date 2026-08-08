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

`living-atrium-3d-v10-hungarian-room-signs.png` is the active authoritative
Atrium render. It contains exactly the ten final component destinations, uses
Hungarian architectural room lettering throughout, and places `FŐMENÜ` on the
perspective-aligned facade beam below the upper-right navigation room. It uses
architectural running light instead of shuttles. Neither central side pillar
contains a baked-in lamp. The left pillar carries vertical clickable light
icons for owner/settings, search and Widget; the right pillar carries time,
date, location and weather without duplicating them in a header.

Atrium room discovery uses one pixel-identical brightened copy of this source
render rather than separately scaled crops or CSS glow blobs. Interior masks,
the base render and all ten hit areas share one contained 16:9 plane. This
keeps the complete image visible and prevents hover jumps or screen overflow
after resize; the Storage mask starts
inside the stairwell and explicitly excludes the Atrium floor.

The canonical Dashboard rail inhabits the free upper-right Atrium room beside
Relationships. The room lights locally on hover, then uses the same fixed
camera zoom and doorway-view entry as the other rooms. Inside, a physical
rear-wall directory preserves the canonical order, scrolls vertically, and
switches the complete interface between Hungarian and English. Hungarian is
the default; the choice persists locally. The Gábor, Search and Widget light
controls remain on the left pillar.

`room-main-menu-gallery-doorway-v1.png` is the active doorway render for this
navigation room. All thirteen canonical entries inhabit the rear wall itself;
no floating menu panel is used.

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
materializes from that bay's own transform origin and retains its cyan glass,
scan-line, grid, chamfer and edge-light language instead of becoming a generic
window.

`room-tools-workshop-doorway-v1.png` is the active Tools Workshop render. Six
canonical personalization groups inhabit physical cabinets, drawers and racks.
Hover lights the source object; selection extracts a drawer and reveals a
stored tablet, sample book, mechanism card or notebook before navigation.

`room-agents-coordination-doorway-v1.png` is the active Agents Coordination
Room render. The status wall, central assignment table and protected permission
cabinet expose only factual PREVIEW views. Hover lights the physical source;
selection extracts a matching identity card, task folio or sealed ledger.

`room-automation-garage-doorway-v1.png` is the active Automation Garage render.
Automations inhabit a control rack, schedules a mechanical timeline workbench,
and approvals a protected service bay. Each object lights locally and extracts
its own PREVIEW control surface without initiating a live operation.

`room-relationships-gallery-doorway-v1.png` is the active Relationships Gallery
render. Integrations inhabit the left portal wall, the central physical table
holds the relationship map and data routes, while applications, devices and
protected permissions occupy the right wall. Hover light follows each physical
surface; selection opens a matching cyan architectural information surface.

`room-system-environment-gallery-doorway-v1.png` is the active System
Environment Gallery render. Resource instruments, verified system state,
monitors, service racks and diagnostics each occupy a distinct physical
surface. Hover illumination uses a pixel-identical image layer clipped to the
perspective of the selected object rather than a synthetic rectangular glow.

`room-storage-basement-shelving-doorway-v2-readable-signs.png` is the active Storage Basement
render. Archive, backups, versions, retention, logs and quarantine inhabit
separate Salgó shelf bays and indexed box groups; recovery has a dedicated rear
workbench. The seven physical signs are enlarged for normal dashboard viewing.
Every hover light is clipped from a pixel-identical room image directly to the
selected sign plaque, not to the complete shelf bay.

`room-security-vault-doorway-v1.png` is the active Security Vault render.
Policy, permissions, privacy and the read-only audit ledger occupy four
protected physical compartments. Large Hungarian plaques remain readable at
Dashboard scale; hover light is clipped directly to each plaque.

`room-all-is-one-hologram-idle-v2.png` is the active central ALL-is-One idle
view. Only the central presence, shared request input and three small emitter
icons remain visible. State, transcript or session rises individually from the
same floor emitter after selection; conversation needs no separate panel.
Provider and model selection never appear in this surface.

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
