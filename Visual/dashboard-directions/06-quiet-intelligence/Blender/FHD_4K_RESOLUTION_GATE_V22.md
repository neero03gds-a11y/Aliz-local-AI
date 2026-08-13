# Quiet Intelligence — Full HD live master and 4K quality gate v22

Status: `canonical_visual_base_selected_resolution_gate_open`

## Decision implemented

- Live/animated master: 1920 x 1080.
- Static detail and visual-regression gate: 3840 x 2160.
- V21 and V20 remain unchanged historical baselines.

## Measured Windows result

- Blender 5.2.0 LTS, Windows build and render only.
- Particle field: 118,688 independently depth-reactive cells.
- Source aperture: 431 coherent samples.
- Layer counts: ivory 71,400; gold 9,443; cyan 6,990; fog 30,855.
- Full HD frame-1 render completed successfully.
- 4K frame-1 quality-gate render completed successfully.
- Both renders use the same master, camera, geometry, particle field and state.

## Visual result

- Full HD preserves the canonical asymmetric cusp, gold input arc and cyan descending refraction edge.
- 4K resolves the fine particle texture more clearly without moving the silhouette or changing the light path.
- No flat glow or replacement raster is introduced; the field remains independently depth-reactive.
- Gábor a v22 központi Full HD identitásformát kanonikus vizuális alapnak
  jelölte ki. Ez nem a teljes Quiet Intelligence világ, a 4K minőségi kapu,
  az animáció vagy az integráció végleges személyes elfogadása.

## Files

- `quiet_intelligence_pixel_particle_master_fhd_v22.blend`
- `assets/pixel-field-v18/quiet_field_fhd_v22.bin`
- `assets/pixel-field-v18/quiet_slit_fhd_v22.csv`
- `scripts/extract_quiet_field_fhd_v22.py`
- `scripts/build_quiet_pixel_master_fhd_v22.py`
- `scripts/build_fhd_master_v22.ps1`
- `scripts/render_fhd_and_4k_v22.py`
- `scripts/render_fhd_and_4k_v22.ps1`
- `renders/resolution-gates-v22/quiet_fhd_live_v22.png`
- `renders/resolution-gates-v22/quiet_4k_quality_gate_v22.png`

## Next gate

Ezt a source-aperture / gold-scatter / cyan-refraction nyelvtant kell továbbvinni
a Quiet menühelyekre és felületekre. Minden helyen külön, igazított és
akadálymentes élő szövegréteg szükséges. A v26 menüfény-prototípus személyes
vizuális kapuja, valamint a hat animált állapot teljesítménymérése még kötelező,
mielőtt a Full HD master production-ready állapotot kaphat.

## Boundaries

- Branch: `codex/windows-quiet-intelligence-blender`.
- No Git add, commit, push or merge.
- No Core, Alpha, Presentation, Distribution, Dashboard Shell, Digital Ocean or other theme modifications.
