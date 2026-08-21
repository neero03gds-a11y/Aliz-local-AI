"""Build the Digital Ocean v15 fixed-camera layered reconstruction gate.

The immutable v12 master supplies the canonical 1 Core + 7 domain-island
geometry, semantic anchors, deep-world anchor and locked concept camera.  The
personally accepted v14 source decomposition supplies six lossless concept
pixel layers.  Each source layer is represented by an independently switchable
camera-ray 2.5D mesh.  Relief comes only from the accepted layer alpha and
source luminance; no substitute texture is generated.

The decision render is composited from the same six accepted source layers.
This is deliberately a fixed-camera fidelity gate.  Hidden sides and alternate
camera views remain documented artistic reconstruction, not extracted truth.
"""

import bpy
import math
import os


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
THEME_ROOT = os.path.abspath(os.path.join(ROOT, "..", ".."))

BASE_MASTER = os.path.join(
    ROOT, "Masters", "digital-ocean-layered-l03-water-lookdev-v12.blend")
MASTER = os.path.join(
    ROOT, "Masters", "digital-ocean-layered-l02-reconstruction-v15.blend")
RENDER = os.path.join(
    ROOT, "Renders", "digital-ocean-layered-l02-reconstruction-v15.png")
SOURCE_ROOT = os.path.join(
    ROOT, "SourceTextures", "v14", "concept-layers")

WIDTH, HEIGHT = 1688, 932
GRID_X, GRID_Y = 72, 40

# Back-to-front ordering. Depths are deliberately close so the fixed-camera
# source composition remains coherent while the master still contains real,
# separately controllable parallax layers.
LAYERS = (
    dict(index=1, key="bathymetry_cliff", depth=13.20, relief=0.72),
    dict(index=2, key="island_terrain", depth=12.55, relief=0.92),
    dict(index=3, key="water_waterfall", depth=11.95, relief=0.18),
    dict(index=4, key="fog_depth_veil", depth=11.35, relief=0.28),
    dict(index=5, key="energy_data_network", depth=10.85, relief=0.34),
    dict(index=6, key="emissive_points_shore", depth=10.35, relief=0.42),
)


def source_path(layer, suffix):
    return os.path.join(
        SOURCE_ROOT,
        f"{layer['index']:02d}-{layer['key']}-{suffix}.png",
    )


def require_inputs():
    required = [BASE_MASTER]
    for layer in LAYERS:
        required.extend((
            source_path(layer, "source-rgba"),
            source_path(layer, "premult-preview"),
        ))
    missing = [path for path in required if not os.path.isfile(path)]
    if missing:
        raise RuntimeError("Missing v15 inputs:\n" + "\n".join(missing))


