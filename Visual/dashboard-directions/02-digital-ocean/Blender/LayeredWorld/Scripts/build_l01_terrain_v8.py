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
MASTER = os.path.join(ROOT, "Masters", "digital-ocean-layered-l01-terrace-architecture-v8.blend")
RENDER = os.path.join(ROOT, "Renders", "digital-ocean-layered-l01-terrace-architecture-v8.png")
TOP_RENDER = os.path.join(ROOT, "Renders", "digital-ocean-layered-l01-terrace-architecture-v8-composition-proof.png")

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
    dict(id="UPDATES_NEW_CAPABILITIES", role="updates_new_capabilities", cx=3.75, cy=3.45, sx=1.95, sy=1.12,
         height=1.34, phase=2.25, interval=.068, exponent=1.08,
         harmonics=((2,.13),(5,.07),(9,.03)), terrace=.24,
         peaks=((-0.34,.02,.17,.27),(.34,.08,.16,.27)), rotation=-.16),
    dict(id="CAPABILITIES", role="capabilities", cx=6.20, cy=.95, sx=1.45, sy=.95,
         height=1.18, phase=.70, interval=.087, exponent=1.24,
         harmonics=((3,.16),(6,.055),(11,.025)), terrace=.12,
         peaks=((.18,.10,.22,.19),), rotation=.20),
    dict(id="CONNECTIONS", role="connections", cx=-6.25, cy=.10, sx=1.88, sy=.93,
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


def cliff_edge(x):
    """Reference-guided rim: it bends inward between the first two front islands."""
    inlet = .94*math.exp(-((x+1.45)/1.16)**2)
    protect_left = .22*math.exp(-((x+4.15)/1.05)**2)
    protect_middle = .20*math.exp(-((x-1.55)/1.10)**2)
    return -3.58 + inlet-protect_left-protect_middle + .13*math.sin(x*.74)


def seabed_height(x, y):
    base = -0.48 + .038*low_noise(x, y) + .014*math.sin(x*2.8-y*.7)
    edge = cliff_edge(x)
    descent = max(0.0, min(1.0, (edge-y)/1.62))
    # Larger negative terrace rhythm than the islands: broad shelves and
    # clearly readable drops into the foreground abyss.
    step_height = .43 + .035*math.sin(x*.47)
    depth_raw = 3.45*smoothstep(0.0, 1.0, descent)
    depth = math.floor(depth_raw/step_height)*step_height
    return base-depth


def footprint(spec, level, count, segments=144):
    """One coherent but irregular, strictly shrinking terrace footprint."""
    phase = spec["phase"]
    progress = level/max(1, count-1)
    scale = max(.16, (1.0-progress*.91)**.74)
    # Centre drift creates a natural crown while keeping each next footprint
    # safely inside its predecessor.
    drift_x = spec["sx"]*.055*math.sin(progress*2.6+phase)*progress
    drift_y = spec["sy"]*.045*math.cos(progress*2.2-phase)*progress
    points = []
    for index in range(segments):
        angle = math.tau*index/segments
        profile = 1.0
        for harmonic_index, (frequency, amplitude) in enumerate(spec["harmonics"]):
            direction = -1.0 if harmonic_index % 2 else 1.0
            profile += amplitude*math.sin(
                frequency*angle+direction*phase*(.72+.19*harmonic_index)
            )
        # Fine per-level change is much smaller than the radial retreat, so no
        # upper terrace can become larger than the one below it.
        profile *= 1.0 + .012*math.sin(angle*(5+level%3)+phase+level*.37)
        px = spec["sx"]*scale*profile*math.cos(angle)
        py = spec["sy"]*scale*profile*math.sin(angle)
        cr, sr = math.cos(spec["rotation"]), math.sin(spec["rotation"])
        x = spec["cx"] + drift_x + px*cr-py*sr
        y = spec["cy"] + drift_y + px*sr+py*cr
        points.append((x, y))
    return points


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


def build_seabed(target_collection, material):
    verts, faces = [], []
    for j in range(ROWS+1):
        y = YMIN+(YMAX-YMIN)*j/ROWS
        for i in range(COLS+1):
            x = XMIN+(XMAX-XMIN)*i/COLS
            z = seabed_height(x, y)
            verts.append((x, y, z))
    stride = COLS+1
    for j in range(ROWS):
        for i in range(COLS):
            a = j*stride+i
            faces.append((a, a+1, a+stride+1, a+stride))
    mesh = bpy.data.meshes.new("MESH_L01_CONTINUOUS_SEABED_AND_NEGATIVE_TERRACES")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("L01_CONTINUOUS_SEABED_AND_NEGATIVE_TERRACES", mesh)
    target_collection.objects.link(obj)
    obj.data.materials.append(material)
    bevel = obj.modifiers.new("L01_SOFT_NORMALS", "SMOOTH")
    bevel.factor = 0.12
    bevel.iterations = 2
    return obj


def build_island_terraces(target_collection, spec, material):
    """Build stacked horizontal polygonal prisms from the seabed upward."""
    count = max(7, int(round(spec["height"]/spec["interval"])))
    base_z = -0.46
    current_z = base_z
    verts, faces = [], []
    segments = 144

    for level in range(count):
        variation = 1.0 + .13*math.sin(level*1.71+spec["phase"]*2.3)
        layer_height = spec["height"]/count*variation
        lower_z, upper_z = current_z, current_z+layer_height
        ring = footprint(spec, level, count, segments)
        offset = len(verts)
        # Bottom and top perimeter plus top centre.  The footprint is star-like
        # around its own centre, so a centre fan remains deterministic.
        verts.extend((x, y, lower_z) for x, y in ring)
        verts.extend((x, y, upper_z) for x, y in ring)
        centre_x = sum(x for x, _ in ring)/segments
        centre_y = sum(y for _, y in ring)/segments
        centre_index = len(verts)
        verts.append((centre_x, centre_y, upper_z))

        for index in range(segments):
            nxt = (index+1) % segments
            bottom_a = offset+index
            bottom_b = offset+nxt
            top_a = offset+segments+index
            top_b = offset+segments+nxt
            faces.append((bottom_a, bottom_b, top_b, top_a))
            faces.append((centre_index, top_a, top_b))
        current_z = upper_z

    mesh = bpy.data.meshes.new("MESH_L01_TERRACES_"+spec["id"])
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("L01_TERRACE_ISLAND_"+spec["id"], mesh)
    target_collection.objects.link(obj)
    obj.data.materials.append(material)
    obj["aio_role"] = spec["role"]
    obj["aio_terrace_count"] = count
    obj["aio_geometry_principle"] = "stacked_shrinking_horizontal_prisms"
    return obj, current_z


def build_terrain(target_collection):
    material = terrain_material()
    build_seabed(target_collection, material)
    tops = {}
    for spec in ISLANDS:
        _obj, top = build_island_terraces(target_collection, spec, material)
        tops[spec["id"]] = top
    return tops


def build_semantic_anchors(target_collection, tops):
    for spec in ISLANDS:
        x, y = spec["cx"], spec["cy"]
        z = tops[spec["id"]]+.18
        anchor = bpy.data.objects.new("AIO_ISLAND_"+spec["id"], None)
        target_collection.objects.link(anchor)
        anchor.location = (x, y, z)
        anchor.empty_display_type = "SPHERE"
        anchor.empty_display_size = .16
        anchor["aio_role"] = spec["role"]
        anchor["aio_layer"] = "L01_TERRAIN"
        anchor["aio_hidden_geometry"] = "documented_artistic_reconstruction"

    # Functional anchor for the later L03 waterfall/deep-world composition.
    # It is not an additional surface island.
    deep = bpy.data.objects.new("AIO_DEEPWORLD_MEMORY_KNOWLEDGE_STORAGE", None)
    target_collection.objects.link(deep)
    deep.location = (-1.45, -3.72, -2.45)
    deep.empty_display_type = "CUBE"
    deep.empty_display_size = .24
    deep["aio_role"] = "memory_knowledge_storage"
    deep["aio_layer"] = "L01_DEEPWORLD_ANCHOR_FOR_L03"
    deep["aio_surface_island"] = False
    deep["aio_visual_region"] = "beneath_foreground_cliff_and_future_waterfall"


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
    tops = build_terrain(terrain_col)
    build_semantic_anchors(anchors_col, tops)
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
