"""Build the accepted 1+7 Digital Ocean v16 fixed-camera reconstruction.

The immutable v15 builder remains untouched.  This version redirects the
proven construction path to the accepted v16 source layers and new v16
artifacts, then records the corrected semantic gate in the Blender scene.
"""

from importlib.util import module_from_spec, spec_from_file_location
import os

import bpy


SCRIPT_PATH = globals().get(
    "__file__",
    "/Users/szabogabor/ALL-is-One_Project/Visual/dashboard-directions/02-digital-ocean/Blender/LayeredWorld/Scripts/build_l02_layered_reconstruction_v16.py",
)
HERE = os.path.dirname(os.path.abspath(SCRIPT_PATH))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
V15_SCRIPT = os.path.join(HERE, "build_l02_layered_reconstruction_v15.py")
MASTER = os.path.join(
    ROOT, "Masters", "digital-ocean-layered-l02-reconstruction-v16.blend")
RENDER = os.path.join(
    ROOT, "Renders", "digital-ocean-layered-l02-reconstruction-v16.png")
SOURCE_ROOT = os.path.join(
    ROOT, "SourceTextures", "v16", "concept-layers")


def load_v15_builder():
    spec = spec_from_file_location("digital_ocean_v15_builder", V15_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load immutable v15 builder: {V15_SCRIPT}")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    builder = load_v15_builder()
    builder.MASTER = MASTER
    builder.RENDER = RENDER
    builder.SOURCE_ROOT = SOURCE_ROOT

    original_mark_scene = builder.mark_scene

    def mark_scene_v16(camera):
        original_mark_scene(camera)
        scene = bpy.context.scene
        scene["aio_gate"] = "V16_ACCEPTED_1PLUS7_FIXED_CAMERA_RECONSTRUCTION"
        scene["aio_pixel_policy"] = "personally_accepted_v16_source_pixels_only"
        scene["aio_surface_composition"] = "1_core_plus_7_external_islands"
        scene["aio_deepworld"] = "ninth_menu_storage_memory_knowledge_below_waterfall"
        scene["aio_menu_structure"] = "8_surface_islands_plus_1_deepworld_menu"
        scene["aio_v16_target_status"] = "personally_accepted_2026_08_20"

    builder.mark_scene = mark_scene_v16
    builder.main()
    print("V16_MASTER=" + MASTER)
    print("V16_RENDER=" + RENDER)


if __name__ == "__main__":
    main()
