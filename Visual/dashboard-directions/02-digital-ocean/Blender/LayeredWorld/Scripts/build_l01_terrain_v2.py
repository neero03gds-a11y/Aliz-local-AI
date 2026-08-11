"""Build L01 terrain architecture for the Digital Ocean layered world.

The reference is a visual target. Hidden underwater and backside geometry is a
documented artistic reconstruction, not extracted ground truth.
"""

import bpy
import math
import os
from mathutils import Vector


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
MASTER = os.path.join(ROOT, "Masters", "digital-ocean-layered-l01-terrain-v2.blend")
RENDER = os.path.join(ROOT, "Renders", "digital-ocean-layered-l01-terrain-v2.png")

W, H = 1688, 932
XMIN, XMAX = -9.6, 9.6
YMIN, YMAX = -5.4, 9.0
COLS, ROWS = 560, 360


ISLANDS = [
    # name, cx, cy, sx, sy, height, phase, terrace interval
    ("CORE", 0.0, 0.15, 3.25, 2.05, 2.42, 0.35, 0.115),
    ("D01", -5.35, 0.95, 1.75, 1.08, 1.15, 1.10, 0.082),
    ("D02", -4.35, 3.25, 1.38, 0.90, 0.98, 2.25, 0.075),
    ("D03", -1.85, 4.15, 1.48, 0.92, 1.08, 0.70, 0.078),
    ("D04", 2.15, 4.05, 1.55, 0.96, 1.08, 1.65, 0.078),
    ("D05", 5.05, 2.60, 1.58, 1.00, 1.15, 2.80, 0.082),
    ("D06", 5.15, -0.25, 1.72, 1.08, 1.22, 0.20, 0.085),
    ("D07", 2.25, -2.55, 1.75, 1.12, 1.22, 1.95, 0.087),
    ("D08", -3.80, -2.25, 1.95, 1.22, 1.35, 2.55, 0.090),
]


def rgba(value, alpha=1.0):
    value = value.lstrip("#")
    return tuple(int(value[i:i+2], 16)/255 for i in (0, 2, 4)) + (alpha,)


def smoothstep(a, b, value):
    t = max(0.0, min(1.0, (value-a)/(b-a)))
    return t*t*(3.0-2.0*t)


def hash2(x, y):
    return (math.sin(x*127.1+y*311.7)*43758.5453) % 1.0


def low_noise(x, y):
    return (
        0.55*math.sin(x*0.83 + math.sin(y*0.37))
        + 0.28*math.sin(y*1.31 + x*0.19)
        + 0.17*math.sin((x+y)*2.17)
    )


def island_height(x, y, spec):
    _, cx, cy, sx, sy, height, phase, interval = spec
    # Domain warping keeps the footprint organic while preserving a coherent
    # profile across all terrace levels.
    wx = x + 0.18*math.sin(y*0.71+phase) + 0.07*math.sin(x*1.43-phase)
    wy = y + 0.15*math.sin(x*0.59-phase) + 0.06*math.cos(y*1.19+phase)
    dx, dy = (wx-cx)/sx, (wy-cy)/sy
    angle = math.atan2(dy, dx)
    radius = math.sqrt(dx*dx+dy*dy)
    profile = (
        1.0
        + 0.14*math.sin(3*angle+phase)
        + 0.075*math.sin(5*angle-phase*0.73)
        + 0.040*math.sin(8*angle+phase*1.17)
        + 0.025*math.sin(13*angle-phase*1.81)
    )
    t = max(0.0, 1.0-radius/max(0.70, profile))
    if t <= 0.0:
        return 0.0
    # Wide soft shelf at the coast, tighter terraces near the summit.
    raw = height*(t**0.76)
    varying_interval = interval*(1.0+0.16*math.sin(angle*4.0+phase))
    quantized = math.floor(raw/varying_interval)*varying_interval
    terrace_mix = 0.16 + 0.08*smoothstep(0.12, 0.80, t)
    return raw*(1.0-terrace_mix)+quantized*terrace_mix


def terrain_height(x, y):
    seabed = -0.48 + 0.055*low_noise(x, y) + 0.025*math.sin(x*2.8-y*0.7)
    # Real foreground shelf and cliff. The lower water mass will later descend
    # across the same edge in L03.
    edge = -3.70 + 0.30*math.sin(x*0.66) + 0.12*math.sin(x*1.73+0.4)
    front = smoothstep(edge+0.12, YMIN, y)
    cliff_drop = 2.50*front
    islands = [island_height(x, y, spec) for spec in ISLANDS]
    # Soft union avoids stacked disconnected island objects.
    primary = max(islands)
    secondary = sum(v*v for v in islands if v < primary)**0.5*0.08
    return seabed - cliff_drop + primary + secondary


