import bpy
import csv
import math
import random
import struct
from pathlib import Path
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
ASSET_ROOT = ROOT / "assets" / "pixel-field-v18"
FIELD_FILE = ASSET_ROOT / "quiet_field_fhd_v22.bin"
SLIT_FILE = ASSET_ROOT / "quiet_slit_fhd_v22.csv"
MASTER = ROOT / "quiet_intelligence_pixel_particle_master_fhd_v22.blend"

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = "//renders/concept-camera/quiet_pixel_particle_fhd_v22.png"
scene.render.film_transparent = False
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
scene.view_settings.exposure = 0.0
scene.view_settings.gamma = 1.0
scene.frame_start = 1
scene.frame_end = 240

scene.world = bpy.data.worlds.new("QI_PIXEL_WORLD_V18")
scene.world.use_nodes = True
world_bg = scene.world.node_tree.nodes.get("Background")
world_bg.inputs["Color"].default_value = (0.0, 0.0, 0.0, 1.0)
world_bg.inputs["Strength"].default_value = 0.0

COLLECTIONS = [
    "00_MASTER_CONTROL", "10_FORM_SHELL", "11_IVORY_PEAK",
    "20_GOLD_INTERNAL", "30_CYAN_REFRACTION", "40_REFRACTIVE_SKIN",
    "50_DEPTH_ATMOSPHERE", "60_REVEAL_SYSTEM", "70_WORKSPACE_SYSTEM",
    "80_WIDGET_SYSTEM", "90_COMMUNICATION_SYSTEM", "95_STATE_RIG",
    "99_CAMERAS_LIGHTS"
]

def collection(name):
    value = bpy.data.collections.new(name)
    scene.collection.children.link(value)
    return value

cols = {name: collection(name) for name in COLLECTIONS}

def read_field(path):
    data = path.read_bytes()
    if data[:4] != b"QIPX":
        raise RuntimeError("Invalid Quiet pixel field magic")
    width, height, step, _reserved, count = struct.unpack_from("<HHHHI", data, 4)
    records = []
    offset = 16
    for _ in range(count):
        x, y, r, g, b, density = struct.unpack_from("<HHBBBB", data, offset)
        records.append((x, y, r, g, b, density))
        offset += 8
    return width, height, step, records

WIDTH, HEIGHT, STEP, RECORDS = read_field(FIELD_FILE)
WORLD_PER_PIXEL = 0.01

def srgb_to_linear(value):
    c = value / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def world_position(px, py, depth):
    return Vector((
        (px + STEP * 0.5 - WIDTH * 0.5) * WORLD_PER_PIXEL,
        depth,
        (py + STEP * 0.5 - HEIGHT * 0.5) * WORLD_PER_PIXEL,
    ))

def category(record):
    _x, _y, r, g, b, density = record
    luma = 0.2126 * r + 0.7152 * g + 0.0722 * b
    if density < 20 or luma < 7:
        return "fog"
    if b > r * 1.16 and g > r * 1.08:
        return "cyan"
    if r > b * 1.32 and r > g * 1.05 and luma < 125:
        return "gold"
    return "ivory"

groups = {"ivory": [], "gold": [], "cyan": [], "fog": []}
for record in RECORDS:
    groups[category(record)].append(record)

