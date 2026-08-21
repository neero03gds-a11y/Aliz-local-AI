"""Build the Digital Ocean v13 concept-derived texture projection proof.

This gate does not regenerate or repaint a substitute texture. It opens the
immutable v12 checkpoint and maps lossless crops from the personally accepted,
UI-free visual target onto the existing terrace geometry. The locked v12
camera and all v12 object transforms remain unchanged.

The result is intentionally a projection/look-development proof. Perspective,
lighting and hidden sides that are absent from the source are not claimed as
extracted ground truth.
"""

import bpy
import os


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
THEME_ROOT = os.path.abspath(os.path.join(ROOT, "..", ".."))

BASE_MASTER = os.path.join(
    ROOT, "Masters", "digital-ocean-layered-l03-water-lookdev-v12.blend")
MASTER = os.path.join(
    ROOT, "Masters", "digital-ocean-layered-l02-concept-projection-v13.blend")
RENDER = os.path.join(
    ROOT, "Renders", "digital-ocean-layered-l02-concept-projection-v13.png")
SOURCE_ROOT = os.path.join(ROOT, "SourceTextures", "v13", "clean")


SOURCE_BY_ISLAND = {
    "CORE": "core-clean-source.png",
    "TASKS_PROJECTS": "domain-01-clean-source.png",
    "UPDATES_NEW_CAPABILITIES": "domain-02-clean-source.png",
    "CAPABILITIES": "domain-03-clean-source.png",
    "CONNECTIONS": "domain-04-clean-source.png",
    "AI_SERVICES": "domain-05-clean-source.png",
    "SYSTEM_ENVIRONMENT_MONITORS": "domain-06-clean-source.png",
    "AUTOMATION": "domain-07-clean-source.png",
}


def concept_projection_material(island_id, source_path):
    """Create a source-faithful material without synthesized texture nodes."""
    name = "MAT_V13_CONCEPT_PROJECTION_" + island_id
    old = bpy.data.materials.get(name)
    if old:
        bpy.data.materials.remove(old)
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    nodes.clear()

    output = nodes.new("ShaderNodeOutputMaterial")
    surface = nodes.new("ShaderNodeBsdfPrincipled")
    texcoord = nodes.new("ShaderNodeTexCoord")
    image_node = nodes.new("ShaderNodeTexImage")
    bump = nodes.new("ShaderNodeBump")

    image = bpy.data.images.load(source_path, check_existing=True)
    image.name = "IMG_V13_SOURCE_" + island_id
    image_node.image = image
    image_node.extension = "CLIP"
    image_node.interpolation = "Linear"

    surface.inputs["Roughness"].default_value = .33
    surface.inputs["Metallic"].default_value = .04
    surface.inputs["IOR"].default_value = 1.37
    surface.inputs["Emission Strength"].default_value = .28 if island_id == "CORE" else .16
    bump.inputs["Strength"].default_value = .08
    bump.inputs["Distance"].default_value = .018

    links.new(texcoord.outputs["Generated"], image_node.inputs["Vector"])
    links.new(image_node.outputs["Color"], surface.inputs["Base Color"])
    links.new(image_node.outputs["Color"], surface.inputs["Emission Color"])
    links.new(image_node.outputs["Color"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], surface.inputs["Normal"])
    links.new(surface.outputs["BSDF"], output.inputs["Surface"])

    material["aio_source_path"] = os.path.relpath(source_path, THEME_ROOT)
    material["aio_pixel_policy"] = "accepted_reference_pixels_only"
    material["aio_projection_gate"] = "L02_CONCEPT_PROJECTION_V13"
    return material


