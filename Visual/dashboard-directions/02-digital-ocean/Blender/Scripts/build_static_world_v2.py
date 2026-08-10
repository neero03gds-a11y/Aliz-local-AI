"""Build the first UI-free Digital Ocean visual gate.

This scene is intentionally static.  It establishes composition, perspective,
island volume, ocean depth, materials and lighting before interaction work.
"""

import bpy
import math
import os
import random
from mathutils import Vector


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MASTER = os.path.join(ROOT, "Masters", "digital-ocean-static-world-v2.blend")
RENDER = os.path.join(ROOT, "DraftRenders", "digital-ocean-static-world-v2.png")
SEED = 20260810
random.seed(SEED)


ISLANDS = [
    ("CORE", (0.0, 0.15), 3.20, 2.02, 0.28, "core"),
    ("TASKS", (-7.2, 3.35), 1.62, .98, 0.83, "domain"),
    ("MEMORY", (6.7, 3.70), 1.73, 1.08, 1.71, "domain"),
    ("RELATIONS", (-8.9, -0.05), 1.38, .84, 2.38, "domain"),
    ("CAPABILITIES", (8.8, 1.10), 1.50, .90, 3.19, "domain"),
    ("AI", (-6.55, -3.95), 1.62, .98, 4.08, "domain"),
    ("SYSTEM", (0.45, -4.35), 1.48, .88, 4.92, "domain"),
    ("AUTOMATION", (7.25, -3.55), 1.58, .94, 5.77, "domain"),
    ("SECURITY", (9.35, -1.40), 1.28, .76, 6.41, "domain"),
]


def rgba(value, alpha=1.0):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (alpha,)


def clean_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for group in (bpy.data.meshes, bpy.data.curves, bpy.data.materials,
                  bpy.data.cameras, bpy.data.lights):
        for block in list(group):
            if block.users == 0:
                group.remove(block)


