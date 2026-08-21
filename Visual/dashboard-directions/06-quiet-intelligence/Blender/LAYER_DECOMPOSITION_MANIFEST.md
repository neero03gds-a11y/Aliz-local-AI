# Quiet Intelligence — layered 2.5D→3D decomposition manifest

Status: `layer_contract_preserved_for_v22_canonical_base`

Ez a fájl a v1-ben kialakított, továbbra is érvényes rétegszerződést őrzi. A
jelenlegi kanonikus vizuális checkpointokat a `README.md` és a v22/v26
átadási dokumentumok nevezik meg; ez a manifest nem állítja, hogy a v1 master
aktuális vagy személyesen elfogadott lenne.

This manifest defines the shared physical grammar for the complete Quiet
Intelligence world. The historical masked-image prototype remains a technical
baseline only. It is not a visual source for the reconstructed master.

## Canonical visual target

- `../concept.png` is the fixed concept-camera target.
- `../quiet-intelligence-dashboard-static-v2.png` is a composition reference.
- The tall asymmetric ivory peak, long folded arc, internal gold depth and thin
  cyan refractive edge must remain readable as distinct spatial layers.
- Live text and controls remain in the later accessible Dashboard layer; Blender
  may provide aligned surfaces and light response, never rasterized UI copy.

## Collection contract

| Collection | Responsibility | Independently switchable |
| --- | --- | --- |
| `00_MASTER_CONTROL` | global controls, state properties and version metadata | yes |
| `10_FORM_SHELL` | folded spatial shell and long horizontal arc | yes |
| `11_IVORY_PEAK` | tall asymmetric ivory peak | yes |
| `20_GOLD_INTERNAL` | internal gold material, energy path and depth light | yes |
| `30_CYAN_REFRACTION` | cyan edge, refraction path and response lights | yes |
| `40_REFRACTIVE_SKIN` | transparent outer micro-surface | yes |
| `50_DEPTH_ATMOSPHERE` | shadow, depth, fog and environmental scattering | yes |
| `60_REVEAL_SYSTEM` | left/right Quiet Reveal signals; text stays external | yes |
| `70_WORKSPACE_SYSTEM` | opening edge, fold and collapsed workspace signals | yes |
| `80_WIDGET_SYSTEM` | open, collapsed, docked and hidden Widget visual states | yes |
| `90_COMMUNICATION_SYSTEM` | writing, dictation, conversation and notification response | yes |
| `95_STATE_RIG` | idle/listening/dictating/processing/speaking/warning controls | yes |
| `99_CAMERAS_LIGHTS` | fixed concept camera, review cameras and neutral lights | yes |

## Render/view-layer contract

The master contains a combined view layer plus isolated layers for shell, peak,
gold, cyan, skin and atmosphere. Layer checks must be rendered without altering
collection membership. New theme elements must reuse these material families;
standalone CSS-glow-style effects are rejected.

## Asset and path contract

- All paths are relative to this `Blender/` directory.
- Generated master: `quiet_intelligence_master_v1.blend`.
- Build source: `scripts/build_quiet_master_v1.py`.
- Concept renders: `renders/concept-camera/`.
- Isolated checks: `renders/layer-checks/`.
- No packed proprietary asset or absolute Windows/macOS path is permitted.

## Acceptance status

The historical skeleton establishes the layer contract only; it is not itself
accepted. The current status is deliberately split:

- `PERSONALLY_ACCEPTED_REUSED`:
  `quiet_intelligence_pixel_particle_master_fhd_v22.blend` as the unchanged
  canonical identity base;
- `TECHNICAL_ONLY`:
  `quiet_intelligence_concept_markers_fhd_v26.blend` and its marker layers;
- `REJECTED`: v17 text-bearing Widget crop, the v18p3 generic three-pronged
  CSS Widget override, mirrored right-side controls, generic flat glow/frame
  substitutions and unapproved motion;
- `NEW_PENDING_REVIEW`: the v18p4 Mac UI composition and its static, unmasked
  use of the accepted v22 Widget silhouette and technical marker sources.

The full world, marker surfaces, Widget, menus, reactions and animation remain
`pending_personal_review`. This manifest must not be used to claim
`visual_world_implemented`, full-theme `personally_accepted`, Core integration
or Alpha integration. The v18p4 precision session did not modify any Blender
file or collection.
