"""Refine v13 by projecting source pixels only onto horizontal terrace tops.

The first v13 proof mapped the screen crop to both material slots. On vertical
prism walls this produced a brick-like artifact. This separately preserved
v13b proof retains the immutable v12 body materials and uses the original
accepted-reference pixels only on the terrace tops.
"""

import bpy
import importlib.util
import os


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
V13_SCRIPT = os.path.join(HERE, "build_l02_concept_projection_v13.py")
MASTER = os.path.join(
    ROOT, "Masters", "digital-ocean-layered-l02-concept-projection-v13b.blend")
RENDER = os.path.join(
    ROOT, "Renders", "digital-ocean-layered-l02-concept-projection-v13b.png")


def load_v13_module():
    spec = importlib.util.spec_from_file_location("digital_ocean_v13", V13_SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def apply_top_only_sources(v13):
    for island_id, filename in v13.SOURCE_BY_ISLAND.items():
        obj = bpy.data.objects.get("L01_TERRACE_ISLAND_" + island_id)
        if obj is None:
            raise RuntimeError("Missing v12 island object: " + island_id)
        source_path = os.path.join(v13.SOURCE_ROOT, filename)
        material = v13.concept_projection_material(island_id, source_path)
        principled = next(
            node for node in material.node_tree.nodes
            if node.bl_idname == "ShaderNodeBsdfPrincipled")
        principled.inputs["Emission Strength"].default_value = (
            .62 if island_id == "CORE" else .34)
        if len(obj.data.materials) < 2:
            raise RuntimeError("Expected v12 body/top material slots: " + island_id)
        # Slot 0 stays the original v12 depth/body material. Slot 1 is the
        # horizontal terrace surface carrying the accepted source pixels.
        obj.data.materials[1] = material
        obj["aio_v13b_source_image"] = os.path.relpath(source_path, v13.THEME_ROOT)
        obj["aio_v13b_projection"] = "source_pixels_on_horizontal_top_slot_only"


def suppress_only_duplicate_nodes():
    for obj in bpy.data.objects:
        if obj.name.startswith("V10_SURFACE_NODES_"):
            obj.hide_render = True
            obj["aio_v13b_hidden_reason"] = "avoid_duplicate_source_micronodes"


def tune_ocean_source():
    water = bpy.data.objects.get("V12_CONTINUOUS_DEEP_WATER")
    if water is None or not water.data.materials:
        return
    material = water.data.materials[0]
    principled = next(
        node for node in material.node_tree.nodes
        if node.bl_idname == "ShaderNodeBsdfPrincipled")
    principled.inputs["Emission Strength"].default_value = .10
    mix = next(
        node for node in material.node_tree.nodes
        if node.bl_idname == "ShaderNodeMixRGB")
    mix.inputs[0].default_value = .72


def main():
    v13 = load_v13_module()
    bpy.ops.wm.open_mainfile(filepath=v13.BASE_MASTER)
    apply_top_only_sources(v13)
    v13.apply_ocean_source()
    tune_ocean_source()
    suppress_only_duplicate_nodes()
    v13.mark_scene_provenance()

    scene = bpy.context.scene
    scene["aio_gate"] = "L02_CONCEPT_DERIVED_TEXTURE_PROJECTION_V13B"
    scene["aio_refinement"] = "top_only_projection_preserves_v12_depth_material"
    camera = bpy.data.objects.get("CAM_CONCEPT_LOCK_L01")
    if camera is None:
        raise RuntimeError("Locked v12 concept camera missing")
    scene.camera = camera
    scene.render.resolution_x = 1688
    scene.render.resolution_y = 932
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = RENDER

    os.makedirs(os.path.dirname(MASTER), exist_ok=True)
    os.makedirs(os.path.dirname(RENDER), exist_ok=True)
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)


if __name__ == "__main__":
    main()
