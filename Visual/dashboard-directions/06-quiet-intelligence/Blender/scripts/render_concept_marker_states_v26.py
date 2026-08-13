import bpy
import sys
from pathlib import Path

output = Path(sys.argv[sys.argv.index("--") + 1])
output.mkdir(parents=True, exist_ok=True)
scene = bpy.context.scene
for frame, name in ((1, "concept_markers_idle_vertical_fhd_v26.png"), (48, "concept_markers_hover_horizontal_fhd_v26.png")):
    scene.frame_set(frame)
    scene.render.filepath = str(output / name)
    bpy.ops.render.render(write_still=True)
    print("QI_CONCEPT_MARKER_RENDER=" + scene.render.filepath)
