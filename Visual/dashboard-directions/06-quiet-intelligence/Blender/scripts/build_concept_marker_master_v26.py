import bpy
import json
import math
import random
import struct
from pathlib import Path
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets" / "concept-markers-v26"
MANIFEST = json.loads((ASSETS / "concept_marker_manifest_v26.json").read_text(encoding="utf-8"))
MASTER = ROOT / "quiet_intelligence_concept_markers_fhd_v26.blend"

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.film_transparent = False
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
scene.frame_start, scene.frame_end = 1, 120
scene.world = bpy.data.worlds.new("QI_CONCEPT_MARKER_WORLD_V26")
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs["Color"].default_value = (0, 0, 0, 1)
scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0

collection = bpy.data.collections.new("60_CONCEPT_DERIVED_REVEAL_SYSTEM_V26")
scene.collection.children.link(collection)
camera_collection = bpy.data.collections.new("99_CAMERAS_V26")
scene.collection.children.link(camera_collection)

SCALE_X = 1920 / MANIFEST["source_width"]
SCALE_Y = 1080 / MANIFEST["source_height"]
WORLD_PER_PIXEL = 0.01

PALETTE = {
    "soft_blue": (0.20, 0.52, 0.95),
    "soft_violet": (0.58, 0.30, 0.90),
    "soft_orange": (0.95, 0.43, 0.16),
    "soft_red": (0.90, 0.22, 0.24),
    "soft_green": (0.30, 0.72, 0.48),
}

MENUS = [
    ("system_status", "Rendszerállapot", "System status", "soft_blue", "bottom_write"),
    ("approvals", "Jóváhagyások", "Approvals", "soft_violet", "bottom_dictate"),
    ("ai_services", "AI-szolgáltatók", "AI services", "soft_orange", "bottom_conversation"),
    ("owner_continuity", "Tulajdonos és folytonosság", "Owner and continuity", "soft_red", "bottom_write"),
    ("notifications_activity", "Értesítések és aktivitás", "Notifications and activity", "soft_green", "bottom_dictate"),
]

def srgb_to_linear(value):
    c = value / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def read_marker(name):
    path = ASSETS / MANIFEST["markers"][name]["asset"]
    data = path.read_bytes()
    if data[:4] != b"QIMK":
        raise RuntimeError("Invalid marker asset")
    width, height, x0, y0, count = struct.unpack_from("<HHHHI", data, 4)
    records, offset = [], 16
    for _ in range(count):
        records.append(struct.unpack_from("<HHBBBB", data, offset))
        offset += 8
    return width, height, records

SOURCE = read_marker("side_vertical")
TARGETS = {name: read_marker(name) for name in ("bottom_write", "bottom_dictate", "bottom_conversation")}

def weighted_resample(marker, count, seed):
    width, height, records = marker
    rng = random.Random(seed)
    weights = [max(1, record[5]) for record in records]
    selected = rng.choices(records, weights=weights, k=count)
    return width, height, selected

def material():
    mat = bpy.data.materials.new("MAT_QI_CONCEPT_PIXEL_V26")
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes["Principled BSDF"]
    colour = nodes.new("ShaderNodeVertexColor")
    colour.layer_name = "Col"
    links.new(colour.outputs["Color"], bsdf.inputs["Emission Color"])
    bsdf.inputs["Emission Strength"].default_value = 1.0
    bsdf.inputs["Roughness"].default_value = 0.62
    return mat

MAT = material()

def local_position(record, marker_width, marker_height, scale=1.0):
    x, top_y = record[0], record[1]
    return Vector(((x - marker_width / 2) * SCALE_X * WORLD_PER_PIXEL * scale, 0, (marker_height / 2 - top_y) * SCALE_Y * WORLD_PER_PIXEL * scale))

