"""Build the v12 raised-water Digital Ocean look-development proof.

The accepted v8 terrace geometry and cameras are deliberately preserved.  This
version adds only material hierarchy and surface-bound luminous microstructure.
The reference is a visual target. Hidden underwater and backside geometry is a
documented artistic reconstruction, not extracted ground truth.
"""

import bpy
import math
import os
import random
from mathutils import Vector


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
MASTER = os.path.join(ROOT, "Masters", "digital-ocean-layered-l03-water-lookdev-v12.blend")
RENDER = os.path.join(ROOT, "Renders", "digital-ocean-layered-l03-water-lookdev-v12.png")
TOP_RENDER = os.path.join(ROOT, "Renders", "digital-ocean-layered-l03-water-lookdev-v12-composition-proof.png")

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

# One shared physical sea level: 2/5 of the mean island height above the
# accepted seabed datum. Lower terraces submerge; upper terraces remain dry.
SEABED_DATUM = -0.46
WATER_LEVEL = SEABED_DATUM + .40*(sum(item["height"] for item in ISLANDS)/len(ISLANDS))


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


def layered_surface_material(name, dark, light, emission, emission_strength,
                             roughness=.42, metallic=.12, transmission=.0):
    """Dark layered material; light comes from sparse structure, not a flat coat."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    for node in list(nodes):
        nodes.remove(node)
    out = nodes.new("ShaderNodeOutputMaterial")
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    tex = nodes.new("ShaderNodeTexCoord")
    noise = nodes.new("ShaderNodeTexNoise")
    noise.noise_dimensions = "4D"
    noise.inputs["Scale"].default_value = 4.4
    noise.inputs["Detail"].default_value = 7.0
    noise.inputs["Roughness"].default_value = 0.61
    noise.inputs["Distortion"].default_value = 2.1
    noise.inputs["W"].default_value = 0.37
    micro = nodes.new("ShaderNodeTexNoise")
    micro.noise_dimensions = "4D"
    micro.inputs["Scale"].default_value = 38.0
    micro.inputs["Detail"].default_value = 3.0
    micro.inputs["Roughness"].default_value = 0.54
    micro.inputs["W"].default_value = 0.19
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.24
    ramp.color_ramp.elements[0].color = rgba(dark)
    ramp.color_ramp.elements[1].position = 0.84
    ramp.color_ramp.elements[1].color = rgba(light)
    multiply = nodes.new("ShaderNodeMath")
    multiply.operation = "MULTIPLY"
    multiply.inputs[1].default_value = emission_strength
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.17
    bump.inputs["Distance"].default_value = 0.035
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Emission Color"].default_value = rgba(emission)
    if "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = transmission
    links.new(tex.outputs["Generated"], noise.inputs["Vector"])
    links.new(tex.outputs["Generated"], micro.inputs["Vector"])
    links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    links.new(noise.outputs["Fac"], multiply.inputs[0])
    links.new(multiply.outputs[0], bsdf.inputs["Emission Strength"])
    links.new(micro.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def emissive_material(name, color, strength):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = rgba(color)
    bsdf.inputs["Roughness"].default_value = .28
    bsdf.inputs["Metallic"].default_value = .08
    bsdf.inputs["Emission Color"].default_value = rgba(color)
    bsdf.inputs["Emission Strength"].default_value = strength
    return mat


def material_set():
    return {
        "seabed": layered_surface_material(
            "MAT_V10_SEABED_ABYSS_TEAL", "000205", "041014", "031013", .018,
            roughness=.58, metallic=.04),
        "domain_body": layered_surface_material(
            "MAT_V10_DOMAIN_BODY", "000405", "05201f", "062927", .065,
            roughness=.31, metallic=.08, transmission=.18),
        "domain_top": layered_surface_material(
            "MAT_V10_DOMAIN_TOP", "010606", "0a332c", "093b33", .10,
            roughness=.28, metallic=.06, transmission=.20),
        "core_body": layered_surface_material(
            "MAT_V10_CORE_BODY", "050201", "251105", "4b2307", .12,
            roughness=.30, metallic=.13, transmission=.15),
        "core_top": layered_surface_material(
            "MAT_V10_CORE_TOP", "080401", "493016", "8a541b", .19,
            roughness=.25, metallic=.15, transmission=.17),
        "domain_edge_minor": emissive_material("MAT_V10_DOMAIN_TERRACE_MINOR", "19726e", .42),
        "domain_edge_major": emissive_material("MAT_V10_DOMAIN_TERRACE_MAJOR", "42b9ad", 1.05),
        "domain_node": emissive_material("MAT_V10_DOMAIN_MICRONODE", "64c3b7", 1.65),
        "core_edge_minor": emissive_material("MAT_V10_CORE_TERRACE_MINOR", "81521d", .58),
        "core_edge_major": emissive_material("MAT_V10_CORE_TERRACE_MAJOR", "d39a45", 1.35),
        "core_node": emissive_material("MAT_V10_CORE_MICRONODE", "d5a654", 2.1),
        "core_hot": emissive_material("MAT_V10_CORE_HOTSPOT", "f3d795", 3.4),
        "cliff_edge": emissive_material("MAT_V10_CLIFF_DEPTH_CONTOUR", "16484f", .30),
    }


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


def build_island_terraces(target_collection, spec, body_material, top_material):
    """Build stacked horizontal polygonal prisms from the seabed upward."""
    count = max(7, int(round(spec["height"]/spec["interval"])))
    base_z = -0.46
    current_z = base_z
    verts, faces, face_materials = [], [], []
    terrace_rings = []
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
            face_materials.append(0)
            faces.append((centre_index, top_a, top_b))
            face_materials.append(1)
        terrace_rings.append((upper_z, ring))
        current_z = upper_z

    mesh = bpy.data.meshes.new("MESH_L01_TERRACES_"+spec["id"])
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("L01_TERRACE_ISLAND_"+spec["id"], mesh)
    target_collection.objects.link(obj)
    obj.data.materials.append(body_material)
    obj.data.materials.append(top_material)
    for poly, material_index in zip(obj.data.polygons, face_materials):
        poly.material_index = material_index
    obj["aio_role"] = spec["role"]
    obj["aio_terrace_count"] = count
    obj["aio_geometry_principle"] = "stacked_shrinking_horizontal_prisms"
    return obj, current_z, terrace_rings


def build_terrace_contours(target_collection, spec, terrace_rings,
                           minor_material, major_material):
    """Surface-bound hairline contours preserve the accepted terrace geometry."""
    curve = bpy.data.curves.new("CURVE_V10_TERRACE_CONTOURS_"+spec["id"], "CURVE")
    curve.dimensions = "3D"
    curve.resolution_u = 1
    curve.bevel_resolution = 2
    curve.bevel_depth = .0032 if spec["id"] == "CORE" else .0023
    curve.materials.append(minor_material)
    curve.materials.append(major_material)
    for level, (upper_z, ring) in enumerate(terrace_rings):
        # Minor contours remain present but restrained; only selected terraces
        # carry the brighter structural rhythm visible in the concept.
        spline = curve.splines.new("POLY")
        spline.points.add(len(ring)-1)
        for point, (x, y) in zip(spline.points, ring):
            point.co = (x, y, upper_z+.006, 1.0)
        spline.use_cyclic_u = True
        spline.material_index = 1 if level % 4 == 0 or level == len(terrace_rings)-1 else 0
    obj = bpy.data.objects.new("V10_TERRACE_CONTOURS_"+spec["id"], curve)
    target_collection.objects.link(obj)
    return obj


def append_octahedron(verts, faces, centre, radius):
    x, y, z = centre
    offset = len(verts)
    verts.extend([
        (x+radius, y, z), (x-radius, y, z),
        (x, y+radius, z), (x, y-radius, z),
        (x, y, z+radius*1.25), (x, y, z-radius*1.25),
    ])
    faces.extend([
        (offset+4, offset+0, offset+2), (offset+4, offset+2, offset+1),
        (offset+4, offset+1, offset+3), (offset+4, offset+3, offset+0),
        (offset+5, offset+2, offset+0), (offset+5, offset+1, offset+2),
        (offset+5, offset+3, offset+1), (offset+5, offset+0, offset+3),
    ])


def build_surface_nodes(target_collection, spec, terrace_rings, material, hot_material=None):
    """Sparse deterministic nodes follow the actual terrace surfaces."""
    rng = random.Random("digital-ocean-v10-"+spec["id"])
    verts, faces, face_materials = [], [], []
    for level, (upper_z, ring) in enumerate(terrace_rings):
        stride = max(18, 34-level//4)
        phase = rng.randrange(stride)
        for index in range(phase, len(ring), stride):
            if rng.random() > (.48 if spec["id"] == "CORE" else .30):
                continue
            x, y = ring[index]
            radius = rng.uniform(.007, .014) * (1.18 if spec["id"] == "CORE" else 1.0)
            old_face_count = len(faces)
            append_octahedron(verts, faces, (x, y, upper_z+.018), radius)
            use_hot = hot_material is not None and rng.random() < .085
            face_materials.extend([1 if use_hot else 0] * (len(faces)-old_face_count))
    mesh = bpy.data.meshes.new("MESH_V10_SURFACE_NODES_"+spec["id"])
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("V10_SURFACE_NODES_"+spec["id"], mesh)
    target_collection.objects.link(obj)
    obj.data.materials.append(material)
    if hot_material is not None:
        obj.data.materials.append(hot_material)
    for poly, material_index in zip(obj.data.polygons, face_materials):
        poly.material_index = material_index
    return obj


def build_cliff_contours(target_collection, material):
    """Thin negative terraces make the foreground drop legible without water."""
    curve = bpy.data.curves.new("CURVE_V10_NEGATIVE_TERRACE_CONTOURS", "CURVE")
    curve.dimensions = "3D"
    curve.resolution_u = 1
    curve.bevel_resolution = 1
    curve.bevel_depth = .0022
    for shelf in range(7):
        spline = curve.splines.new("POLY")
        samples = 200
        spline.points.add(samples-1)
        for index, point in enumerate(spline.points):
            x = XMIN+(XMAX-XMIN)*index/(samples-1)
            y = cliff_edge(x)-.20-shelf*.205
            point.co = (x, y, seabed_height(x, y)+.012, 1.0)
    obj = bpy.data.objects.new("V10_NEGATIVE_TERRACE_CONTOURS", curve)
    target_collection.objects.link(obj)
    obj.data.materials.append(material)
    return obj


def water_material():
    """Near-black transmissive water; it unifies the world without becoming a grid."""
    mat = bpy.data.materials.new("MAT_V12_RAISED_DEEP_OCEAN_SURFACE")
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    for node in list(nodes):
        nodes.remove(node)
    out = nodes.new("ShaderNodeOutputMaterial")
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    tex = nodes.new("ShaderNodeTexCoord")
    broad = nodes.new("ShaderNodeTexNoise")
    broad.noise_dimensions = "4D"
    broad.inputs["Scale"].default_value = 1.15
    broad.inputs["Detail"].default_value = 5.0
    broad.inputs["Roughness"].default_value = .62
    broad.inputs["Distortion"].default_value = 2.6
    broad.inputs["W"].default_value = .18
    micro = nodes.new("ShaderNodeTexNoise")
    micro.noise_dimensions = "4D"
    micro.inputs["Scale"].default_value = 22.0
    micro.inputs["Detail"].default_value = 3.0
    micro.inputs["Roughness"].default_value = .48
    micro.inputs["W"].default_value = .41
    mix = nodes.new("ShaderNodeMixRGB")
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = .22
    bump_broad = nodes.new("ShaderNodeBump")
    bump_broad.inputs["Strength"].default_value = .10
    bump_broad.inputs["Distance"].default_value = .075
    bump_micro = nodes.new("ShaderNodeBump")
    bump_micro.inputs["Strength"].default_value = .035
    bump_micro.inputs["Distance"].default_value = .012
    bsdf.inputs["Base Color"].default_value = rgba("010a0e")
    bsdf.inputs["Roughness"].default_value = .18
    bsdf.inputs["Metallic"].default_value = .04
    bsdf.inputs["IOR"].default_value = 1.333
    if "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = .38
    bsdf.inputs["Alpha"].default_value = .78
    bsdf.inputs["Emission Color"].default_value = rgba("041a20")
    bsdf.inputs["Emission Strength"].default_value = .035
    links.new(tex.outputs["Generated"], broad.inputs["Vector"])
    links.new(tex.outputs["Generated"], micro.inputs["Vector"])
    links.new(broad.outputs["Fac"], mix.inputs[1])
    links.new(micro.outputs["Fac"], mix.inputs[2])
    links.new(mix.outputs["Color"], bump_broad.inputs["Height"])
    links.new(bump_broad.outputs["Normal"], bump_micro.inputs["Normal"])
    links.new(micro.outputs["Fac"], bump_micro.inputs["Height"])
    links.new(bump_micro.outputs["Normal"], bsdf.inputs["Normal"])
    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    if hasattr(mat, "surface_render_method"):
        mat.surface_render_method = "DITHERED"
    return mat


def build_water_surface(target_collection):
    cols, rows = 280, 180
    verts, faces = [], []
    for j in range(rows+1):
        y = YMIN+(YMAX-YMIN)*j/rows
        for i in range(cols+1):
            x = XMIN+(XMAX-XMIN)*i/cols
            # Geometry remains extremely restrained; shader normals carry the
            # fine water detail while this gives only broad physical parallax.
            z = WATER_LEVEL + .012*low_noise(x*.62, y*.62) + .004*math.sin(x*1.7+y*.45)
            verts.append((x, y, z))
    stride = cols+1
    for j in range(rows):
        for i in range(cols):
            a = j*stride+i
            cx = XMIN+(XMAX-XMIN)*(i+.5)/cols
            cy = YMIN+(YMAX-YMIN)*(j+.5)/rows
            # The ocean terminates at the accepted foreground cliff.  The
            # waterfall itself remains a later, separately reviewable layer.
            if cy >= cliff_edge(cx):
                faces.append((a, a+1, a+stride+1, a+stride))
    mesh = bpy.data.meshes.new("MESH_V12_CONTINUOUS_DEEP_WATER")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("V12_CONTINUOUS_DEEP_WATER", mesh)
    target_collection.objects.link(obj)
    obj.data.materials.append(water_material())
    obj["aio_layer"] = "L03_WATER_LOOKDEV"
    return obj


def build_shore_halos(target_collection):
    minor = emissive_material("MAT_V12_SHORE_HALO", "1a7279", .36)
    curve = bpy.data.curves.new("CURVE_V12_SHORE_HALOS", "CURVE")
    curve.dimensions = "3D"
    curve.resolution_u = 1
    curve.bevel_resolution = 1
    curve.bevel_depth = .0021
    for spec in ISLANDS:
        base = footprint(spec, 0, max(7, int(round(spec["height"]/spec["interval"]))))
        for expansion, alpha_skip in ((1.05, 1), (1.13, 2), (1.24, 3)):
            spline = curve.splines.new("POLY")
            sampled = base[::alpha_skip]
            spline.points.add(len(sampled)-1)
            for point, (x, y) in zip(spline.points, sampled):
                hx = spec["cx"]+(x-spec["cx"])*expansion
                hy = spec["cy"]+(y-spec["cy"])*expansion
                point.co = (hx, hy, WATER_LEVEL+.018, 1.0)
            spline.use_cyclic_u = True
    obj = bpy.data.objects.new("V12_SHORE_HALOS", curve)
    target_collection.objects.link(obj)
    obj.data.materials.append(minor)
    return obj


def build_terrain(target_collection, lookdev_collection):
    materials = material_set()
    build_seabed(target_collection, materials["seabed"])
    tops = {}
    for spec in ISLANDS:
        is_core = spec["id"] == "CORE"
        body = materials["core_body"] if is_core else materials["domain_body"]
        top_material = materials["core_top"] if is_core else materials["domain_top"]
        edge_minor = materials["core_edge_minor"] if is_core else materials["domain_edge_minor"]
        edge_major = materials["core_edge_major"] if is_core else materials["domain_edge_major"]
        node = materials["core_node"] if is_core else materials["domain_node"]
        _obj, top, terrace_rings = build_island_terraces(
            target_collection, spec, body, top_material)
        build_terrace_contours(
            lookdev_collection, spec, terrace_rings, edge_minor, edge_major)
        build_surface_nodes(
            lookdev_collection, spec, terrace_rings, node,
            materials["core_hot"] if is_core else None)
        tops[spec["id"]] = top
    build_cliff_contours(lookdev_collection, materials["cliff_edge"])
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
        ("V10_KEY_TEAL", (-6.0, -4.0, 8.5), "38828a", 270, 7.0),
        ("V10_CORE_WARM", (0.0, 0.0, 7.0), "b77a35", 285, 5.0),
        ("V10_RIM", (5.0, 5.0, 7.0), "47898c", 205, 6.0),
        ("V10_CLIFF_FILL", (0.0, -7.8, 1.2), "14545e", 170, 7.5),
    ]:
        data = bpy.data.lights.new(name, "AREA")
        data.color = rgba(color)[:3]
        data.energy = energy
        data.shape = "DISK"
        data.size = size
        obj = bpy.data.objects.new(name, data)
        bpy.context.collection.objects.link(obj)
        obj.location = location

    # The Core is not lit by one flat cap: several low-energy sources create a
    # deeper champagne/amber hierarchy through the terrace stack.
    for index, (location, color, energy) in enumerate([
        ((-.78, .30, .62), "b87427", 76),
        ((.72, .12, .88), "d39a50", 84),
        ((-.10, 1.00, 1.18), "ebc77f", 68),
        ((.12, -.52, .44), "81430f", 58),
    ]):
        data = bpy.data.lights.new("V10_CORE_LOCAL_%02d" % index, "POINT")
        data.color = rgba(color)[:3]
        data.energy = energy
        data.shadow_soft_size = .46
        obj = bpy.data.objects.new("V10_CORE_LOCAL_%02d" % index, data)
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
    bg.inputs["Strength"].default_value = 0.012


def main():
    clean_scene()
    setup_scene()
    terrain_col = collection("LW_TERRAIN")
    anchors_col = collection("LW_TERRAIN_ANCHORS")
    lookdev_col = collection("LW_L01_MATERIAL_LOOKDEV_V10")
    water_col = collection("LW_WATER_V12_RAISED_2_OF_5")
    collection("LW_MICROSTRUCTURE").hide_render = True
    collection("LW_WATER").hide_render = True
    collection("LW_ENERGY_NETWORK").hide_render = True
    collection("LW_ATMOSPHERE").hide_render = True
    tops = build_terrain(terrain_col, lookdev_col)
    build_water_surface(water_col)
    build_shore_halos(water_col)
    build_semantic_anchors(anchors_col, tops)
    add_lights()
    concept_cam = add_camera()
    _top_cam = add_top_camera()
    os.makedirs(os.path.dirname(MASTER), exist_ok=True)
    os.makedirs(os.path.dirname(RENDER), exist_ok=True)
    bpy.context.scene.camera = concept_cam
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)
    bpy.ops.render.render(write_still=True)
    # This gate changes only the sea elevation.  Avoid a second costly
    # transparent-water render; the locked concept camera is the decision view.
    bpy.context.scene.camera = concept_cam
    bpy.context.scene.render.filepath = RENDER
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)


if __name__ == "__main__":
    main()