def clean_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for collection in list(bpy.data.collections):
        if collection.name != "Collection":
            bpy.data.collections.remove(collection)


def collection(name):
    col = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if col.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(col)
    return col


def move_to_collection(obj, target):
    for col in list(obj.users_collection):
        col.objects.unlink(obj)
    target.objects.link(obj)


def terrain_material():
    mat = bpy.data.materials.new("MAT_L01_TERRAIN_GRAPHITE_TEAL")
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    for node in list(nodes):
        nodes.remove(node)
    out = nodes.new("ShaderNodeOutputMaterial")
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    noise = nodes.new("ShaderNodeTexNoise")
    noise.noise_dimensions = "4D"
    noise.inputs["Scale"].default_value = 3.8
    noise.inputs["Detail"].default_value = 8.0
    noise.inputs["Roughness"].default_value = 0.67
    noise.inputs["Distortion"].default_value = 1.3
    noise.inputs["W"].default_value = 0.31
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.22
    ramp.color_ramp.elements[0].color = rgba("010509")
    ramp.color_ramp.elements[1].position = 0.82
    ramp.color_ramp.elements[1].color = rgba("12363a")
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.20
    bump.inputs["Distance"].default_value = 0.055
    bsdf.inputs["Roughness"].default_value = 0.54
    bsdf.inputs["Metallic"].default_value = 0.10
    bsdf.inputs["Emission Color"].default_value = rgba("06191c")
    bsdf.inputs["Emission Strength"].default_value = 0.07
    links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    links.new(noise.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def build_terrain(target_collection):
    verts, faces = [], []
    for j in range(ROWS+1):
        y = YMIN+(YMAX-YMIN)*j/ROWS
        for i in range(COLS+1):
            x = XMIN+(XMAX-XMIN)*i/COLS
            z = terrain_height(x, y)
            verts.append((x, y, z))
    stride = COLS+1
    for j in range(ROWS):
        for i in range(COLS):
            a = j*stride+i
            faces.append((a, a+1, a+stride+1, a+stride))
    mesh = bpy.data.meshes.new("MESH_L01_CONTINUOUS_TERRAIN")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("L01_CONTINUOUS_TERRAIN", mesh)
    target_collection.objects.link(obj)
    obj.data.materials.append(terrain_material())
    bevel = obj.modifiers.new("L01_SOFT_NORMALS", "SMOOTH")
    bevel.factor = 0.26
    bevel.iterations = 3
    return obj


def add_lights():
    for name, location, color, energy, size in [
        ("L01_KEY_TEAL", (-6.0, -4.0, 8.5), "4cb8c3", 730, 7.0),
        ("L01_CORE_WARM", (0.0, 0.0, 7.0), "d7a45f", 920, 5.0),
        ("L01_RIM", (5.0, 5.0, 7.0), "67b9bd", 520, 6.0),
    ]:
        data = bpy.data.lights.new(name, "AREA")
        data.color = rgba(color)[:3]
        data.energy = energy
        data.shape = "DISK"
        data.size = size
        obj = bpy.data.objects.new(name, data)
        bpy.context.collection.objects.link(obj)
        obj.location = location


def add_camera():
    data = bpy.data.cameras.new("CAM_CONCEPT_LOCK_L01")
    cam = bpy.data.objects.new("CAM_CONCEPT_LOCK_L01", data)
    bpy.context.collection.objects.link(cam)
    cam.location = (0.0, -15.7, 11.2)
    target = Vector((0.0, 0.55, -0.25))
    cam.rotation_euler = (target-cam.location).to_track_quat("-Z", "Y").to_euler()
    data.lens = 50
    bpy.context.scene.camera = cam


def setup_scene():
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = W
    scene.render.resolution_y = H
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = RENDER
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = rgba("000206")
    bg.inputs["Strength"].default_value = 0.025


def main():
    clean_scene()
    setup_scene()
    terrain_col = collection("LW_TERRAIN")
    collection("LW_MICROSTRUCTURE").hide_render = True
    collection("LW_WATER").hide_render = True
    collection("LW_ENERGY_NETWORK").hide_render = True
    collection("LW_ATMOSPHERE").hide_render = True
    build_terrain(terrain_col)
    add_lights()
    add_camera()
    os.makedirs(os.path.dirname(MASTER), exist_ok=True)
    os.makedirs(os.path.dirname(RENDER), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