def principled(name, base, roughness=.4, metallic=.0, emission=None,
               emission_strength=0.0, transmission=0.0, alpha=1.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.diffuse_color = rgba(base, alpha)
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = rgba(base)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = transmission
    if emission:
        bsdf.inputs["Emission Color"].default_value = rgba(emission)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    if alpha < 1:
        bsdf.inputs["Alpha"].default_value = alpha
        mat.surface_render_method = "DITHERED"
    return mat


def ocean_material():
    mat = bpy.data.materials.new("MAT_OCEAN_SURFACE")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tex = nt.nodes.new("ShaderNodeTexCoord")
    mapping = nt.nodes.new("ShaderNodeMapping")
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = "BANDS"
    wave.bands_direction = "X"
    wave.inputs["Scale"].default_value = .72
    wave.inputs["Distortion"].default_value = 6.2
    wave.inputs["Detail Scale"].default_value = 1.7
    noise_mid = nt.nodes.new("ShaderNodeTexNoise")
    noise_mid.inputs["Scale"].default_value = 6.4
    noise_mid.inputs["Detail"].default_value = 5.0
    noise_mid.inputs["Roughness"].default_value = .62
    noise_micro = nt.nodes.new("ShaderNodeTexNoise")
    noise_micro.inputs["Scale"].default_value = 48.0
    noise_micro.inputs["Detail"].default_value = 2.2
    noise_micro.inputs["Roughness"].default_value = .48
    caustic_warp = nt.nodes.new("ShaderNodeTexNoise")
    caustic_warp.inputs["Scale"].default_value = 2.6
    caustic_warp.inputs["Detail"].default_value = 3.8
    caustic_warp.inputs["Roughness"].default_value = .70
    caustic = nt.nodes.new("ShaderNodeTexVoronoi")
    caustic.feature = "DISTANCE_TO_EDGE"
    caustic.distance = "EUCLIDEAN"
    caustic.inputs["Scale"].default_value = 38.0
    caustic_ramp = nt.nodes.new("ShaderNodeValToRGB")
    caustic_ramp.color_ramp.elements[0].position = .025
    caustic_ramp.color_ramp.elements[0].color = rgba("06181e")
    caustic_ramp.color_ramp.elements[1].position = .105
    caustic_ramp.color_ramp.elements[1].color = rgba("2b9298")
    mix_long_mid = nt.nodes.new("ShaderNodeMixRGB")
    mix_long_mid.blend_type = "ADD"
    mix_long_mid.inputs[0].default_value = .34
    mix_micro = nt.nodes.new("ShaderNodeMixRGB")
    mix_micro.blend_type = "ADD"
    mix_micro.inputs[0].default_value = .18
    bump_macro = nt.nodes.new("ShaderNodeBump")
    bump_macro.inputs["Strength"].default_value = .14
    bump_macro.inputs["Distance"].default_value = .085
    bump_micro = nt.nodes.new("ShaderNodeBump")
    bump_micro.inputs["Strength"].default_value = .065
    bump_micro.inputs["Distance"].default_value = .012
    layer = nt.nodes.new("ShaderNodeLayerWeight")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = rgba("01080d")
    ramp.color_ramp.elements[1].color = rgba("073544")
    ramp.color_ramp.elements[0].position = .16
    ramp.color_ramp.elements[1].position = .92
    bsdf.inputs["Roughness"].default_value = .27
    bsdf.inputs["Metallic"].default_value = .12
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = .28
        bsdf.inputs["Coat Roughness"].default_value = .13
    bsdf.inputs["Emission Strength"].default_value = .16
    nt.links.new(tex.outputs["Generated"], mapping.inputs["Vector"])
    nt.links.new(mapping.outputs["Vector"], wave.inputs["Vector"])
    nt.links.new(mapping.outputs["Vector"], noise_mid.inputs["Vector"])
    nt.links.new(mapping.outputs["Vector"], noise_micro.inputs["Vector"])
    nt.links.new(mapping.outputs["Vector"], caustic_warp.inputs["Vector"])
    nt.links.new(caustic_warp.outputs["Color"], caustic.inputs["Vector"])
    nt.links.new(caustic.outputs["Distance"], caustic_ramp.inputs["Fac"])
    nt.links.new(wave.outputs["Color"], mix_long_mid.inputs[1])
    nt.links.new(noise_mid.outputs["Fac"], mix_long_mid.inputs[2])
    nt.links.new(mix_long_mid.outputs["Color"], mix_micro.inputs[1])
    nt.links.new(noise_micro.outputs["Fac"], mix_micro.inputs[2])
    nt.links.new(mix_long_mid.outputs["Color"], bump_macro.inputs["Height"])
    nt.links.new(bump_macro.outputs["Normal"], bump_micro.inputs["Normal"])
    nt.links.new(mix_micro.outputs["Color"], bump_micro.inputs["Height"])
    nt.links.new(bump_micro.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(layer.outputs["Facing"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(caustic_ramp.outputs["Color"], bsdf.inputs["Emission Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def organic_ring(rx, ry, variant, level, count=144):
    pts = []
    # Every stratum inherits one island-specific silhouette.  Only a tiny,
    # correlated erosion term changes between levels; this avoids the former
    # vibrating/cookie-cutter contour stack.
    phase = variant
    for i in range(count):
        a = math.tau * i / count
        erosion = .012 * math.sin(7 * a + phase * .43 + level * .31)
        warp = (1 + .112 * math.sin(3 * a + phase)
                + .061 * math.sin(5 * a - phase * .61)
                + .029 * math.sin(9 * a + phase * 1.23)
                + erosion)
        x = rx * warp * math.cos(a) + rx * .045 * math.sin(2 * a + phase)
        y = ry * warp * math.sin(a) + ry * .035 * math.cos(3 * a - phase)
        pts.append((x, y))
    return pts


def make_island_shell(name, rings, heights, material):
    """One continuous translucent shell; contours remain separate objects."""
    n = len(rings[0])
    verts = []
    for ring, height in zip(rings, heights):
        verts.extend((x, y, height) for x, y in ring)
    faces = []
    for level in range(len(rings) - 1):
        base = level * n
        next_base = (level + 1) * n
        for i in range(n):
            j = (i + 1) % n
            faces.append((base + i, base + j, next_base + j, next_base + i))
    top_center = len(verts)
    top_z = heights[-1] + .012
    top_ring = rings[-1]
    verts.append((sum(p[0] for p in top_ring) / n,
                  sum(p[1] for p in top_ring) / n, top_z))
    top_base = (len(rings) - 1) * n
    for i in range(n):
        j = (i + 1) % n
        faces.append((top_base + i, top_base + j, top_center))
    mesh = bpy.data.meshes.new("MESH_" + name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(material)
    for polygon in mesh.polygons:
        polygon.use_smooth = True
    bevel = obj.modifiers.new("Subtle refractive edge", "BEVEL")
    bevel.width = .018
    bevel.segments = 3
    solidify = obj.modifiers.new("Physical shell thickness", "SOLIDIFY")
    solidify.thickness = .018
    return obj


def add_contour(name, ring, z, material, depth=.010):
    curve = bpy.data.curves.new(name + "_CURVE", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = depth
    curve.bevel_resolution = 3
    spline = curve.splines.new("POLY")
    spline.points.add(len(ring))
    for index, (x, y) in enumerate(ring + [ring[0]]):
        spline.points[index].co = (x, y, z, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(material)
    return obj


def add_flow_curve(name, points, material, depth=.007, alpha_scale=1.0):
    curve = bpy.data.curves.new(name + "_CURVE", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = depth
    curve.bevel_resolution = 3
    spline = curve.splines.new("NURBS")
    spline.points.add(len(points) - 1)
    for index, point in enumerate(points):
        spline.points[index].co = (*point, 1)
    spline.order_u = min(4, len(points))
    spline.use_endpoint_u = True
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(material)
    obj["aio_flow_alpha"] = alpha_scale
    return obj


def add_current_field(materials, root):
    """Build layered, irregular current families instead of single UI lines."""
    routes = [
        ((-14.5, 4.8), (-9.2, 5.2), (-5.5, 3.8), (-3.15, 1.55)),
        ((3.05, 1.60), (5.4, 3.9), (9.2, 5.0), (14.2, 4.7)),
        ((-14.0, -2.5), (-9.0, -2.9), (-5.5, -1.8), (-3.18, -.55)),
        ((3.12, -.48), (5.7, -1.3), (9.2, -2.9), (14.0, -3.8)),
        ((-10.5, -7.0), (-7.2, -5.0), (-4.5, -3.5), (-2.65, -1.55)),
        ((2.65, -1.52), (4.4, -3.4), (6.1, -5.7), (8.2, -7.0)),
    ]
    for route_index, controls in enumerate(routes):
        for strand in range(5):
            offset = (strand - 2) * .085
            points = []
            samples = 42
            p0, p1, p2, p3 = controls
            for i in range(samples):
                t = i / (samples - 1)
                omt = 1 - t
                x = (omt**3*p0[0] + 3*omt**2*t*p1[0] + 3*omt*t*t*p2[0] + t**3*p3[0])
                y = (omt**3*p0[1] + 3*omt**2*t*p1[1] + 3*omt*t*t*p2[1] + t**3*p3[1])
                phase = route_index * .91 + strand * .73
                envelope = math.sin(math.pi * t) ** 1.3
                y += math.sin(t * math.tau * (2.1 + strand * .17) + phase) * (.14 + .028 * strand) * envelope
                x += math.sin(t * math.tau * 1.35 - phase) * .10 * envelope
                points.append((x, y + offset, .10 + .018 * math.sin(t * math.tau)))
            flow = add_flow_curve(
                f"DO_CURRENT_{route_index:02d}_{strand:02d}", points,
                materials["current_hot"] if strand == 2 else materials["current_dim"],
                .0072 if strand == 2 else (.0034 + .00035 * (strand % 2)),
                1.0 if strand == 2 else .38,
            )
            flow.parent = root

        # Two short fading tributaries break the cable-like parallelism.
        for branch in range(2):
            start_t = .24 + branch * .34
            branch_points = []
            p0, p1, p2, p3 = controls
            for i in range(18):
                t = start_t + i / 17 * .22
                omt = 1 - t
                x = omt**3*p0[0] + 3*omt**2*t*p1[0] + 3*omt*t*t*p2[0] + t**3*p3[0]
                y = omt**3*p0[1] + 3*omt**2*t*p1[1] + 3*omt*t*t*p2[1] + t**3*p3[1]
                fan = i / 17
                side = -1 if (route_index + branch) % 2 else 1
                y += side * fan * (.42 + .12 * branch) + math.sin(fan * math.pi * 2.2) * .07
                x += side * math.sin(fan * math.pi) * .18
                branch_points.append((x, y, .086))
            branch_obj = add_flow_curve(
                f"DO_CURRENT_BRANCH_{route_index:02d}_{branch:02d}",
                branch_points, materials["current_dim"], .0021, .22,
            )
            branch_obj.parent = root

        # Sparse luminous grains make the current read as transported data.
        cluster_centres = (.28, .56, .78)
        for grain_index in range(24):
            centre = cluster_centres[grain_index % len(cluster_centres)]
            t = max(.03, min(.97, random.gauss(centre, .038)))
            omt = 1 - t
            p0, p1, p2, p3 = controls
            x = omt**3*p0[0] + 3*omt**2*t*p1[0] + 3*omt*t*t*p2[0] + t**3*p3[0]
            y = omt**3*p0[1] + 3*omt**2*t*p1[1] + 3*omt*t*t*p2[1] + t**3*p3[1]
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,
                                                 radius=random.uniform(.005, .014),
                                                 location=(x, y, .135))
            dot = bpy.context.object
            dot.name = f"DO_CURRENT_GRAIN_{route_index:02d}_{grain_index:02d}"
            dot.data.materials.append(materials["particle"])
            dot.parent = root


def add_island(prefix, location, rx, ry, variant, kind, materials, root):
    group = bpy.data.objects.new("DO_ISLAND_" + prefix, None)
    group.location = (location[0], location[1], 0)
    group["aio_domain"] = prefix.lower()
    group["aio_static_gate"] = True
    bpy.context.collection.objects.link(group)
    group.parent = root

    layer_count = 21 if kind == "core" else 16
    total_height = .82 if kind == "core" else .52
    top_material = materials["core_fill"] if kind == "core" else materials["domain_fill"]
    line_material = materials["core_line"] if kind == "core" else materials["domain_line"]
    rings = []
    heights = []
    for level in range(layer_count):
        t = level / (layer_count - 1)
        scale_top = 1.0 - .62 * (t ** .90)
        z_top = .08 + total_height * (t ** 1.08)
        top_ring = organic_ring(rx * scale_top, ry * scale_top, variant, level)
        rings.append(top_ring)
        heights.append(z_top)
        contour = add_contour(f"DO_{prefix}_CONTOUR_{level:02d}", top_ring,
                              z_top + .024, line_material,
                              (.0044 if level % 4 == 0 else .0022)
                              if kind == "core" else
                              (.0028 if level % 4 == 0 else .00135))
        contour.parent = group

    shell = make_island_shell(f"DO_{prefix}_TRANSLUCENT_SHELL", rings, heights, top_material)
    shell.parent = group

    # Several flattened, offset light bodies create refracted internal depth.
    hotspot_count = 5 if kind == "core" else 2
    for hotspot in range(hotspot_count):
        angle = variant + hotspot * 2.17
        radial = (.08 + .075 * hotspot) if kind == "core" else .12 + .07 * hotspot
        bpy.ops.mesh.primitive_ico_sphere_add(
            subdivisions=3,
            radius=1.0,
            location=(math.cos(angle) * rx * radial,
                      math.sin(angle) * ry * radial,
                      total_height * (.34 + .10 * (hotspot % 3))),
            scale=(rx * (.16 + .025 * (hotspot % 2)),
                   ry * (.14 + .018 * ((hotspot + 1) % 2)),
                   total_height * (.10 + .018 * hotspot)),
        )
        glow = bpy.context.object
        glow.name = f"DO_{prefix}_INNER_HOTSPOT_{hotspot:02d}"
        glow.rotation_euler[2] = angle
        glow.data.materials.append(materials["core_glow"] if kind == "core" else materials["domain_glow"])
        glow.parent = group
    add_island_shelf(prefix, rx, ry, variant, materials["shelf_line"], group)
    return group


def add_island_shelf(prefix, rx, ry, variant, material, parent):
    for shelf in range(5):
        expand = 1.10 + shelf * .105
        ring = organic_ring(rx * expand, ry * expand, variant, 0)
        contour = add_contour(
            f"DO_{prefix}_BATHYMETRY_{shelf:02d}", ring,
            .018 - shelf * .010, material, max(.0012, .0028 - shelf * .00034),
        )
        contour.parent = parent


def add_ocean_plane(material):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=220, y_subdivisions=126, size=2)
    obj = bpy.context.object
    obj.name = "DO_OCEAN_SURFACE"
    obj.scale = (24.0, 15.0, 1)
    for vertex in obj.data.vertices:
        x, y = vertex.co.x * 24.0, vertex.co.y * 15.0
        vertex.co.z = (.027 * math.sin(x * .72 + y * .23)
                       + .014 * math.sin(y * 1.55 - x * .19)
                       + .007 * math.cos(x * 2.8 + y * 1.9))
    obj.data.materials.append(material)
    return obj


def add_particle_field(material, root):
    for index in range(180):
        island = ISLANDS[index % len(ISLANDS)]
        cx, cy = island[1]
        spread = random.uniform(.45, 3.1)
        angle = random.uniform(0, math.tau)
        x = cx + math.cos(angle) * spread
        y = cy + math.sin(angle) * spread * .62
        z = random.uniform(-.82, .62)
        radius = random.uniform(.0035, .012)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=radius,
                                             location=(x, y, z))
        dot = bpy.context.object
        dot.name = f"DO_MICRO_PARTICLE_{index:03d}"
        dot.data.materials.append(material)
        dot.parent = root


def add_foreground_depth(material, particle_material, root):
    """Camera-side bathymetric edge: layered shelf plus falling depth grains."""
    for layer in range(9):
        points = []
        y_base = -6.65 - layer * .19
        z = .035 - layer * .055
        for i in range(72):
            x = -16.5 + 33.0 * i / 71
            y = y_base + .31 * math.sin(x * .34 + layer * .21) + .12 * math.sin(x * .91)
            points.append((x, y, z))
        edge = add_flow_curve(f"DO_FOREGROUND_SHELF_{layer:02d}", points, material,
                              max(.0012, .0038 - layer * .00028), .5)
        edge.parent = root
    for index in range(74):
        x = random.uniform(-15.5, 15.5)
        y = random.uniform(-8.2, -6.45)
        z = random.uniform(-1.45, -.08)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,
                                             radius=random.uniform(.006, .017),
                                             location=(x, y, z))
        grain = bpy.context.object
        grain.name = f"DO_DEPTH_GRAIN_{index:03d}"
        grain.data.materials.append(particle_material)
        grain.parent = root


def add_lights():
    bpy.ops.object.light_add(type="AREA", location=(-7.5, -4.5, 12.0))
    key = bpy.context.object
    key.name = "DO_LIGHT_CYAN_KEY"
    key.data.energy = 760
    key.data.shape = "DISK"
    key.data.size = 9.0
    key.data.color = (.12, .58, .78)

    bpy.ops.object.light_add(type="AREA", location=(4.0, -1.2, 9.5))
    warm = bpy.context.object
    warm.name = "DO_LIGHT_CORE_IVORY"
    warm.data.energy = 210
    warm.data.size = 4.2
    warm.data.color = (1.0, .65, .29)

    bpy.ops.object.light_add(type="AREA", location=(0.0, 8.0, 6.5))
    rim = bpy.context.object
    rim.name = "DO_LIGHT_DEPTH_RIM"
    rim.data.energy = 520
    rim.data.size = 10.0
    rim.data.color = (.08, .68, .74)


def add_camera():
    bpy.ops.object.camera_add(location=(0.0, -22.0, 29.0))
    camera = bpy.context.object
    camera.name = "DO_CAMERA_STATIC_GATE_V2"
    target = Vector((0.0, .15, .25))
    camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.type = "PERSP"
    camera.data.lens = 52
    camera.data.sensor_width = 36
    camera.data.dof.use_dof = True
    camera.data.dof.focus_distance = (camera.location - target).length
    camera.data.dof.aperture_fstop = 7.2
    bpy.context.scene.camera = camera
    return camera


def setup_compositor(scene):
    scene.use_nodes = True
    tree = scene.node_tree
    tree.nodes.clear()
    render = tree.nodes.new("CompositorNodeRLayers")
    glare = tree.nodes.new("CompositorNodeGlare")
    glare.glare_type = "FOG_GLOW"
    glare.quality = "HIGH"
    glare.threshold = 1.05
    glare.size = 7
    composite = tree.nodes.new("CompositorNodeComposite")
    tree.links.new(render.outputs["Image"], glare.inputs["Image"])
    tree.links.new(glare.outputs["Image"], composite.inputs["Image"])


def build():
    clean_scene()
    os.makedirs(os.path.dirname(MASTER), exist_ok=True)
    os.makedirs(os.path.dirname(RENDER), exist_ok=True)
    scene = bpy.context.scene
    scene.name = "Digital Ocean Static World v2"
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.filepath = RENDER
    scene.render.film_transparent = False
    scene.render.image_settings.color_depth = "8"
    scene.view_settings.look = "AgX - Medium High Contrast"

    scene.world.use_nodes = True
    background = scene.world.node_tree.nodes.get("Background")
    background.inputs["Color"].default_value = rgba("00070c")
    background.inputs["Strength"].default_value = .12

    root = bpy.data.objects.new("DO_WORLD_ROOT", None)
    root["aio_scene_version"] = "static-world-v2"
    root["aio_visual_source"] = "digital-ocean-dashboard-overview-v1.png"
    bpy.context.collection.objects.link(root)

    materials = {
        "ocean": ocean_material(),
        "floor": principled("MAT_ABYSS", "00040a", roughness=.82),
        "core_fill": principled("MAT_CORE_STRATA", "120d08", .31, .07,
                                "2e1b0c", .10, transmission=.22, alpha=.27),
        "core_line": principled("MAT_CORE_CONTOUR", "765a2c", .30, .06,
                                "d0aa5a", .60, alpha=.58),
        "core_glow": principled("MAT_CORE_INNER_GLOW", "6a3510", .24, .0,
                                "ffb84f", 2.8, alpha=.48),
        "domain_fill": principled("MAT_DOMAIN_STRATA", "021116", .36, .03,
                                  "06343a", .08, transmission=.18, alpha=.22),
        "domain_line": principled("MAT_DOMAIN_CONTOUR", "17545c", .36, .02,
                                  "3ca3a0", .34, alpha=.48),
        "domain_glow": principled("MAT_DOMAIN_INNER_GLOW", "07503f", .28, .0,
                                  "55d995", 1.65, alpha=.36),
        "shelf_line": principled("MAT_BATHYMETRY", "09282f", .46, .0,
                                  "216f78", .12, alpha=.16),
        "current_hot": principled("MAT_CURRENT_HOT", "075367", .24, .0,
                                   "43b7c9", .78, alpha=.44),
        "current_dim": principled("MAT_CURRENT_DIM", "07333e", .30, .0,
                                   "176574", .16, alpha=.22),
        "particle": principled("MAT_MICRO_PARTICLE", "75dbe5", .16, .0,
                               "78e6f0", 1.45),
    }

    bpy.ops.mesh.primitive_plane_add(size=70, location=(0, 0, -1.18))
    floor = bpy.context.object
    floor.name = "DO_ABYSS_FLOOR"
    floor.data.materials.append(materials["floor"])
    floor.parent = root
    ocean = add_ocean_plane(materials["ocean"])
    ocean.parent = root

    for island in ISLANDS:
        add_island(*island, materials, root)
    add_current_field(materials, root)
    add_foreground_depth(materials["shelf_line"], materials["particle"], root)
    add_particle_field(materials["particle"], root)
    add_lights()
    camera = add_camera()
    # Blender 5.2's compositor API changed. The first visual gate keeps the
    # unprocessed render so geometry, materials and lighting can be judged
    # without bloom masking deficiencies.

    scene["camera_position"] = tuple(round(v, 4) for v in camera.location)
    scene["camera_lens_mm"] = camera.data.lens
    scene["static_visual_gate"] = True
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)
    bpy.ops.render.render(write_still=True)
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)
    print("STATIC_WORLD_RENDER=" + RENDER)


if __name__ == "__main__":
    build()
