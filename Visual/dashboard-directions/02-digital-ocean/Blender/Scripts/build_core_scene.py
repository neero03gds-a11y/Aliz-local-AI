import bpy
import math
import os
import random
from mathutils import Vector


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MASTER = os.path.join(ROOT, "Masters", "digital-ocean-core-v1.blend")
RENDER = os.path.join(ROOT, "DraftRenders", "digital-ocean-core-v1.png")
EXPORT = os.path.join(ROOT, "DraftExports", "digital-ocean-core-v1.glb")
SEED = 20260808
random.seed(SEED)


def ensure_dirs():
    for name in ("Masters", "DraftRenders", "DraftExports", "References"):
        os.makedirs(os.path.join(ROOT, name), exist_ok=True)


def clean_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for data_group in (bpy.data.materials, bpy.data.curves, bpy.data.meshes,
                       bpy.data.cameras, bpy.data.lights):
        for block in list(data_group):
            if block.users == 0:
                data_group.remove(block)


def rgba(hex_color, alpha=1.0):
    value = hex_color.lstrip("#")
    return tuple(int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (alpha,)


def material_principled(name, base, metallic=0.0, roughness=0.4,
                        emission=None, emission_strength=0.0, transmission=0.0,
                        alpha=1.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.diffuse_color = rgba(base, alpha)
    nodes = mat.node_tree.nodes
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = rgba(base, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = transmission
    if emission:
        bsdf.inputs["Emission Color"].default_value = rgba(emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
        mat.surface_render_method = "DITHERED"
    return mat


def make_ocean_material():
    mat = bpy.data.materials.new("MAT_Ocean_Depth")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1.8
    noise.inputs["Detail"].default_value = 5.0
    noise.inputs["Roughness"].default_value = 0.55
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.16
    bump.inputs["Distance"].default_value = 0.22
    layer = nt.nodes.new("ShaderNodeLayerWeight")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = rgba("001018", 1)
    ramp.color_ramp.elements[1].color = rgba("043848", 1)
    ramp.color_ramp.elements[0].position = 0.18
    ramp.color_ramp.elements[1].position = 0.92
    bsdf.inputs["Metallic"].default_value = 0.18
    bsdf.inputs["Roughness"].default_value = 0.22
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.35
        bsdf.inputs["Coat Roughness"].default_value = 0.12
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(layer.outputs["Facing"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def add_plane(name, size, z, material):
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, z))
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(material)
    return obj


def add_bathymetric_floor(material, island_defs):
    cols, rows = 121, 69
    width, depth = 29.0, 16.2
    verts = []
    faces = []
    for row in range(rows):
        y = -depth / 2 + depth * row / (rows - 1)
        for col in range(cols):
            x = -width / 2 + width * col / (cols - 1)
            height = -0.52
            for ox, oy, radius, strength, variant in island_defs:
                dx = x - ox
                dy = (y - oy) / 0.79
                d2 = dx * dx + dy * dy
                irregular = 1.0 + 0.10 * math.sin(x * 1.15 + variant) * math.cos(y * 1.37 - variant)
                height += strength * math.exp(-d2 / (2 * radius * radius)) * irregular
            height += 0.035 * math.sin(x * 1.7 + y * 0.9) * math.cos(y * 2.1 - x * 0.33)
            verts.append((x, y, height))
    for row in range(rows - 1):
        for col in range(cols - 1):
            a = row * cols + col
            b = a + 1
            c = a + cols + 1
            d = a + cols
            faces.append((a, b, c, d))
    mesh = bpy.data.meshes.new("MESH_Digital_Ocean_Bathymetry")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("DO_BATHYMETRIC_FLOOR", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(material)
    bevel = obj.modifiers.new("Fine bathymetric smoothing", "BEVEL")
    bevel.width = 0.025
    bevel.segments = 2
    return obj


def contour_points(level, count=144, scale=1.0, variant=0.0):
    radius = 5.3 * (1.0 - level * 0.075)
    points = []
    phase = level * 0.43
    for i in range(count):
        a = 2 * math.pi * i / count
        irregular = (
            1.0
            + 0.13 * math.sin(3 * a + 0.35 + phase + variant)
            + 0.075 * math.sin(5 * a - 0.8 - phase * 0.6 - variant * 0.4)
            + 0.042 * math.sin(9 * a + 1.5 + phase + variant * 0.7)
        )
        x = radius * irregular * math.cos(a)
        y = radius * (0.78 + 0.025 * level) * irregular * math.sin(a)
        x += 0.42 * math.sin(a * 2.0 + level * 0.2)
        y += 0.18 * math.cos(a * 3.0 - level * 0.25)
        points.append((x * scale, y * scale))
    return points


def add_contour_mesh(prefix, level, fill_material, line_material,
                     location=(0, 0), scale=1.0, variant=0.0):
    pts = contour_points(level, scale=scale, variant=variant)
    z = 0.08 + level * 0.18 * scale
    ox, oy = location
    verts = [(x + ox, y + oy, z) for x, y in pts]
    face = tuple(range(len(verts)))
    mesh = bpy.data.meshes.new(f"MESH_{prefix}_Level_{level:02d}")
    mesh.from_pydata(verts, [], [face])
    mesh.update()
    obj = bpy.data.objects.new(f"DO_{prefix}_LEVEL_{level:02d}", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(fill_material)

    curve_data = bpy.data.curves.new(f"CURVE_{prefix}_Contour_{level:02d}", "CURVE")
    curve_data.dimensions = "3D"
    curve_data.bevel_depth = (0.008 + level * 0.00045) * max(0.65, scale)
    curve_data.bevel_resolution = 3
    spline = curve_data.splines.new("POLY")
    spline.points.add(len(pts))
    for idx, (x, y) in enumerate(pts + [pts[0]]):
        spline.points[idx].co = (x + ox, y + oy, z + 0.018, 1)
    contour = bpy.data.objects.new(f"DO_{prefix}_CONTOUR_{level:02d}", curve_data)
    bpy.context.collection.objects.link(contour)
    contour.data.materials.append(line_material)
    return obj


def add_current(name, points, material, width=0.055):
    data = bpy.data.curves.new(name + "_CURVE", "CURVE")
    data.dimensions = "3D"
    data.bevel_depth = width
    data.bevel_resolution = 5
    spline = data.splines.new("BEZIER")
    spline.bezier_points.add(len(points) - 1)
    for bp, co in zip(spline.bezier_points, points):
        bp.co = co
        bp.handle_left_type = "AUTO"
        bp.handle_right_type = "AUTO"
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(material)
    return obj


def add_current_bundle(name, points, material, particle_material, width=0.008,
                       spread=0.16, strands=5, particles=18):
    objects = []
    for strand in range(strands):
        shift = (strand - (strands - 1) / 2) * spread
        shifted = []
        for idx, (x, y, z) in enumerate(points):
            wave = math.sin(idx * 1.7 + strand * 0.9) * spread * 0.24
            shifted.append((x, y + shift + wave, z + strand * 0.003))
        objects.append(add_current(f"{name}_STRAND_{strand:02d}", shifted,
                                   material, width=width))

    # Bright packets suggest direction without turning the whole path into neon tubing.
    sampled = []
    segments = len(points) - 1
    for pidx in range(particles):
        t = (pidx + 0.35) / particles * segments
        seg = min(segments - 1, int(t))
        local = t - seg
        a = Vector(points[seg])
        b = Vector(points[seg + 1])
        pos = a.lerp(b, local)
        pos.y += math.sin(pidx * 2.11) * spread * 0.55
        sampled.append(pos)
    for pidx, pos in enumerate(sampled):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.025 + (pidx % 3) * 0.008,
                                             location=pos)
        dot = bpy.context.object
        dot.name = f"{name}_PACKET_{pidx:02d}"
        dot.data.materials.append(particle_material)
        objects.append(dot)
    return objects


def add_depth_spokes(prefix, location, scale, material, count=18):
    ox, oy = location
    for idx in range(count):
        a = 2 * math.pi * idx / count
        radius = 4.55 * scale * (1 + 0.08 * math.sin(idx * 1.71))
        top = 1.63 * scale
        bottom = -0.12
        x = ox + math.cos(a) * radius
        y = oy + math.sin(a) * radius * 0.78
        add_current(f"DO_{prefix}_DEPTH_{idx:02d}",
                    [(x, y, bottom), (x * 0.995 + ox * 0.005,
                                      y * 0.995 + oy * 0.005, top)],
                    material, width=0.0035)


def add_core_beacon(material):
    add_current("DO_CORE_BEACON", [(0, -0.2, 0.2), (0, -0.2, 4.7)],
                material, width=0.015)
    for idx, radius in enumerate((0.16, 0.28, 0.43, 0.62)):
        bpy.ops.mesh.primitive_torus_add(major_radius=radius, minor_radius=0.012,
                                        major_segments=96, minor_segments=8,
                                        location=(0, -0.2, 2.02 + idx * 0.025))
        ring = bpy.context.object
        ring.name = f"DO_CORE_BEACON_RING_{idx:02d}"
        ring.data.materials.append(material)


def add_anchor(name, location):
    obj = bpy.data.objects.new(name, None)
    obj.empty_display_type = "SPHERE"
    obj.empty_display_size = 0.16
    obj.location = location
    obj["aio_role"] = "ui_anchor"
    obj["aio_theme"] = "digital_ocean"
    bpy.context.collection.objects.link(obj)
    return obj


def add_camera():
    bpy.ops.object.camera_add(location=(0, -20.5, 28.0))
    cam = bpy.context.object
    cam.name = "DO_CAMERA_MASTER"
    direction = Vector((0, 0, 0.65)) - cam.location
    cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = 26.0
    cam.data.lens = 48
    bpy.context.scene.camera = cam
    return cam


def add_lights():
    bpy.ops.object.light_add(type="AREA", location=(-5.5, -3.0, 11.0))
    key = bpy.context.object
    key.name = "DO_LIGHT_MOON_CYAN"
    key.data.energy = 360
    key.data.shape = "DISK"
    key.data.size = 8.0
    key.data.color = (0.18, 0.72, 1.0)

    bpy.ops.object.light_add(type="AREA", location=(4.0, -2.0, 8.0))
    fill = bpy.context.object
    fill.name = "DO_LIGHT_CORE_WARM"
    fill.data.energy = 330
    fill.data.size = 6.0
    fill.data.color = (1.0, 0.69, 0.31)

    bpy.ops.object.light_add(type="AREA", location=(0, 7.0, 6.0))
    rim = bpy.context.object
    rim.name = "DO_LIGHT_RIM"
    rim.data.energy = 260
    rim.data.size = 9.0
    rim.data.color = (0.05, 0.62, 0.82)


def build():
    ensure_dirs()
    clean_scene()
    scene = bpy.context.scene
    scene.name = "Digital Ocean Core v1"
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 50
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    scene.render.filepath = RENDER
    scene.render.image_settings.color_mode = "RGBA"
    scene.view_settings.look = "AgX - Medium High Contrast"

    scene.world.color = rgba("00070c", 1)[:3]
    world = scene.world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = rgba("00070c", 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.18

    root = bpy.data.objects.new("DO_WORLD_ROOT", None)
    root.empty_display_type = "CIRCLE"
    root["aio_scene_version"] = "1.0.0"
    root["aio_visual_source"] = "digital-ocean-dashboard-overview-v1.png"
    bpy.context.collection.objects.link(root)

    ocean = make_ocean_material()
    deep = material_principled("MAT_Deep_Floor", "00060b", roughness=0.7)
    island_fill = material_principled(
        "MAT_Island_Bathymetry", "03151b", metallic=0.12, roughness=0.38,
        emission="06323a", emission_strength=0.035, alpha=0.22)
    core_fill = material_principled(
        "MAT_Core_Bathymetry", "211c15", metallic=0.18, roughness=0.34,
        emission="5a3a16", emission_strength=0.09, alpha=0.28)
    contour = material_principled(
        "MAT_Core_Contour", "cba45e", metallic=0.22, roughness=0.3,
        emission="ffcb72", emission_strength=1.25)
    contour_cyan = material_principled(
        "MAT_Island_Contour", "1d6d76", metallic=0.12, roughness=0.3,
        emission="48b8c1", emission_strength=0.72)
    cyan = material_principled(
        "MAT_Data_Current", "1ad9f4", metallic=0.08, roughness=0.18,
        emission="22dff6", emission_strength=2.8)
    cyan_soft = material_principled(
        "MAT_Current_Soft", "0c7893", roughness=0.28,
        emission="13b7d2", emission_strength=0.75)
    particle = material_principled(
        "MAT_Data_Packet", "9aebf5", roughness=0.12,
        emission="8eefff", emission_strength=5.5)
    depth_line = material_principled(
        "MAT_Depth_Line", "0b3942", roughness=0.4,
        emission="0c6370", emission_strength=0.34)
    terrain = material_principled(
        "MAT_Bathymetric_Floor", "001117", metallic=0.12, roughness=0.5,
        emission="06303a", emission_strength=0.025, alpha=0.16)

    add_plane("DO_DEEP_FLOOR", 60, -0.42, deep).parent = root
    surface = add_plane("DO_OCEAN_SURFACE", 48, 0.0, ocean)
    surface.parent = root

    floor_defs = [(0, -0.2, 3.4, 1.52, 0.3)]
    floor_defs.extend((loc[0], loc[1], 1.25 + island_scale * 0.8,
                       0.52 + island_scale * 0.6, variant)
                      for _prefix, loc, island_scale, variant in [
                          ("TASKS", (-8.2, 4.3), 0.39, 0.8),
                          ("MEMORY", (7.2, 4.8), 0.43, 1.7),
                          ("RELATIONS", (-10.1, -0.8), 0.31, 2.4),
                          ("CAPABILITIES", (10.0, 0.5), 0.34, 3.2),
                          ("AI", (-7.2, -5.2), 0.38, 4.1),
                          ("SYSTEM", (2.2, -5.9), 0.33, 5.0),
                          ("AUTOMATION", (9.2, -4.4), 0.36, 5.8),
                      ])
    add_bathymetric_floor(terrain, floor_defs).parent = root

    for level in range(12):
        obj = add_contour_mesh("CORE", level, core_fill, contour,
                               location=(0, -0.2), scale=0.82, variant=0.3)
        obj.parent = root

    satellite_islands = [
        ("TASKS", (-8.2, 4.3), 0.39, 0.8),
        ("MEMORY", (7.2, 4.8), 0.43, 1.7),
        ("RELATIONS", (-10.1, -0.8), 0.31, 2.4),
        ("CAPABILITIES", (10.0, 0.5), 0.34, 3.2),
        ("AI", (-7.2, -5.2), 0.38, 4.1),
        ("SYSTEM", (2.2, -5.9), 0.33, 5.0),
        ("AUTOMATION", (9.2, -4.4), 0.36, 5.8),
    ]
    for prefix, loc, island_scale, variant in satellite_islands:
        for level in range(9):
            obj = add_contour_mesh(prefix, level, island_fill, contour_cyan,
                                   location=loc, scale=island_scale, variant=variant)
            obj.parent = root

    add_depth_spokes("CORE", (0, -0.2), 0.82, depth_line, count=28)
    for prefix, loc, island_scale, _variant in satellite_islands:
        add_depth_spokes(prefix, loc, island_scale, depth_line, count=10)

    current_paths = [
        [(-10.0, -0.8, 0.14), (-7, -2.7, 0.16), (-3.2, -2.1, 0.19), (-0.5, 0.1, 0.24)],
        [(9.2, -4.4, 0.13), (6.7, -3.0, 0.16), (4.2, -1.0, 0.19), (1.0, 0.2, 0.24)],
        [(-8.2, 4.3, 0.13), (-6.2, 3.1, 0.16), (-4.1, 1.5, 0.19), (-0.8, 0.5, 0.24)],
        [(7.2, 4.8, 0.13), (6.0, 3.6, 0.16), (3.7, 2.4, 0.19), (0.7, 0.6, 0.24)],
        [(10.0, 0.5, 0.13), (7.4, 0.1, 0.16), (4.6, 0.0, 0.19), (1.0, 0.0, 0.24)],
        [(-7.2, -5.2, 0.13), (-5.8, -3.9, 0.16), (-3.4, -2.1, 0.19), (-0.7, -0.3, 0.24)],
        [(2.2, -5.9, 0.13), (2.0, -4.3, 0.16), (1.5, -2.4, 0.19), (0.3, -0.5, 0.24)],
    ]
    for idx, pts in enumerate(current_paths, 1):
        for obj in add_current_bundle(
                f"DO_CURRENT_{idx:02d}", pts,
                cyan if idx % 2 else cyan_soft, particle,
                width=0.006 if idx % 2 else 0.004,
                spread=0.105, strands=5, particles=16):
            obj.parent = root

    # Fine parallel traces make the currents read as flowing systems instead of rings.
    for idx, y in enumerate((-6.3, -5.7, 5.9, 6.5), 10):
        pts = [(-12, y, 0.12), (-6, y * 0.72, 0.16), (0, y * 0.45, 0.19),
               (6, y * 0.72, 0.16), (12, y, 0.12)]
        add_current(f"DO_CURRENT_{idx:02d}", pts, cyan_soft, width=0.006).parent = root

    add_core_beacon(contour)

    add_anchor("ANCHOR_CORE_LABEL", (0.1, 0.0, 3.6)).parent = root
    add_anchor("ANCHOR_CORE_WINDOW", (2.8, -1.0, 2.2)).parent = root
    add_camera()
    add_lights()

    bpy.ops.wm.save_as_mainfile(filepath=MASTER)
    bpy.ops.render.render(write_still=True)
    try:
        bpy.ops.export_scene.gltf(filepath=EXPORT, export_format="GLB",
                                  export_extras=True, export_cameras=True,
                                  export_lights=True)
    except Exception as exc:
        print(f"GLB export warning: {exc}")
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)


if __name__ == "__main__":
    build()
