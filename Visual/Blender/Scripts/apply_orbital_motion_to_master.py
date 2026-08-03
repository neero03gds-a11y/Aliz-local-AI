import bpy
from pathlib import Path


BLENDER_ROOT = Path(__file__).resolve().parent.parent
MASTER = BLENDER_ROOT / "Masters" / "orbital-earth-v1.blend"
MOTION_SCRIPT = BLENDER_ROOT / "Scripts" / "add_orbital_motion.py"

bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))
exec(compile(MOTION_SCRIPT.read_bytes(), str(MOTION_SCRIPT), "exec"))
bpy.context.scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))
print("AIO_BACKGROUND_MASTER_READY", MASTER)