def build_menu(index, spec):
    slug, hu, en, accent_name, target_name = spec
    source_w, source_h, source_records = weighted_resample(SOURCE, 1800, 2600 + index)
    target_w, target_h, target_records = weighted_resample(TARGETS[target_name], 1800, 3600 + index)
    accent = PALETTE[accent_name]
    verts, hover_verts, faces, colours = [], [], [], []
    for particle, (source_record, target_record) in enumerate(zip(source_records, target_records)):
        source = local_position(source_record, source_w, source_h, 1.0)
        target = local_position(target_record, target_w, target_h, 1.0)
        phase = particle * 0.071
        source.y = 0.018 * math.sin(phase)
        target.y = 0.032 * math.sin(phase + 0.7)
        half = 0.0048 + 0.004 * (source_record[5] / 255)
        start = len(verts)
        for centre, output in ((source, verts), (target, hover_verts)):
            output.extend([(centre.x-half,centre.y,centre.z-half),(centre.x+half,centre.y,centre.z-half),(centre.x+half,centre.y,centre.z+half),(centre.x-half,centre.y,centre.z+half)])
        faces.append((start, start+1, start+2, start+3))
        r, g, b, density = source_record[2], source_record[3], source_record[4], source_record[5]
        blend = 0.10 * (1.0 - density / 255)
        rgb = tuple((1-blend)*(c/255) + blend*a for c, a in zip((r,g,b), accent))
        colours.append(tuple(srgb_to_linear(round(v*255)) for v in rgb) + (1.0,))

    mesh = bpy.data.meshes.new("QI_CONCEPT_MARKER_" + slug.upper() + "_DATA_V26")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    attr = mesh.color_attributes.new(name="Col", type="FLOAT_COLOR", domain="CORNER")
    for polygon, colour in zip(mesh.polygons, colours):
        for loop in polygon.loop_indices:
            attr.data[loop].color = colour
    obj = bpy.data.objects.new("QI_CONCEPT_MARKER_" + slug.upper() + "_V26", mesh)
    collection.objects.link(obj)
    obj.data.materials.append(MAT)
    obj.location = (5.2, 0.0, 2.65 - index * 1.28)
    basis = obj.shape_key_add(name="Basis")
    reveal = obj.shape_key_add(name="QI_CONCEPT_VERTICAL_TO_HORIZONTAL")
    for vi, coordinate in enumerate(hover_verts):
        reveal.data[vi].co = coordinate
    # Flow timing: idle hold, quiet transition, readable hover hold, return.
    for frame, value in ((1,0.0),(20,0.0),(48,1.0),(92,1.0),(120,0.0)):
        reveal.value = value
        reveal.keyframe_insert(data_path="value", frame=frame)
    obj["SOURCE_ASSET"] = "side_vertical_fhd_v26.bin"
    obj["TARGET_ASSET"] = MANIFEST["markers"][target_name]["asset"]
    obj["LABEL_HU"], obj["LABEL_EN"] = hu, en
    obj["ACCENT"] = accent_name
    obj["TEXT_LIGHT_DIRECTION"] = "from_below"
    obj["LIVE_TEXT_REQUIRED"] = True

for index, menu in enumerate(MENUS):
    build_menu(index, menu)

camera_data = bpy.data.cameras.new("CAM_QI_CONCEPT_MARKER_DETAIL_DATA_V26")
camera = bpy.data.objects.new("CAM_QI_CONCEPT_MARKER_DETAIL_V26", camera_data)
camera_collection.objects.link(camera)
camera.location = (5.2, -18.0, 0.1)
camera.data.type = "ORTHO"
camera.data.ortho_scale = 7.4
camera.rotation_euler = (Vector((5.2, 0, 0.1)) - camera.location).to_track_quat("-Z", "Y").to_euler()
scene.camera = camera
scene["QI_CANONICAL_VISUAL_BASE"] = "fhd_v22"
scene["QI_MARKER_SOURCE_CONCEPT"] = "../quiet-intelligence-dashboard-static-v2.png"
scene["QI_MARKER_METHOD"] = "direct_concept_pixel_fields_morphed_between_canonical_markers"
scene["QI_MARKER_VERSION"] = "v26"
scene["QI_PERSONALLY_ACCEPTED"] = False
scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(MASTER), check_existing=False)
print("QI_CONCEPT_MARKER_MASTER_V26=" + str(MASTER))
