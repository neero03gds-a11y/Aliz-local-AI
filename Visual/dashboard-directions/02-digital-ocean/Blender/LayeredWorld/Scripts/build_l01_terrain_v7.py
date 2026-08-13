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
MASTER = os.path.join(ROOT, "Masters", "digital-ocean-layered-l01-terrain-v7.blend")
RENDER = os.path.join(ROOT, "Renders", "digital-ocean-layered-l01-terrain-v7.png")
TOP_RENDER = os.path.join(ROOT, "Renders", "digital-ocean-layered-l01-terrain-v7-composition-proof.png")

W, H = 1688, 932
XMIN, XMAX = -9.6, 9.6
YMIN, YMAX = -5.4, 9.0
COLS, ROWS = 560, 360


ISLANDS = [
    # Each island carries its own silhouette harmonics, coast exponent,
    # terrace rhythm and local crown/ridge vocabulary.
    dict(id="CORE", role="core", cx=0.0, cy=0.45, sx=2.90, sy=1.92,
         height=1.92, phase=.35, interval=.090, exponent=1.04,
         harmonics=((2,.09),(3,.13),(5,.065),(8,.025)), terrace=.19,
         peaks=((-0.24,.10,.18,.34),(.28,-.08,.11,.25)), rotation=-.08),
    dict(id="TASKS_PROJECTS", role="tasks_projects", cx=-5.20, cy=3.15, sx=1.72, sy=1.05,
         height=1.08, phase=1.10, interval=.075, exponent=1.18,
         harmonics=((3,.10),(4,.12),(7,.045)), terrace=.15,
         peaks=((-0.30,.02,.13,.24),(.28,.12,.08,.20)), rotation=.12),
    dict(id="MEMORY_KNOWLEDGE_STORAGE", role="memory_knowledge_storage", cx=3.75, cy=3.45, sx=1.95, sy=1.12,
         height=1.34, phase=2.25, interval=.068, exponent=1.08,
         harmonics=((2,.13),(5,.07),(9,.03)), terrace=.24,
         peaks=((-0.34,.02,.17,.27),(.34,.08,.16,.27)), rotation=-.16),
    dict(id="CAPABILITIES", role="capabilities", cx=6.20, cy=.95, sx=1.45, sy=.95,
         height=1.18, phase=.70, interval=.087, exponent=1.24,
         harmonics=((3,.16),(6,.055),(11,.025)), terrace=.12,
         peaks=((.18,.10,.22,.19),), rotation=.20),
    dict(id="INTEGRATIONS_CONNECTIONS", role="integrations_connections", cx=-6.25, cy=.10, sx=1.88, sy=.93,
         height=.92, phase=1.65, interval=.061, exponent=1.34,
         harmonics=((2,.18),(4,.08),(7,.035)), terrace=.20,
         peaks=((-0.42,0,.12,.20),(.42,.02,.12,.20)), rotation=-.25),
    dict(id="AI_SERVICES", role="ai_services", cx=-4.15, cy=-2.30, sx=1.80, sy=1.14,
         height=1.26, phase=2.80, interval=.092, exponent=1.12,
         harmonics=((3,.08),(5,.12),(8,.035)), terrace=.17,
         peaks=((-.16,.18,.24,.22),), rotation=.18),
    dict(id="SYSTEM_ENVIRONMENT_MONITORS", role="system_environment_monitors", cx=1.55, cy=-2.45, sx=1.86, sy=.98,
         height=1.02, phase=.20, interval=.055, exponent=1.28,
         harmonics=((4,.12),(6,.06),(10,.025)), terrace=.27,
         peaks=((-0.25,.04,.10,.24),(.26,.06,.10,.24)), rotation=-.05),
    dict(id="AUTOMATION", role="automation", cx=5.35, cy=-2.05, sx=1.78, sy=1.08,
         height=1.30, phase=1.95, interval=.082, exponent=1.16,
         harmonics=((3,.14),(5,.05),(9,.04)), terrace=.15,
         peaks=((.28,-.02,.20,.22),(-.18,.10,.07,.20)), rotation=.30),
    dict(id="SECURITY_POLICY_APPROVALS", role="security_policy_approvals", cx=.15, cy=4.65, sx=1.38, sy=.78,
         height=.82, phase=2.55, interval=.048, exponent=1.42,
         harmonics=((4,.10),(8,.035)), terrace=.31,
         peaks=((0,0,.08,.30),), rotation=.02),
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
    cx, cy = spec["cx"], spec["cy"]
    sx, sy = spec["sx"], spec["sy"]
    height, phase = spec["height"], spec["phase"]
    interval = spec["interval"]
    # Domain warping keeps the footprint organic while preserving a coherent
    # profile across all terrace levels.
    wx = x + 0.18*math.sin(y*0.71+phase) + 0.07*math.sin(x*1.43-phase)
    wy = y + 0.15*math.sin(x*0.59-phase) + 0.06*math.cos(y*1.19+phase)
    dx0, dy0 = (wx-cx)/sx, (wy-cy)/sy
    cr, sr = math.cos(spec["rotation"]), math.sin(spec["rotation"])
    dx, dy = dx0*cr-dy0*sr, dx0*sr+dy0*cr
    angle = math.atan2(dy, dx)
    radius = math.sqrt(dx*dx+dy*dy)
    profile = 1.0
    for index, (frequency, amplitude) in enumerate(spec["harmonics"]):
        direction = -1.0 if index % 2 else 1.0
        profile += amplitude*math.sin(frequency*angle+direction*phase*(.72+.19*index))
    t = max(0.0, 1.0-radius/max(0.70, profile))
    if t <= 0.0:
        return 0.0
    # Wide soft shelf at the coast, tighter terraces near the summit.
    # Wide terraced mesa profile instead of a repeated mountain/pyramid. The
    # old exponent still differentiates coast/crown tension, but the S-curve
    # creates a calm shoulder and broad summit characteristic of the overview.
    crown_power = .58 + .28*max(0.0, spec["exponent"]-1.0)
    raw = height*.82*(smoothstep(0.0,1.0,t)**crown_power)
    # Local secondary crowns/ridges produce recognisably different islands.
    for px, py, amplitude, width in spec["peaks"]:
        dist2=(dx-px)**2+(dy-py)**2
        raw += height*amplitude*.42*math.exp(-dist2/max(.02,width*width))*smoothstep(0.02,.35,t)
    varying_interval = interval*(1.0+0.16*math.sin(angle*4.0+phase))
    # Long horizontal platforms separated by short, softened risers.  The
    # height alone selects each terrace, therefore its visible surface stays
    # level even where the footprint bends organically.
    scaled = raw/varying_interval
    level = math.floor(scaled)
    fraction = scaled-level
    flat_fraction = .76 + .08*min(1.0, spec["terrace"]/.31)
    rise = smoothstep(flat_fraction, 1.0, fraction)
    terraced = (level+rise)*varying_interval
    # Preserve a soft shoreline before the horizontal steps take over.
    terrace_weight = .90*smoothstep(.025, .15, t)
    return raw*(1.0-terrace_weight)+terraced*terrace_weight


def terrain_height(x, y):
    seabed = -0.48 + 0.055*low_noise(x, y) + 0.025*math.sin(x*2.8-y*0.7)
    # Real foreground shelf and cliff. The lower water mass will later descend
    # across the same edge in L03.
    edge = -3.48 + 0.34*math.sin(x*0.66) + 0.13*math.sin(x*1.73+0.4)
    # A short transition produces a readable cliff face followed by the deep
    # foreground basin, instead of turning the whole foreground into a ramp.
    front = smoothstep(edge+0.05, edge-0.42, y)
    cliff_drop = 3.10*front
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


def build_semantic_anchors(target_collection):
    for spec in ISLANDS:
        x, y = spec["cx"], spec["cy"]
        z = terrain_height(x, y)+.18
        anchor = bpy.data.objects.new("AIO_ISLAND_"+spec["id"], None)
        target_collection.objects.link(anchor)
        anchor.location = (x, y, z)
        anchor.empty_display_type = "SPHERE"
        anchor.empty_display_size = .16
        anchor["aio_role"] = spec["role"]
        anchor["aio_layer"] = "L01_TERRAIN"
        anchor["aio_hidden_geometry"] = "documented_artistic_reconstruction"


def add_lights():
    for name, location, color, energy, size in [
        ("L01_KEY_TEAL", (-6.0, -4.0, 8.5), "4cb8c3", 730, 7.0),
        ("L01_CORE_WARM", (0.0, 0.0, 7.0), "d7a45f", 920, 5.0),
        ("L01_RIM", (5.0, 5.0, 7.0), "67b9bd", 520, 6.0),
        ("L01_CLIFF_FILL", (0.0, -7.8, 1.2), "1c7785", 610, 7.5),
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
    cam.location = (0.0, -19.2, 13.7)
    target = Vector((0.0, 0.55, -0.52))
    cam.rotation_euler = (target-cam.location).to_track_quat("-Z", "Y").to_euler()
    data.lens = 47
    bpy.context.scene.camera = cam
    return cam


def add_top_camera():
    data = bpy.data.cameras.new("CAM_L01_COMPOSITION_PROOF")
    cam = bpy.data.objects.new("CAM_L01_COMPOSITION_PROOF", data)
    bpy.context.collection.objects.link(cam)
    cam.location = (0.0, .55, 19.8)
    cam.rotation_euler = (Vector((0.0,.55,-.35))-cam.location).to_track_quat("-Z", "Y").to_euler()
    data.type = "ORTHO"
    data.ortho_scale = 20.8
    return cam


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
    anchors_col = collection("LW_TERRAIN_ANCHORS")
    collection("LW_MICROSTRUCTURE").hide_render = True
    collection("LW_WATER").hide_render = True
    collection("LW_ENERGY_NETWORK").hide_render = True
    collection("LW_ATMOSPHERE").hide_render = True
    build_terrain(terrain_col)
    build_semantic_anchors(anchors_col)
    add_lights()
    concept_cam = add_camera()
    top_cam = add_top_camera()
    os.makedirs(os.path.dirname(MASTER), exist_ok=True)
    os.makedirs(os.path.dirname(RENDER), exist_ok=True)
    bpy.context.scene.camera = concept_cam
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)
    bpy.ops.render.render(write_still=True)
    bpy.context.scene.camera = top_cam
    bpy.context.scene.render.filepath = TOP_RENDER
    bpy.ops.render.render(write_still=True)
    bpy.context.scene.camera = concept_cam
    bpy.context.scene.render.filepath = RENDER
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)


if __name__ == "__main__":
    main()
