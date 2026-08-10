# Digital Ocean — Static World v1 review

## Gate status

`visual_gate_rejected_personal_review` — rendered and technically verified,
but Gábor rejected the current visual quality on 2026-08-10. The image is still
far from the required fine detail, material richness and refined appearance.
UI, motion, chat, widget behaviour and Core wiring remain prohibited until a
later static-world revision is explicitly accepted.

## Personal review decision — 2026-08-10

The current draft is **not visually accepted**. The next pass must not be a
minor polish cycle. It must substantially rebuild the material, lighting,
depth and current systems so the world approaches the reference quality:

- much finer and denser ocean microdetail;
- translucent, internally illuminated island material instead of model-like
  opaque contour stacks;
- richer, irregular Core light and depth hierarchy;
- organic branching currents with turbulence, local fading and clustered
  impulses;
- physically and compositionally credible foreground depth instead of the
  broad artificial gold patch;
- stronger atmospheric depth, haze and distance hierarchy;
- less uniform contours, particles and island treatment.

## Current artifacts

- Master: `../Masters/digital-ocean-static-world-v1.blend`
- Render: `../DraftRenders/digital-ocean-static-world-v1.png`
- Comparison: `../DraftRenders/digital-ocean-static-world-v1-comparison.png`
- Reference: `../../digital-ocean-dashboard-overview-v1.png`
- Deterministic generator: `../Scripts/build_static_world_v1.py`

## Latest local build

- Blender: 5.2 LTS / Eevee
- Seed: `20260810`
- Output: 1920 × 1080 PNG
- Camera: perspective, 52 mm, `(0.0, -22.0, 29.0)`
- Composition: one Core and eight domain islands
- Latest render phase: approximately 32 seconds
- Master size: approximately 1.9 MB
- Render size: approximately 2.5 MB

## Changes in this iteration

- Raised the camera and enlarged the ocean surface so the world fills the
  frame instead of leaving a black horizon band.
- Replaced level-by-level random silhouettes with correlated island profiles.
- Added five faint bathymetric contours around every island.
- Added a three-scale ocean normal system: long bands, middle-frequency noise
  and micro-noise.
- Reduced geometric wave amplitude so the material carries the microdetail.
- Added six multi-strand current families, transported data grains and a
  foreground depth shelf.
- Flattened the Core and domain masses and reduced contour thickness.

## Improvements confirmed in the render

- The camera is now closer to the approved high-angle composition.
- The upper black band is gone and the ocean fills the entire frame.
- Island strata inherit one coherent silhouette instead of visibly vibrating
  between unrelated shapes.
- The first bathymetric rings visually connect islands to the ocean.
- Foreground, middle distance and background separation is clearer.
- Current routes avoid crossing the Core body.

## Honest remaining differences

### P0 — blocks visual acceptance

- The islands still read as clean topographic models rather than translucent
  formations grown from one continuous digital ocean.
- The Core top is a large opaque cap. It needs concentric internal light,
  partial transparency and several irregular warm hotspots.
- The foreground gold reflection/depth patch is broad and artificial; it does
  not yet read as an illuminated bathymetric drop-off.
- The ocean microstructure remains too soft and blocky. The reference contains
  much denser, finer caustic and current detail.
- Currents still look like parallel designed paths. They need branching,
  locally fading secondary strands, shoreline turbulence and clustered
  impulses.

### P1 — atmosphere and hierarchy

- Distant islands need lower contrast and more depth haze.
- Domain islands need stronger silhouette and material variation.
- Contour intensity is still too uniform; intermediate contours should partly
  disappear while every third or fourth structural contour remains readable.
- Core ivory is too pale and flat; the reference has a deeper amber centre and
  champagne-coloured strata.
- White particles remain too star-like and must become smaller, grouped and
  depth-dependent.
- A real integrated foreground shelf/cliff with vertical falling data traces is
  still missing.

## Verification

- Python source parsed successfully with `ast.parse`.
- `OBJECT_MAP.json` parsed successfully with `python -m json.tool`.
- `digital-ocean.tokens.json` parsed successfully with `python -m json.tool`.
- Blender background build exited with code 0.
- `.blend` master and 1920 × 1080 PNG were written successfully.
- The resulting render was opened and inspected at original resolution.
- Reference comparison image was regenerated locally.

## Known implementation risks

- Multiple overlapping transparent strata can cause Eevee sorting artefacts.
  The next geometry pass should move toward one shell plus independent
  contours.
- The current fake internal sphere does not reproduce volumetric refraction.
- The visual specification lists eight functional domains, while one older QA
  sentence mentions seven; this does not block the draft but must be reconciled
  before semantic implementation.
- Runtime M1 performance is not measured by an offline Blender render. It must
  be measured later in the Three.js motion prototype.

## Stop condition

No UI, motion system, widget, Core integration, Alpha sync or Presentation sync
may begin from this draft. The next action is another static visual correction
or Gábor's explicit visual decision.
