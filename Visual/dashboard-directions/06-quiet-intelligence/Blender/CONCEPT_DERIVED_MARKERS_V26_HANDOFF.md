# Quiet Intelligence — concept-derived Full HD markers v26

Status: `concept_derived_marker_prototype_pending_personal_review`

This checkpoint closes the marker extraction cycle. It does not claim UI integration or personal visual acceptance.

## Canonical source

- `../quiet-intelligence-dashboard-static-v2.png`
- Source resolution: 1672 x 941.
- Runtime/master composition: 1920 x 1080 Full HD.
- Extraction method: direct concept pixel fields; no hand-authored light silhouette.

## Extracted canonical fields

- Side vertical aperture: 5,098 source cells.
- Bottom writing marker: 1,697 source cells.
- Bottom dictation marker: 1,592 source cells.
- Bottom conversation marker: 1,632 source cells.
- Top Widget marker: 12,949 source cells, saved for later Widget work.

## Animation structure

- Idle distribution is sampled directly from the concept's left vertical aperture.
- Hover/focus distribution is sampled directly from the concept's bottom horizontal marker fields.
- Particles morph between the two canonical distributions; the horizontal target is not procedurally drawn.
- Frame contract: idle hold 1–20, quiet flow 20–48, hover hold 48–92, return 92–120.
- Live labels remain a later accessible UI layer and are never burned into Blender imagery.
- Secondary colours remain stable seeded accents; they do not replace the extracted ivory/gold/cyan source values.

## Saved Windows files

- `quiet_intelligence_concept_markers_fhd_v26.blend`
- `assets/concept-markers-v26/side_vertical_fhd_v26.bin`
- `assets/concept-markers-v26/bottom_write_fhd_v26.bin`
- `assets/concept-markers-v26/bottom_dictate_fhd_v26.bin`
- `assets/concept-markers-v26/bottom_conversation_fhd_v26.bin`
- `assets/concept-markers-v26/top_widget_fhd_v26.bin`
- `assets/concept-markers-v26/concept_marker_manifest_v26.json`
- `scripts/extract_concept_markers_v26.py`
- `scripts/build_concept_marker_master_v26.py`
- `scripts/render_concept_marker_states_v26.py`
- `scripts/build_and_render_concept_markers_v26.ps1`
- `renders/concept-markers-v26/concept_markers_idle_vertical_fhd_v26.png`
- `renders/concept-markers-v26/concept_markers_hover_horizontal_fhd_v26.png`

## Review truth

- The vertical state preserves the concept's narrow source aperture, pale core, cyan edge and warm scatter.
- The horizontal state preserves the small, low-intensity concept markers. In the isolated control render their source pixels are deliberately visible; final perceived scale must be reviewed inside the complete Full HD UI composition.
- V25 used hand-authored procedural arcs and is visually rejected as a production direction. It remains historical only.
- V26 is the concept-derived technical base for the next marker/UI cycle.
- No personal acceptance, production readiness or integration is claimed.

## Stop point and next continuation

The current cycle is complete and no further iteration is started. Next time, place the v26 fields at the exact desktop UI locations, align live Hungarian/English text, verify below/above illumination and viewport containment, then run the personal visual gate.

## Boundaries

- Windows branch: `codex/windows-quiet-intelligence-blender`.
- No Git add, commit, push or merge performed.
- No Core, Alpha, Presentation, Distribution, Dashboard Shell, Digital Ocean or other theme files modified.
