# Digital Ocean — L02 locked-camera reconstruction v16 review

## Status

`new_pending_personal_review`

The **visual target** used by this proof was personally accepted on 2026-08-20.
This does **not** personally accept the new v16 Blender master. It remains a
review checkpoint.

## Scope and source

- Target: `Blender/References/digital-ocean-v16-1plus7-target-pending-review.png`
- Master: `Blender/LayeredWorld/Masters/digital-ocean-layered-l02-reconstruction-v16.blend`
- Render: `Blender/LayeredWorld/Renders/digital-ocean-layered-l02-reconstruction-v16.png`
- Comparison: `Blender/LayeredWorld/Renders/digital-ocean-concept-v16-comparison.png`
- Metrics: `Blender/LayeredWorld/Renders/digital-ocean-layered-l02-reconstruction-v16-metrics.json`

The proof keeps the approved composition: **one Core plus seven external
surface islands**. Storage, memory and knowledge remain the ninth menu area in
the waterfall/abyss deep world; they are not a ninth surface island.

## Fixed-camera evidence

The comparison is rendered at the locked `1688 × 932` camera frame.

| Measure | Result |
| --- | ---: |
| RGB MAE (8-bit) | 8.5812 |
| RGB RMSE (8-bit) | 10.5477 |
| PSNR | 27.6676 dB |
| Exact pixel fraction | 0.0033% |

The visible differences are primarily renderer/compositing response: the v16
render is a little darker and more cyan/blue in the water and background. The
principal landforms, cliff, stepped terrain, data routes and focal hierarchy
remain aligned in the fixed view.

## Boundaries and known limitations

- This is a locked-camera 2.5D/3D reconstruction proof, not a claim that the
  hidden sides of the concept image have been recovered as ground truth.
- Any hidden geometry remains documented artistic reconstruction.
- It does not start animation, UI, Core/Gateway, Alpha or Presentation work.
- Blender completed the artifact render, but the application closed directly
  afterwards; background Blender remains unsuitable on this Mac because of the
  known Metal runtime instability. The written master and PNG were verified on
  disk after the run.

## Review request

Gábor should inspect the side-by-side comparison at native resolution and
decide whether this v16 master may become the visual implementation baseline.
Only after that decision may a new gate address depth/alternate camera views
or animation.
