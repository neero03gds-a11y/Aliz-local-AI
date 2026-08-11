# Digital Ocean — Layered World decomposition manifest

Status: `production_method_approved_personally`

Canonical visual target:
`Blender/References/digital-ocean-v1-textured-target-v1.png`

The target is a visual reference, not geometric ground truth. Geometry hidden in
the reference is documented artistic reconstruction.

## Locked composition

- Aspect ratio: 1688:932 (`1.8111588`).
- Camera: elevated oblique view, wide horizontal composition.
- Primary focus: warm central Core island.
- Secondary focus: eight cooler domain islands.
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
- Core plus eight domain islands.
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
