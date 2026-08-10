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
MASTER = os.path.join(ROOT, "Masters", "digital-ocean-static-world-v1.blend")
RENDER = os.path.join(ROOT, "DraftRenders", "digital-ocean-static-world-v1.png")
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
    noise_large = nt.nodes.new("ShaderNodeTexNoise")
    noise_large.inputs["Scale"].default_value = 0.55
    noise_large.inputs["Detail"].default_value = 5.2
    noise_large.inputs["Roughness"].default_value = .63
    noise_fine = nt.nodes.new("ShaderNodeTexNoise")
    noise_fine.inputs["Scale"].default_value = 4.8
    noise_fine.inputs["Detail"].default_value = 4.0
    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = .58
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = .22
    bump.inputs["Distance"].default_value = .16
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
    nt.links.new(noise_large.outputs["Fac"], mix.inputs[1])
    nt.links.new(noise_fine.outputs["Fac"], mix.inputs[2])
    nt.links.new(mix.outputs["Color"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(layer.outputs["Facing"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def organic_ring(rx, ry, variant, level, count=144):
    pts = []
    phase = variant + level * .17
    for i in range(count):
        a = math.tau * i / count
        warp = (1 + .125 * math.sin(3 * a + phase)
                + .066 * math.sin(5 * a - phase * .61)
                + .036 * math.sin(9 * a + phase * 1.23)
                + .018 * math.sin(14 * a - phase * .37))
        x = rx * warp * math.cos(a) + rx * .045 * math.sin(2 * a + phase)
        y = ry * warp * math.sin(a) + ry * .035 * math.cos(3 * a - phase)
        pts.append((x, y))
    return pts


def make_layer_mesh(name, top_ring, bottom_ring, z_top, z_bottom, material):
    n = len(top_ring)
    verts = [(x, y, z_top) for x, y in top_ring]
    verts += [(x, y, z_bottom) for x, y in bottom_ring]
    faces = [tuple(range(n))]
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, j, n + j, n + i))
    mesh = bpy.data.meshes.new("MESH_" + name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(material)
    bevel = obj.modifiers.new("Soft geological edge", "BEVEL")
    bevel.width = .035
    bevel.segments = 2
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
        for strand in range(7):
            offset = (strand - 3) * .105
            points = []
            samples = 42
            p0, p1, p2, p3 = controls
            for i in range(samples):
                t = i / (samples - 1)
                omt = 1 - t
                x = (omt**3*p0[0] + 3*omt**2*t*p1[0] + 3*omt*t*t*p2[0] + t**3*p3[0])
                y = (omt**3*p0[1] + 3*omt**2*t*p1[1] + 3*omt*t*t*p2[1] + t**3*p3[1])
                phase = route_index * .91 + strand * .53
                y += math.sin(t * math.tau * 2.1 + phase) * (.16 + .035 * strand)
                x += math.sin(t * math.tau * 1.35 - phase) * .08
                points.append((x, y + offset, .10 + .018 * math.sin(t * math.tau)))
            flow = add_flow_curve(
                f"DO_CURRENT_{route_index:02d}_{strand:02d}", points,
                materials["current_hot"] if strand == 3 else materials["current_dim"],
                .010 if strand == 3 else .0045,
                1.0 if strand == 3 else .45,
            )
            flow.parent = root

        # Sparse luminous grains make the current read as transported data.
        for grain_index in range(18):
            t = (grain_index + .35) / 18
            omt = 1 - t
            p0, p1, p2, p3 = controls
            x = omt**3*p0[0] + 3*omt**2*t*p1[0] + 3*omt*t*t*p2[0] + t**3*p3[0]
            y = omt**3*p0[1] + 3*omt**2*t*p1[1] + 3*omt*t*t*p2[1] + t**3*p3[1]
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=.018,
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
    for level in range(layer_count):
        t = level / (layer_count - 1)
        scale_top = 1.0 - .62 * (t ** .90)
        scale_bottom = 1.0 - .62 * (max(0, t - 1 / layer_count) ** .90)
        z_top = .08 + total_height * (t ** 1.08)
        z_bottom = -.64 if level == 0 else .08 + total_height * ((level - 1) / (layer_count - 1)) ** 1.08
        top_ring = organic_ring(rx * scale_top, ry * scale_top, variant, level)
        bottom_ring = organic_ring(rx * scale_bottom, ry * scale_bottom, variant, max(0, level - 1))
        layer = make_layer_mesh(f"DO_{prefix}_STRATUM_{level:02d}", top_ring, bottom_ring,
                                z_top, z_bottom, top_material)
        layer.parent = group
        contour = add_contour(f"DO_{prefix}_CONTOUR_{level:02d}", top_ring,
                              z_top + .024, line_material,
                              .0052 if kind == "core" else .0032)
        contour.parent = group

    # A dim volumetric core makes the mass glow from within, not like a lamp.
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24,
                                        location=(0, 0, total_height * .52),
                                        scale=(rx * .33, ry * .33, total_height * .30))
    glow = bpy.context.object
    glow.name = "DO_" + prefix + "_INNER_LIGHT"
    glow.data.materials.append(materials["core_glow"] if kind == "core" else materials["domain_glow"])
    glow.parent = group
    return group


def add_ocean_plane(material):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=220, y_subdivisions=126, size=2)
    obj = bpy.context.object
    obj.name = "DO_OCEAN_SURFACE"
    obj.scale = (16.5, 9.5, 1)
    for vertex in obj.data.vertices:
        x, y = vertex.co.x * 16.5, vertex.co.y * 9.5
        vertex.co.z = (.055 * math.sin(x * .72 + y * .23)
                       + .027 * math.sin(y * 1.55 - x * .19)
                       + .015 * math.cos(x * 2.8 + y * 1.9))
    obj.data.materials.append(material)
    return obj


def add_particle_field(material, root):
    for index in range(96):
        x = random.uniform(-14.0, 14.0)
        y = random.uniform(-7.6, 7.3)
        z = random.uniform(-.75, 1.1)
        radius = random.uniform(.008, .026)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=radius,
                                             location=(x, y, z))
        dot = bpy.context.object
        dot.name = f"DO_MICRO_PARTICLE_{index:03d}"
        dot.data.materials.append(material)
        dot.parent = root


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
    warm.data.energy = 680
    warm.data.size = 6.5
    warm.data.color = (1.0, .65, .29)

    bpy.ops.object.light_add(type="AREA", location=(0.0, 8.0, 6.5))
    rim = bpy.context.object
    rim.name = "DO_LIGHT_DEPTH_RIM"
    rim.data.energy = 520
    rim.data.size = 10.0
    rim.data.color = (.08, .68, .74)