def ocean_projection_material(source_path):
    """Use only the clean upper-ocean crop to carry reference microstructure."""
    name = "MAT_V13_CONCEPT_DERIVED_OCEAN"
    old = bpy.data.materials.get(name)
    if old:
        bpy.data.materials.remove(old)
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    nodes.clear()

    output = nodes.new("ShaderNodeOutputMaterial")
    surface = nodes.new("ShaderNodeBsdfPrincipled")
    texcoord = nodes.new("ShaderNodeTexCoord")
    mapping = nodes.new("ShaderNodeMapping")
    image_node = nodes.new("ShaderNodeTexImage")
    mix = nodes.new("ShaderNodeMixRGB")
    bump = nodes.new("ShaderNodeBump")

    image = bpy.data.images.load(source_path, check_existing=True)
    image.name = "IMG_V13_SOURCE_OCEAN"
    image_node.image = image
    image_node.extension = "REPEAT"
    image_node.interpolation = "Linear"
    # Preserve the wide source aspect approximately by repeating it along the
    # much deeper world-space ocean plane rather than stretching one strip.
    mapping.inputs["Scale"].default_value = (1.0, 5.05, 1.0)
    mix.blend_type = "MIX"
    mix.inputs[0].default_value = .58
    mix.inputs[1].default_value = (0.001, 0.006, 0.009, 1.0)

    surface.inputs["Roughness"].default_value = .24
    surface.inputs["Metallic"].default_value = .02
    surface.inputs["IOR"].default_value = 1.333
    if "Transmission Weight" in surface.inputs:
        surface.inputs["Transmission Weight"].default_value = .25
    surface.inputs["Emission Strength"].default_value = .055
    bump.inputs["Strength"].default_value = .045
    bump.inputs["Distance"].default_value = .012

    links.new(texcoord.outputs["Generated"], mapping.inputs["Vector"])
    links.new(mapping.outputs["Vector"], image_node.inputs["Vector"])
    links.new(image_node.outputs["Color"], mix.inputs[2])
    links.new(mix.outputs["Color"], surface.inputs["Base Color"])
    links.new(image_node.outputs["Color"], surface.inputs["Emission Color"])
    links.new(image_node.outputs["Color"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], surface.inputs["Normal"])
    links.new(surface.outputs["BSDF"], output.inputs["Surface"])

    material["aio_source_path"] = os.path.relpath(source_path, THEME_ROOT)
    material["aio_pixel_policy"] = "accepted_reference_pixels_only"
    material["aio_projection_gate"] = "L02_CONCEPT_PROJECTION_V13"
    return material


def apply_island_sources():
    for island_id, filename in SOURCE_BY_ISLAND.items():
        obj = bpy.data.objects.get("L01_TERRACE_ISLAND_" + island_id)
        if obj is None:
            raise RuntimeError("Missing v12 island object: " + island_id)
        source_path = os.path.join(SOURCE_ROOT, filename)
        if not os.path.isfile(source_path):
            raise RuntimeError("Missing source crop: " + source_path)
        material = concept_projection_material(island_id, source_path)
        # The same screen-derived map is applied to the horizontal terrace tops
        # and their vertical prisms. Geometry shading supplies the 3D depth.
        for slot_index in range(len(obj.data.materials)):
            obj.data.materials[slot_index] = material
        obj["aio_v13_source_image"] = os.path.relpath(source_path, THEME_ROOT)
        obj["aio_v13_projection"] = "generated_xy_over_existing_v12_bounds"


def apply_ocean_source():
    water = bpy.data.objects.get("V12_CONTINUOUS_DEEP_WATER")
    if water is None:
        raise RuntimeError("Missing v12 water object")
    source_path = os.path.join(SOURCE_ROOT, "ocean-clean-source.png")
    material = ocean_projection_material(source_path)
    if len(water.data.materials):
        water.data.materials[0] = material
    else:
        water.data.materials.append(material)
    water["aio_v13_source_image"] = os.path.relpath(source_path, THEME_ROOT)


def suppress_duplicate_procedural_marks():
    """The source pixels already contain contours/nodes; avoid double drawing."""
    prefixes = (
        "V10_TERRACE_CONTOURS_",
        "V10_SURFACE_NODES_",
        "V12_SHORE_HALOS",
    )
    for obj in bpy.data.objects:
        if any(obj.name.startswith(prefix) for prefix in prefixes):
            obj.hide_render = True
            obj["aio_v13_hidden_reason"] = "duplicate_of_concept_derived_structure"


def mark_scene_provenance():
    scene = bpy.context.scene
    scene["aio_gate"] = "L02_CONCEPT_DERIVED_TEXTURE_PROJECTION_V13"
    scene["aio_base_master"] = os.path.relpath(BASE_MASTER, THEME_ROOT)
    scene["aio_camera_policy"] = "v12_locked_unchanged"
    scene["aio_pixel_policy"] = "accepted_reference_pixels_only"
    scene["aio_claim"] = "projection_proof_not_hidden_side_ground_truth"


def main():
    if not os.path.isfile(BASE_MASTER):
        raise RuntimeError("Immutable v12 master not found: " + BASE_MASTER)
    bpy.ops.wm.open_mainfile(filepath=BASE_MASTER)
    apply_island_sources()
    apply_ocean_source()
    suppress_duplicate_procedural_marks()
    mark_scene_provenance()

    scene = bpy.context.scene
    camera = bpy.data.objects.get("CAM_CONCEPT_LOCK_L01")
    if camera is None:
        raise RuntimeError("Locked v12 concept camera missing")
    scene.camera = camera
    scene.render.resolution_x = 1688
    scene.render.resolution_y = 932
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = RENDER
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"

    os.makedirs(os.path.dirname(MASTER), exist_ok=True)
    os.makedirs(os.path.dirname(RENDER), exist_ok=True)
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)


if __name__ == "__main__":
    main()