def vertex_color_material(name, emission_scale):
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    color = nodes.new("ShaderNodeVertexColor")
    color.layer_name = "Col"
    bsdf.inputs["Base Color"].default_value = (0.0, 0.0, 0.0, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.55
    bsdf.inputs["Specular IOR Level"].default_value = 0.18
    links.new(color.outputs["Color"], bsdf.inputs["Emission Color"])
    bsdf.inputs["Emission Strength"].default_value = emission_scale
    return material

materials = {
    "ivory": vertex_color_material("MAT_QI_PIXEL_IVORY_V18", 1.00),
    "gold": vertex_color_material("MAT_QI_PIXEL_GOLD_V18", 1.00),
    "cyan": vertex_color_material("MAT_QI_PIXEL_CYAN_V18", 1.08),
    "fog": vertex_color_material("MAT_QI_PIXEL_FOG_V18", 0.94),
}

collection_for = {
    "ivory": "11_IVORY_PEAK", "gold": "20_GOLD_INTERNAL",
    "cyan": "30_CYAN_REFRACTION", "fog": "50_DEPTH_ATMOSPHERE"
}

def build_pixel_particles(label, records, particle_size, depth_scale, wave_scale):
    rng = random.Random(1800 + len(label))
    half = particle_size * WORLD_PER_PIXEL * 0.5
    verts, faces, colors, phases = [], [], [], []
    for px, py, r, g, b, density in records:
        normalized_density = density / 255.0
        coordinate_noise = math.sin(px * 0.071 + py * 0.043)
        depth = depth_scale * coordinate_noise * (0.25 + 0.75 * normalized_density)
        center = world_position(px, py, depth)
        start = len(verts)
        verts.extend([
            (center.x - half, center.y, center.z - half),
            (center.x + half, center.y, center.z - half),
            (center.x + half, center.y, center.z + half),
            (center.x - half, center.y, center.z + half),
        ])
        faces.append((start, start + 1, start + 2, start + 3))
        linear = (srgb_to_linear(r), srgb_to_linear(g), srgb_to_linear(b), 1.0)
        colors.append(linear)
        phases.append(rng.uniform(0.0, math.tau))

    mesh = bpy.data.meshes.new("QI_PIXEL_" + label.upper() + "_DATA_V18")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    color_attribute = mesh.color_attributes.new(name="Col", type="FLOAT_COLOR", domain="CORNER")
    for polygon_index, polygon in enumerate(mesh.polygons):
        color = colors[polygon_index]
        for loop_index in polygon.loop_indices:
            color_attribute.data[loop_index].color = color

    obj = bpy.data.objects.new("QI_PIXEL_" + label.upper() + "_FIELD_V18", mesh)
    cols[collection_for[label]].objects.link(obj)
    obj.data.materials.append(materials[label])

    basis = obj.shape_key_add(name="Basis")
    wave_a = obj.shape_key_add(name="QI_DEPTH_WAVE_A")
    wave_b = obj.shape_key_add(name="QI_DEPTH_WAVE_B")
    for particle_index, phase in enumerate(phases):
        start = particle_index * 4
        px = records[particle_index][0]
        normalized_x = px / WIDTH
        amplitude = wave_scale * (0.25 + 0.75 * math.sin(math.pi * normalized_x) ** 2)
        a = math.sin(phase + px * 0.034)
        b = math.sin(phase + px * 0.041 + 2.2)
        for vertex_index in range(start, start + 4):
            co = basis.data[vertex_index].co
            # Most movement is along camera depth. Screen-space displacement is
            # deliberately sub-pixel in idle-adjacent states.
            wave_a.data[vertex_index].co = co + Vector((amplitude * 0.04 * a, amplitude * a, amplitude * 0.025 * a))
            wave_b.data[vertex_index].co = co + Vector((amplitude * 0.035 * b, amplitude * b, amplitude * 0.020 * b))

    for frame, a, b in [(1, 0.0, 0.0), (60, 0.65, 0.0), (120, 0.0, 0.55), (180, 0.0, 0.0), (240, 0.0, 0.0)]:
        wave_a.value = a; wave_a.keyframe_insert(data_path="value", frame=frame)
        wave_b.value = b; wave_b.keyframe_insert(data_path="value", frame=frame)
    return obj

particle_objects = [
    build_pixel_particles("ivory", groups["ivory"], 1.16, 0.085, 0.045),
    build_pixel_particles("gold", groups["gold"], 1.14, 0.10, 0.050),
    build_pixel_particles("cyan", groups["cyan"], 1.12, 0.12, 0.055),
    build_pixel_particles("fog", groups["fog"], 1.20, 0.16, 0.035),
]

def read_slit(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return [(int(row["x"]), int(row["y"]), int(row["r"]), int(row["g"]), int(row["b"])) for row in csv.DictReader(handle)]

def build_source_slit(records):
    records = [record for record in records if (0.2126 * record[2] + 0.7152 * record[3] + 0.0722 * record[4]) >= 7.0]
    width_px = 0.82
    half = width_px * WORLD_PER_PIXEL * 0.5
    verts, faces, colors = [], [], []
    for px, py, r, g, b in records:
        center = world_position(px, py, 0.12)
        start = len(verts)
        verts.extend([
            (center.x - WORLD_PER_PIXEL, center.y, center.z - half),
            (center.x + WORLD_PER_PIXEL, center.y, center.z - half),
            (center.x + WORLD_PER_PIXEL, center.y, center.z + half),
            (center.x - WORLD_PER_PIXEL, center.y, center.z + half),
        ])
        faces.append((start, start + 1, start + 2, start + 3))
        # The canonical source remains the brightest edge while retaining the
        # original local colour progression.
        boost = 1.20
        colors.append((
            min(1.0, srgb_to_linear(r) * boost),
            min(1.0, srgb_to_linear(g) * boost),
            min(1.0, srgb_to_linear(b) * boost), 1.0
        ))
    mesh = bpy.data.meshes.new("QI_PIXEL_SOURCE_SLIT_DATA_V18")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    attr = mesh.color_attributes.new(name="Col", type="FLOAT_COLOR", domain="CORNER")
    for polygon_index, polygon in enumerate(mesh.polygons):
        for loop_index in polygon.loop_indices:
            attr.data[loop_index].color = colors[polygon_index]
    obj = bpy.data.objects.new("QI_PIXEL_CANONICAL_SOURCE_SLIT_V18", mesh)
    cols["10_FORM_SHELL"].objects.link(obj)
    source_material = vertex_color_material("MAT_QI_PIXEL_SOURCE_SLIT_V18", 1.45)
    obj.data.materials.append(source_material)
    return obj

slit = build_source_slit(read_slit(SLIT_FILE))
slit_rig = bpy.data.objects.new("QI_PIXEL_SLIT_TILT_RIG_V18", None)
cols["95_STATE_RIG"].objects.link(slit_rig)
slit_rig.location = world_position(505, 516, 0.0)
slit_world = slit.matrix_world.copy()
slit.parent = slit_rig
slit.matrix_parent_inverse = slit_rig.matrix_world.inverted()
slit.matrix_world = slit_world
for frame, degrees in [(1, 0.0), (60, 0.65), (120, 0.0), (180, -0.65), (240, 0.0)]:
    slit_rig.rotation_euler[1] = math.radians(degrees)
    slit_rig.keyframe_insert(data_path="rotation_euler", index=1, frame=frame)

control = bpy.data.objects.new("QI_MASTER_CONTROL", None)
control.empty_display_type = "CIRCLE"
cols["00_MASTER_CONTROL"].objects.link(control)
for key, value in {
    "QI_STATE": "idle", "QI_SOURCE": "concept_pixel_field",
    "QI_PIXEL_WIDTH": WIDTH, "QI_PIXEL_HEIGHT": HEIGHT,
    "QI_SAMPLE_STEP": STEP, "QI_PARTICLE_CELLS": len(RECORDS),
    "QI_SLIT_TILT_DEGREES": 0.65,
    "BUILD_STATUS": "fhd_live_master_v22_pending_personal_review"
}.items():
    control[key] = value

for name, collection_name in [
    ("REVEAL_LEFT_RIGHT_ROOT", "60_REVEAL_SYSTEM"),
    ("WORKSPACE_FOLD_ROOT", "70_WORKSPACE_SYSTEM"),
    ("WIDGET_STATE_ROOT", "80_WIDGET_SYSTEM"),
    ("COMMUNICATION_RESPONSE_ROOT", "90_COMMUNICATION_SYSTEM")
]:
    root = bpy.data.objects.new(name, None)
    root.empty_display_type = "ARROWS"
    cols[collection_name].objects.link(root)

def point_at(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()

cam_data = bpy.data.cameras.new("CAM_CONCEPT_PIXEL_LOCKED_DATA")
cam = bpy.data.objects.new("CAM_CONCEPT_PIXEL_LOCKED", cam_data)
cols["99_CAMERAS_LIGHTS"].objects.link(cam)
cam.location = (0.0, -20.0, 0.0)
cam.data.type = "ORTHO"
cam.data.ortho_scale = HEIGHT * WORLD_PER_PIXEL
point_at(cam, (0.0, 0.0, 0.0))
cam["LOCKED_CONCEPT_CAMERA"] = True
scene.camera = cam

scene["QI_MASTER_VERSION"] = "pixel_particle_fhd_v22"
scene["QI_PERSONALLY_ACCEPTED"] = False
scene["QI_SOURCE_CONCEPT"] = "../concept.png"
scene["QI_FIELD_ASSET"] = "//assets/pixel-field-v18/quiet_field_fhd_v22.bin"
scene["QI_SLIT_ASSET"] = "//assets/pixel-field-v18/quiet_slit_fhd_v22.csv"
scene["QI_TECHNIQUE"] = "adaptive_fhd_concept_projection_with_depth_reactive_particles"

scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(MASTER), check_existing=False)
print("QI_PIXEL_MASTER_SAVED=" + str(MASTER))
print("QI_PIXEL_COUNTS=" + repr({key: len(value) for key, value in groups.items()}))
