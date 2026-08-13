import bpy
import sys
from pathlib import Path

args = sys.argv[sys.argv.index("--") + 1:]
if len(args) != 2:
    raise SystemExit("usage: render_fhd_and_4k_v22.py output-directory mode")

output = Path(args[0])
mode = args[1].lower()
output.mkdir(parents=True, exist_ok=True)
scene = bpy.context.scene
scene.frame_set(1)
scene.render.resolution_percentage = 100

if mode == "fhd":
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = str(output / "quiet_fhd_live_v22.png")
elif mode == "4k":
    scene.render.resolution_x, scene.render.resolution_y = 3840, 2160
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = str(output / "quiet_4k_quality_gate_v22.png")
else:
    raise SystemExit("mode must be fhd or 4k")

bpy.ops.render.render(write_still=True)
print(f"QI_RENDER_{mode.upper()}={scene.render.filepath}")
