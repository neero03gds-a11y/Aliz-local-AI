# Digital Ocean — Layered World decomposition manifest

Status: `production_method_approved_personally | source_mask_gate_personally_accepted | v15_mapping_gate_active`

Canonical visual target:
`Blender/References/digital-ocean-v1-textured-target-v1.png`

The target is a visual reference, not geometric ground truth. Geometry hidden in
the reference is documented artistic reconstruction.

## Locked composition

- Aspect ratio: 1688:932 (`1.8111588`).
- Camera: elevated oblique view, wide horizontal composition.
- Primary focus: warm central Core island.
- Secondary focus: seven cooler domain islands.
- Foreground: real bathymetric shelf and downward cliff.
- Background: continuous dark ocean fading into distance.

## Layer stack

| ID | Layer | Blender collection | Independent proof |
|---|---|---|---|
| L01 | Terrain architecture | `LW_TERRAIN` | terrain-only render + concept comparison |
| L02 | Luminous microstructure | `LW_MICROSTRUCTURE` | mask + microstructure-only render |
| L03 | Water | `LW_WATER` | water-only and terrain+water renders |
| L04 | Submerged energy network | `LW_ENERGY_NETWORK` | network-only and occlusion proof |
| L05 | Atmosphere | `LW_ATMOSPHERE` | atmosphere-only and depth proof |
| L06 | Composite | all collections | concept-vs-final comparison |

## L01 — Terrain architecture

- One continuous seabed, never an empty black plane.
- Eight surface islands total: one Core plus seven domain islands.
- Organic radial profiles with correlated terraces; no stacked-disc geometry.
- Soft shelf transitions around every island.
- Foreground shelf terminates in a real cliff with reconstructed hidden depth.
- Backside and underwater forms are artistic reconstruction, recorded as such.

## L02 — Luminous microstructure

- Separate point/curve layer following the terrain normals and height.
- Density driven by slope, terrace bands, coast distance and focus hierarchy.
- Warm champagne/amber only on Core focal areas.
- Cyan/green on domain islands; ivory only at rare peaks.
- Does not replace terrain geometry.

## L03 — Water

- Separate water level above the seabed.
- Dark transmission/refraction, fine normal structure and depth coloration.
- Foreground waterfall over the L01 cliff.
- Separate spray, mist and lower water mass fading into atmosphere.

## L04 — Submerged energy network

- Curves exist in three-dimensional water volume.
- Few primary branches, finer secondary branches, locally fading ends.
- Actual occlusion by terrain and water; brightness fades with depth.
- Pulse particles are separate from the static channel geometry.

## L05 — Atmosphere

- Distance fog and underwater haze are independent volumes/layers.
- Foreground, midground and background contrast are deliberately separated.
- Above-water and underwater particles use different density and color rules.

## L06 — Composite

- Camera and aspect ratio remain locked after L01 acceptance.
- Every layer remains independently switchable.
- Every gate provides layer-only proof and a concept comparison.
- Animation begins only after the static composite is personally accepted.

## Naming and preservation

All new artifacts live under `Blender/LayeredWorld/`. Historical v1/v2/v3
scripts, masters, renders and reviews are immutable baselines.

## Reuse and acceptance boundary — 2026-08-14

- `PERSONALLY_ACCEPTED_REUSED`: the UI-free accepted visual target, the
  eight-surface-island information architecture, the visibly stepped but
  organic terrace character, and the v14 six-layer source-mask proof direction.
  These cannot be redrawn into generic substitutes.
- `TECHNICAL_ONLY`: v12 locked camera/geometry/water and its reproducible build
  assets. They may support measurement but are not final visual truth.
- `REJECTED`: v13 and v13b as canonical visual directions. They remain immutable
  evidence of failed whole-crop projection.
- `NEW_PENDING_REVIEW`: the separate v15 locked-camera 2.5D/3D mapping of the
  personally accepted v14 layers and its concept/current comparison.

## Source-mask proof gate

The locked layer extraction order is:

1. bathymetric seabed and foreground cliff;
2. stepped island terrain architecture;
3. water surface and waterfall region;
4. fog/depth veil;
5. surface and submerged energy/data network;
6. emissive point field and shoreline transitions.

Each mask must be derived from accepted concept pixels, remain individually
switchable, and be accompanied by a reconstruction/contact-sheet proof plus
coverage/overlap measurements. Animation is forbidden until the static locked
camera composite is measurably concept-faithful and personally accepted.

## Source-mask proof result — v14 / 2026-08-14

Status: `personally_accepted_source_mask_proof`

Reproducer:
`Blender/LayeredWorld/Scripts/extract_concept_source_layers_v14.py`

Output root:
`Blender/LayeredWorld/SourceTextures/v14/concept-layers/`

The six independently switchable allocations are:

1. `bathymetry_cliff`;
2. `island_terrain`;
3. `water_waterfall`;
4. `fog_depth_veil`;
5. `energy_data_network`;
6. `emissive_points_shore`.

Proof artifacts:

- `concept-source-layer-contact-sheet.png`;
- `concept-source-reconstruction.png`;
- `concept-vs-source-layer-reconstruction.png`;
- `source-layer-metrics.json`;
- six grayscale masks, six source-RGBA layers and six premultiplied previews.

Measured result:

- dimensions: `1688×932`;
- substitute texture generation: `false`;
- mask-sum maximum absolute error: `4.440892098500626e-16`;
- reconstructed-source MAE/RMSE: `0.0 / 0.0` in 8-bit RGB;
- source and reconstruction pixels: byte-value identical after decoding.

The exact reconstruction proves lossless source allocation, not semantic
ground truth. The alpha masks are documented screen-space estimates; they do
not reveal hidden-side geometry. Gábor personally accepted the v14 visual
direction and source-mask proof on 2026-08-14. The future v15 2.5D/3D mapping
remains `NEW_PENDING_REVIEW`. No v14 Blender render was started.
