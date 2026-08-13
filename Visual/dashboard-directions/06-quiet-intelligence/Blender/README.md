# Quiet Intelligence Blender — kanonikus vizuális checkpointok

Ez a könyvtár a Quiet Intelligence rétegezett Blender-forrásainak kanonikus
átadási területe. A teljes történeti iterációs sor helyben megmaradhat, de a Git
csak a jelenlegi vizuális alapot és a következő technikai checkpointot őrzi.

## Kanonikus állapot

- `quiet_intelligence_pixel_particle_master_fhd_v22.blend` — Gábor által
  kijelölt Full HD vizuális alap;
- `quiet_intelligence_concept_markers_fhd_v26.blend` — legfrissebb,
  concept-derived menüfény-prototípus, személyes review előtt;
- Core-, Alpha-, Presentation- és élő UI-integráció nincs.

A v22 alap kijelölése nem jelenti a teljes Visual World végleges személyes
elfogadását. A v26 nem elfogadott látvány, hanem reprodukálható technikai alap.

## Újraépítés

PowerShellből, ebből a könyvtárból:

```powershell
.\scripts\build_fhd_master_v22.ps1
.\scripts\render_fhd_and_4k_v22.ps1
.\scripts\build_and_render_concept_markers_v26.ps1
```

Az elfogadási és továbbhaladási határt a
`FHD_4K_RESOLUTION_GATE_V22.md` és a
`CONCEPT_DERIVED_MARKERS_V26_HANDOFF.md` rögzíti.

Status: `v22_canonical_base_v26_pending_personal_review`.

Core-, Alpha-, Presentation-, Distribution-, Digital Ocean- vagy Dashboard
Shell-integráció nem tartozik ebbe a könyvtárba.