def add_camera():
    bpy.ops.object.camera_add(location=(0.0, -24.8, 24.0))
    camera = bpy.context.object
    camera.name = "DO_CAMERA_STATIC_GATE_V1"
    target = Vector((0.0, .15, .25))
    camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.type = "PERSP"
    camera.data.lens = 50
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
    scene.name = "Digital Ocean Static World v1"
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
    root["aio_scene_version"] = "static-world-v1"
    root["aio_visual_source"] = "digital-ocean-dashboard-overview-v1.png"
    bpy.context.collection.objects.link(root)

    materials = {
        "ocean": ocean_material(),
        "floor": principled("MAT_ABYSS", "00040a", roughness=.82),
        "core_fill": principled("MAT_CORE_STRATA", "17130f", .38, .10,
                                "49361a", .15, alpha=.58),
        "core_line": principled("MAT_CORE_CONTOUR", "9e8652", .30, .10,
                                "d6b86d", 1.05),
        "core_glow": principled("MAT_CORE_INNER_GLOW", "563a18", .28, .0,
                                "ffcb72", 2.0, alpha=.34),
        "domain_fill": principled("MAT_DOMAIN_STRATA", "04171c", .42, .06,
                                  "07353c", .10, alpha=.46),
        "domain_line": principled("MAT_DOMAIN_CONTOUR", "266f73", .34, .04,
                                  "3d9f9f", .58),
        "domain_glow": principled("MAT_DOMAIN_INNER_GLOW", "0b4444", .32, .0,
                                  "63d4aa", 1.25, alpha=.24),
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
