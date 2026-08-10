# Digital Ocean Lookdev v3 — Iteration 4 review

Status: `visual_gate_not_accepted`

Date: 2026-08-10

## Preserved baseline

- Iteration 3 script, master and render remain the stable technical baseline.
- Iteration 4 uses a separate script, master, render and comparison image.
- No Git, Presentation, Alpha, Distribution, Core, Dashboard UI or other theme files were changed.

## Iteration 4 additions

- continuous, near-black procedural ocean surface;
- submerged dark Core and domain bodies beneath the point field;
- denser coast and shelf point transitions;
- four branching current paths with clustered particle trails;
- restrained gold/cyan emission hierarchy;
- unchanged camera, render size and point scale for direct comparison.

## Honest visual review

### Improvements over iteration 3

- The islands no longer read as completely disconnected points in empty space.
- The warm Core and cyan domains retain the small-point hierarchy.
- Currents now branch and cross the common medium instead of forming only two clean UI cables.

### P0 gaps against the accepted concept

- The ocean is still too dark and visually flat; its continuous microstructure is barely readable.
- The three island bodies remain too simple and geometric compared with the concept's rich terraced topology.
- The selective terrace bands are not readable enough at the current contrast.
- The concept's broad network of organic currents is not yet reproduced.
- Atmospheric depth, foreground bathymetric edge and layered distance fog remain insufficient.

### P1 gaps

- The branch particles are too subtle at full-frame scale.
- The Core lacks the concept's concentrated champagne-gold summit and luminous inner depth.
- The shore transition is technically softer but not yet visually expressive.

## Artifacts

- `Blender/Scripts/build_lookdev_v3_pointfield_iteration4.py`
- `Blender/Masters/digital-ocean-lookdev-v3-pointfield-iteration4.blend`
- `Blender/DraftRenders/digital-ocean-lookdev-v3-pointfield-iteration4.png`
- `Blender/DraftRenders/digital-ocean-concept-vs-lookdev-v3-iteration4.png`

This iteration is saved as a local development state only. It is not personally accepted and must not replace the accepted concept or the preserved iteration 3 baseline.