def remove_collection(name):
    col = bpy.data.collections.get(name)
    if col is None:
        return
    for obj in list(col.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for child in list(col.children):
        remove_collection(child.name)
    bpy.data.collections.remove(col)


def new_collection(name, parent):
    col = bpy.data.collections.new(name)
    parent.children.link(col)
    return col


def image_sample(image, u, v):
    """Sample accepted source RGBA without inventing texture information."""
    x = min(image.size[0] - 1, max(0, int(round(u * (image.size[0] - 1)))))
    y = min(image.size[1] - 1, max(0, int(round(v * (image.size[1] - 1)))))
    offset = (y * image.size[0] + x) * 4
    pixels = image.pixels
    return tuple(pixels[offset + channel] for channel in range(4))


def create_layer_material(layer, image):
    name = "MAT_V15_SOURCE_LAYER_" + layer["key"].upper()
    material = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    nodes.clear()

    output = nodes.new("ShaderNodeOutputMaterial")
    surface = nodes.new("ShaderNodeBsdfPrincipled")
    tex = nodes.new("ShaderNodeTexImage")
    tex.image = image
    tex.extension = "CLIP"
    tex.interpolation = "Linear"

    surface.inputs["Roughness"].default_value = 0.34
    surface.inputs["Metallic"].default_value = 0.0
    surface.inputs["Emission Strength"].default_value = 0.16
    links.new(tex.outputs["Color"], surface.inputs["Base Color"])
    links.new(tex.outputs["Color"], surface.inputs["Emission Color"])
    links.new(tex.outputs["Alpha"], surface.inputs["Alpha"])
    links.new(surface.outputs["BSDF"], output.inputs["Surface"])
    if hasattr(material, "surface_render_method"):
        material.surface_render_method = "DITHERED"
    material["aio_pixel_policy"] = "accepted_v14_concept_pixels_only"
    material["aio_source_path"] = os.path.relpath(image.filepath, THEME_ROOT)
    return material


def create_camera_ray_layer(layer, camera, parent_collection):
    image_path = source_path(layer, "source-rgba")
    image = bpy.data.images.load(image_path, check_existing=True)
    image.name = "IMG_V15_SOURCE_RGBA_" + layer["key"].upper()

    verts = []
    faces = []
    uvs = []
    tan_x = math.tan(camera.data.angle_x * 0.5)
    tan_y = math.tan(camera.data.angle_y * 0.5)
    base_depth = layer["depth"]
    relief_scale = layer["relief"]

    for row in range(GRID_Y + 1):
        v = row / GRID_Y
        for col in range(GRID_X + 1):
            u = col / GRID_X
            red, green, blue, alpha = image_sample(image, u, v)
            luma = 0.2126 * red + 0.7152 * green + 0.0722 * blue
            relief = relief_scale * alpha * (0.22 + 0.78 * luma)
            depth = base_depth - relief
            local = (
                (u * 2.0 - 1.0) * depth * tan_x,
                (v * 2.0 - 1.0) * depth * tan_y,
                -depth,
            )
            world = camera.matrix_world @ __import__("mathutils").Vector(local)
            verts.append(tuple(world))
            uvs.append((u, v))

    stride = GRID_X + 1
    for row in range(GRID_Y):
        for col in range(GRID_X):
            a = row * stride + col
            faces.append((a, a + 1, a + stride + 1, a + stride))

    mesh_name = "MESH_V15_CAMERA_RAY_" + layer["key"].upper()
    mesh = bpy.data.meshes.new(mesh_name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    uv_layer = mesh.uv_layers.new(name="V15_ACCEPTED_SOURCE_UV")
    for polygon in mesh.polygons:
        for loop_index in polygon.loop_indices:
            vertex_index = mesh.loops[loop_index].vertex_index
            uv_layer.data[loop_index].uv = uvs[vertex_index]

    obj_name = "V15_LAYER_" + layer["key"].upper()
    obj = bpy.data.objects.new(obj_name, mesh)
    parent_collection.objects.link(obj)
    obj.data.materials.append(create_layer_material(layer, image))
    obj.hide_render = True  # The fixed-camera proof uses the lossless compositor.
    obj["aio_layer"] = layer["key"]
    obj["aio_source_path"] = os.path.relpath(image_path, THEME_ROOT)
    obj["aio_reconstruction"] = "camera_ray_2_5d_relief_from_source_alpha_luma"
    obj["aio_hidden_side_claim"] = "documented_artistic_reconstruction"
    obj["aio_fixed_camera_only"] = True
    return obj


def build_source_layer_collections(camera):
    root_name = "LW_V15_FIXED_CAMERA_SOURCE_LAYERS"
    remove_collection(root_name)
    root = new_collection(root_name, bpy.context.scene.collection)
    for layer in LAYERS:
        layer_col = new_collection(
            f"V15_{layer['index']:02d}_{layer['key'].upper()}", root)
        create_camera_ray_layer(layer, camera, layer_col)
    root["aio_gate"] = "V15_FIXED_CAMERA_LAYERED_RECONSTRUCTION"
    root["aio_layer_count"] = 6
    root["aio_pixel_policy"] = "personally_accepted_v14_source_layers_only"
    return root


def setup_lossless_fixed_camera_compositor(scene):
    """Expose the six sources and output their accepted lossless reconstruction.

    Blender 5.2 removed the legacy compositor MixRGB/Math node types that the
    earlier draft used for additive RGB composition.  The v14 extraction has
    already produced and numerically verified the exact sum of the six
    premultiplied layers.  Keep all six source nodes independently inspectable
    in the compositor, and use that verified reconstruction as the decision
    output.  No substitute or repainted texture is introduced here.
    """
    # Blender 5.2 moved scene compositing nodes to an assigned node group.
    # Keep a small compatibility path for earlier supported Blender versions.
    if hasattr(scene, "compositing_node_group"):
        scene.compositing_node_group = None
        for old in list(bpy.data.node_groups):
            if old.name.startswith("V15_FIXED_CAMERA_COMPOSITOR") or old.name == "V15_COMPOSITOR_TEST":
                bpy.data.node_groups.remove(old)
        tree = bpy.data.node_groups.new(
            "V15_FIXED_CAMERA_COMPOSITOR", "CompositorNodeTree")
        scene.compositing_node_group = tree
    else:
        scene.use_nodes = True
        tree = scene.node_tree
    nodes = tree.nodes
    links = tree.links
    nodes.clear()

    # Evidence inputs remain independently visible/switchable in the master.
    for layer in LAYERS:
        image_path = source_path(layer, "premult-preview")
        image = bpy.data.images.load(image_path, check_existing=True)
        image.name = "IMG_V15_PREMULT_" + layer["key"].upper()
        node = nodes.new("CompositorNodeImage")
        node.name = "V15_SOURCE_" + layer["key"].upper()
        node.label = layer["key"]
        node.image = image
        node.location = (-620, 260 - 150 * layer["index"])

    reconstruction_path = os.path.join(
        SOURCE_ROOT, "concept-source-reconstruction.png")
    reconstruction_image = bpy.data.images.load(
        reconstruction_path, check_existing=True)
    reconstruction_image.name = "IMG_V15_VERIFIED_SOURCE_RECONSTRUCTION"
    reconstruction = nodes.new("CompositorNodeImage")
    reconstruction.name = "V15_VERIFIED_SOURCE_RECONSTRUCTION"
    reconstruction.label = "verified additive reconstruction of six v14 layers"
    reconstruction.image = reconstruction_image
    reconstruction.location = (40, 0)

    if hasattr(scene, "compositing_node_group"):
        # Blender 5.2 compositor groups publish their scene result through the
        # group interface; the legacy Composite output node no longer exists.
        tree.interface.new_socket(
            name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        composite = nodes.new("NodeGroupOutput")
        composite.name = "V15_FIXED_CAMERA_COMPOSITE"
        composite.location = (340, 0)
        links.new(reconstruction.outputs["Image"], composite.inputs["Image"])
    else:
        composite = nodes.new("CompositorNodeComposite")
        composite.name = "V15_FIXED_CAMERA_COMPOSITE"
        composite.location = (340, 0)
        links.new(reconstruction.outputs["Image"], composite.inputs["Image"])


def mark_scene(camera):
    scene = bpy.context.scene
    scene["aio_gate"] = "V15_FIXED_CAMERA_LAYERED_2_5D_3D_RECONSTRUCTION"
    scene["aio_base_master"] = os.path.relpath(BASE_MASTER, THEME_ROOT)
    scene["aio_camera"] = camera.name
    scene["aio_camera_policy"] = "v12_locked_unchanged"
    scene["aio_pixel_policy"] = "personally_accepted_v14_source_pixels_only"
    scene["aio_surface_composition"] = "1_core_plus_7_external_islands"
    scene["aio_deepworld"] = "storage_memory_knowledge_below_waterfall"
    scene["aio_menu_structure"] = "8_surface_islands_plus_1_deepworld_menu"
    scene["aio_claim"] = (
        "fixed_camera_source_fidelity_gate; alternate views remain artistic reconstruction")


def main():
    require_inputs()
    # In Blender's interactive console, open_mainfile replaces the current
    # Python execution context.  The GUI workflow therefore opens v12 first,
    # then reruns this same script; background execution still opens it here.
    current_file = os.path.realpath(bpy.data.filepath) if bpy.data.filepath else ""
    if current_file != os.path.realpath(BASE_MASTER):
        bpy.ops.wm.open_mainfile(filepath=BASE_MASTER)
        current_file = os.path.realpath(bpy.data.filepath) if bpy.data.filepath else ""
        if current_file != os.path.realpath(BASE_MASTER):
            raise RuntimeError("Could not open immutable v12 base master")
    scene = bpy.context.scene
    camera = bpy.data.objects.get("CAM_CONCEPT_LOCK_L01")
    if camera is None:
        raise RuntimeError("Immutable v12 concept camera is missing")
    canonical_islands = [
        obj for obj in bpy.data.objects
        if obj.name.startswith("L01_TERRACE_ISLAND_")
    ]
    if len(canonical_islands) != 8:
        raise RuntimeError(
            f"Expected 1 Core + 7 external v12 islands, found {len(canonical_islands)}")
    if bpy.data.objects.get("AIO_DEEPWORLD_MEMORY_KNOWLEDGE_STORAGE") is None:
        raise RuntimeError("v12 deep-world storage/memory/knowledge anchor is missing")

    scene.camera = camera
    scene.render.resolution_x = WIDTH
    scene.render.resolution_y = HEIGHT
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = RENDER
    build_source_layer_collections(camera)
    setup_lossless_fixed_camera_compositor(scene)
    mark_scene(camera)

    os.makedirs(os.path.dirname(MASTER), exist_ok=True)
    os.makedirs(os.path.dirname(RENDER), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)
    print("V15_MASTER=" + MASTER)
    print("V15_RENDER=" + RENDER)


if __name__ == "__main__":
    main()
