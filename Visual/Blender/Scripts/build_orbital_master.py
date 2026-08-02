from pathlib import Path
import math

import bpy
from mathutils import Matrix, Vector


ROOT = Path(__file__).resolve().parents[1]
BUILD_STAGE = "complete"
MODELS = ROOT / "Assets" / "Models"
TEXTURES = ROOT / "Assets" / "Textures"
MASTER = ROOT / "Masters" / "orbital-earth-v1.blend"

# Vizuális, fizikailag hihető arányrendszer. A valódi csillagászati
# távolságok helyett a Föld sugara a jelenet közös mértékegysége.
EARTH_RADIUS = 3.15
RING_MAJOR_RADIUS = EARTH_RADIUS * (1.92 / 1.48)
RING_MINOR_RADIUS = EARTH_RADIUS * 0.095
MOON_DISTANCE = EARTH_RADIUS * 3.35
# A jóváhagyott 2878×1794-es prototípus-kompozíció kamerahelyzetéhez
# kalibrált jobb felső Hold-horgony.
MOON_POSITION = (10.5, 0.35, 6.1)
MOON_DIAMETER = EARTH_RADIUS * 0.52


def collection(name, parent=None):
    item = bpy.data.collections.new(name)
    (parent or bpy.context.scene.collection).children.link(item)
    return item


def move_to_collection(obj, target):
    for current in list(obj.users_collection):
        current.objects.unlink(obj)
    target.objects.link(obj)


def empty(name, target, location=(0, 0, 0)):
    obj = bpy.data.objects.new(name, None)
    target.objects.link(obj)
    obj.location = location
    obj.empty_display_type = "PLAIN_AXES"
    obj.empty_display_size = 0.24
    return obj


def look_at(obj, target=(0, 0, 0)):
    direction = Vector(target) - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def image_material(name, image_path, emission_strength=0.18, metallic=0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    for node in list(nodes):
        nodes.remove(node)
    output = nodes.new("ShaderNodeOutputMaterial")
    shader = nodes.new("ShaderNodeBsdfPrincipled")
    texture = nodes.new("ShaderNodeTexImage")
    texture.image = bpy.data.images.load(str(image_path), check_existing=True)
    shader.inputs["Metallic"].default_value = metallic
    shader.inputs["Roughness"].default_value = 0.34
    shader.inputs["Emission Strength"].default_value = emission_strength
    links.new(texture.outputs["Color"], shader.inputs["Base Color"])
    links.new(texture.outputs["Color"], shader.inputs["Emission Color"])
    links.new(shader.outputs["BSDF"], output.inputs["Surface"])
    return mat


def grayscale_image_material(name, image_path, emission_strength=0.12):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()
    output = nodes.new("ShaderNodeOutputMaterial")
    shader = nodes.new("ShaderNodeBsdfPrincipled")
    texture = nodes.new("ShaderNodeTexImage")
    desaturate = nodes.new("ShaderNodeHueSaturation")
    texture.image = bpy.data.images.load(str(image_path), check_existing=True)
    desaturate.inputs["Saturation"].default_value = 0.0
    shader.inputs["Metallic"].default_value = 0.0
    shader.inputs["Roughness"].default_value = 0.72
    shader.inputs["Emission Strength"].default_value = emission_strength
    links.new(texture.outputs["Color"], desaturate.inputs["Color"])
    links.new(desaturate.outputs["Color"], shader.inputs["Base Color"])
    links.new(desaturate.outputs["Color"], shader.inputs["Emission Color"])
    links.new(shader.outputs["BSDF"], output.inputs["Surface"])
    return mat


def glowing_material(name, base, emission, strength=2.0, metallic=0.25):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*base, 1)
    shader.inputs["Emission Color"].default_value = (*emission, 1)
    shader.inputs["Emission Strength"].default_value = strength
    shader.inputs["Metallic"].default_value = metallic
    shader.inputs["Roughness"].default_value = 0.28
    return mat


def style_imported_meshes(imported):
    fallback = None
    for obj in imported:
        if obj.type != "MESH":
            continue
        if not obj.data.materials:
            if fallback is None:
                fallback = glowing_material(
                    "MAT_AIO_COMPONENT_FALLBACK",
                    (0.025, 0.09, 0.12),
                    (0.0, 0.48, 0.72),
                    0.32,
                    0.18,
                )
            obj.data.materials.append(fallback)
        for material in obj.data.materials:
            if material is None or not material.use_nodes:
                continue
            nodes = material.node_tree.nodes
            links = material.node_tree.links
            shader = next((node for node in nodes if node.type == "BSDF_PRINCIPLED"), None)
            if shader is None:
                continue
            base_input = shader.inputs.get("Base Color")
            emission_input = shader.inputs.get("Emission Color")
            strength_input = shader.inputs.get("Emission Strength")
            roughness_input = shader.inputs.get("Roughness")
            if base_input and emission_input:
                if base_input.is_linked:
                    source = base_input.links[0].from_socket
                    if not emission_input.is_linked:
                        links.new(source, emission_input)
                else:
                    emission_input.default_value = base_input.default_value
            if strength_input:
                strength_input.default_value = 0.22
            if roughness_input:
                roughness_input.default_value = min(roughness_input.default_value, 0.42)


def add_orbit(name, radius, rotation, target, material):
    bpy.ops.mesh.primitive_torus_add(
        major_radius=radius,
        minor_radius=0.008,
        major_segments=192,
        minor_segments=8,
    )
    orbit = bpy.context.object
    orbit.name = name
    move_to_collection(orbit, target)
    orbit.location.y = 1.4
    orbit.rotation_euler = tuple(math.radians(value) for value in rotation)
    orbit.data.materials.append(material)
    return orbit


def add_security_ring(name, major_radius, target, outer_material, inner_material, edge_material):
    """A működő Three.js createRibbonGeometry pontos Blender-megfelelője."""
    major_segments = 256
    cross_segments = 24
    prototype_scale = EARTH_RADIUS / 1.48
    radial_half_width = 0.045 * prototype_scale
    axial_half_height = 0.19 * prototype_scale
    outer_bulge_size = 0.035 * prototype_scale
    vertices = []
    faces = []

    for major_index in range(major_segments):
        theta = math.tau * major_index / major_segments
        cos_theta = math.cos(theta)
        sin_theta = math.sin(theta)
        for cross_index in range(cross_segments):
            phi = math.tau * cross_index / cross_segments
            cos_phi = math.cos(phi)
            sin_phi = math.sin(phi)
            outer_bulge = max(cos_phi, 0.0) ** 1.65 * outer_bulge_size
            radial = cos_phi * radial_half_width + outer_bulge
            axial = sin_phi * axial_half_height
            radius = major_radius + radial
            vertices.append((radius * cos_theta, axial, radius * sin_theta))

    for major_index in range(major_segments):
        next_major = (major_index + 1) % major_segments
        for cross_index in range(cross_segments):
            next_cross = (cross_index + 1) % cross_segments
            a = major_index * cross_segments + cross_index
            b = next_major * cross_segments + cross_index
            c = next_major * cross_segments + next_cross
            d = major_index * cross_segments + next_cross
            faces.append((a, b, c, d))

    mesh = bpy.data.meshes.new(f"{name}_MESH")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    ring = bpy.data.objects.new(name, mesh)
    target.objects.link(ring)
    ring.data.materials.append(outer_material)
    ring.data.materials.append(inner_material)
    ring.data.materials.append(edge_material)

    uv_layer = mesh.uv_layers.new(name="AIO_RING_UV")
    for polygon in mesh.polygons:
        major_index = polygon.index // cross_segments
        cross_index = polygon.index % cross_segments
        p0 = cross_index / cross_segments
        p1 = (cross_index + 1) / cross_segments
        midpoint = (p0 + p1) * 0.5
        if midpoint < 0.223 or midpoint > 0.777:
            polygon.material_index = 0
            repetitions = 7.0
            phase = 0.0
            v0 = (p0 - 0.777) / 0.446 if p0 > 0.777 else 0.5 + p0 / 0.446
            v1 = (p1 - 0.777) / 0.446 if p1 > 0.777 else 0.5 + p1 / 0.446
        elif midpoint > 0.277 and midpoint < 0.723:
            polygon.material_index = 1
            repetitions = 6.0
            phase = 0.37
            v0 = (p0 - 0.277) / 0.446
            v1 = (p1 - 0.277) / 0.446
        else:
            polygon.material_index = 2
            repetitions = 1.0
            phase = 0.0
            v0 = 0.5
            v1 = 0.5
        u0 = major_index / major_segments * repetitions + phase
        u1 = (major_index + 1) / major_segments * repetitions + phase
        for loop_index, uv in zip(polygon.loop_indices, ((u0, v0), (u1, v0), (u1, v1), (u0, v1))):
            uv_layer.data[loop_index].uv = uv

    for polygon in mesh.polygons:
        polygon.use_smooth = True
    ring["geometry_profile"] = "prototype_createRibbonGeometry_v1"
    ring["uv_seam_major_index"] = 0
    return ring


def setup_world(scene):
    if scene.world is None:
        scene.world = bpy.data.worlds.new("AIO_WORLD")
    scene.world.use_nodes = True
    background = scene.world.node_tree.nodes.get("Background")
    background.inputs["Color"].default_value = (0.0003, 0.003, 0.006, 1)
    background.inputs["Strength"].default_value = 0.055


def atmosphere_material(name):
    material = bpy.data.materials.new(name)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    links = material.node_tree.links
    nodes.clear()
    output = nodes.new("ShaderNodeOutputMaterial")
    transparent = nodes.new("ShaderNodeBsdfTransparent")
    emission = nodes.new("ShaderNodeEmission")
    fresnel = nodes.new("ShaderNodeFresnel")
    mix = nodes.new("ShaderNodeMixShader")
    emission.inputs["Color"].default_value = (0.0, 0.34, 0.62, 1)
    emission.inputs["Strength"].default_value = 0.18
    fresnel.inputs["IOR"].default_value = 1.08
    links.new(fresnel.outputs["Fac"], mix.inputs[0])
    links.new(transparent.outputs[0], mix.inputs[1])
    links.new(emission.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], output.inputs["Surface"])
    if hasattr(material, "surface_render_method"):
        material.surface_render_method = "DITHERED"
    return material


def import_component(identifier, filename, target, location, scale, rotation=(0, 0, 0)):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(MODELS / filename))
    imported = [obj for obj in bpy.data.objects if obj not in before]
    component = empty(identifier, target, location)
    component.rotation_euler = tuple(math.radians(value) for value in rotation)
    offset = empty(identifier.replace("AIO_", "MODEL_OFFSET_"), target)
    offset.parent = component
    for obj in imported:
        move_to_collection(obj, target)
    style_imported_meshes(imported)
    imported_set = set(imported)
    roots = [obj for obj in imported if obj.parent not in imported_set]
    for obj in roots:
        obj.parent = offset
    bpy.context.view_layer.update()
    corners = []
    for obj in imported:
        if obj.type == "MESH":
            corners.extend(obj.matrix_world @ Vector(corner) for corner in obj.bound_box)
    if corners:
        low = Vector((min(v.x for v in corners), min(v.y for v in corners), min(v.z for v in corners)))
        high = Vector((max(v.x for v in corners), max(v.y for v in corners), max(v.z for v in corners)))
        center = (low + high) * 0.5
        extent = max(high.x - low.x, high.y - low.y, high.z - low.z)
        factor = scale / max(extent, 0.0001)
        offset.location = -center * factor
        offset.scale = (factor,) * 3
    component["semantic_id"] = identifier
    component["base_position"] = list(location)
    component["base_rotation_degrees"] = list(rotation)
    component["base_scale"] = scale
    return component


def add_anchor(identifier, location, target):
    anchor = empty(identifier, target, location)
    anchor["ui_anchor"] = True
    return anchor


def add_calibration_label(identifier, text, location, linked_object, target, material):
    """Kamerába néző Blender-felirat, kizárólag a vizuális kalibráláshoz."""
    curve = bpy.data.curves.new(identifier, "FONT")
    curve.body = text
    curve.align_x = "CENTER"
    curve.align_y = "CENTER"
    curve.size = 0.34
    curve.extrude = 0.003
    curve.bevel_depth = 0.0015
    label = bpy.data.objects.new(identifier, curve)
    target.objects.link(label)
    label.location = location
    label.rotation_euler = (math.radians(90), 0, 0)
    label.data.materials.append(material)
    label["calibration_label"] = True
    label["linked_semantic_id"] = linked_object
    linked = bpy.data.objects.get(linked_object)
    if linked is not None:
        # A felirat együtt mozog a komponenssel, de nem örökli annak forgását
        # vagy méretezését, ezért a kamerában mindig olvasható marad.
        label.location = Vector(location) - linked.location
        follow = label.constraints.new(type="COPY_LOCATION")
        follow.name = "AIO_FOLLOW_COMPONENT"
        follow.target = linked
        follow.use_offset = True
    return label


def configure_calibration_workspace(scene, movable_identifiers):
    """A központi világot lezárja, a kalibrálandó gyökereket mozgathatóvá teszi."""
    movable = {bpy.data.objects.get(identifier) for identifier in movable_identifiers}
    movable.discard(None)
    for obj in scene.objects:
        obj.hide_select = True
        obj.select_set(False)
    for obj in movable:
        obj.hide_select = False
        obj.show_name = False
        obj.show_in_front = True
        obj.empty_display_type = "CIRCLE"
        obj.empty_display_size = 0.28
        obj["calibration_movable"] = True
    scene["calibration_mode"] = True
    scene["calibration_camera"] = "AIO_CAMERA_MAIN"
    scene["calibration_instructions"] = "G=mozgatas, R=forgatas, S=meretezes; a kamera es a kozponti vilag zarolt"


def main():
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for item in list(bpy.data.collections):
        bpy.data.collections.remove(item)
    for datablocks in (
        bpy.data.meshes,
        bpy.data.curves,
        bpy.data.materials,
        bpy.data.images,
        bpy.data.cameras,
        bpy.data.lights,
    ):
        for block in list(datablocks):
            if block.users == 0:
                datablocks.remove(block)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 1439
    scene.render.resolution_y = 897
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = str(ROOT / "DraftExports" / "orbital-master-first-light.png")
    setup_world(scene)

    root_collection = collection("AIO_ORBITAL_ROOT")
    refs = collection("00_REFERENCE", root_collection)
    cameras = collection("10_CAMERAS", root_collection)
    lights = collection("20_LIGHTS", root_collection)
    core = collection("30_CORE", root_collection)
    components = collection("40_COMPONENTS", root_collection)
    shuttles = collection("50_SHUTTLES", root_collection)
    data_paths = collection("60_DATA_PATHS", root_collection)
    anchors = collection("70_UI_ANCHORS", root_collection)
    collection("90_EXPORT", root_collection)

    world_root = empty("AIO_ROOT", core)
    world_root["scene_id"] = "aio.orbital.earth.v1"
    world_root["random_initial_transforms"] = False
    spatial_rig = empty("AIO_SPATIAL_RIG", core)
    spatial_rig["unit"] = "earth_radius"
    spatial_rig["earth_radius"] = EARTH_RADIUS
    spatial_rig["moon_distance_in_earth_radii"] = 3.65
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))

    bpy.ops.mesh.primitive_uv_sphere_add(segments=192, ring_count=96, radius=EARTH_RADIUS)
    earth = bpy.context.object
    earth.name = "AIO_EARTH"
    earth.parent = spatial_rig
    move_to_collection(earth, core)
    earth.data.materials.append(image_material("MAT_AIO_EARTH_BASE", TEXTURES / "earth-world-aio.png", 0.12))
    earth["semantic_id"] = "AIO_EARTH"

    # Rendezett hosszúsági–szélességi rács: a jóváhagyott prototípus
    # négyszögletes Föld-hálóját követi a korábbi háromszögelt iko-háló helyett.
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=EARTH_RADIUS * 1.022)
    network = bpy.context.object
    network.name = "AIO_EARTH_NETWORK_SHELL"
    network.parent = spatial_rig
    move_to_collection(network, core)
    network.data.materials.append(glowing_material("MAT_AIO_EARTH_NETWORK", (0.0, 0.008, 0.014), (0.0, 0.34, 0.62), 0.42, 0.02))
    wire = network.modifiers.new("AIO_NETWORK_WIREFRAME", "WIREFRAME")
    wire.thickness = 0.006
    wire.use_replace = True

    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=EARTH_RADIUS * 1.018)
    atmosphere = bpy.context.object
    atmosphere.name = "AIO_EARTH_ATMOSPHERE"
    atmosphere.parent = spatial_rig
    move_to_collection(atmosphere, core)
    atmosphere.data.materials.append(atmosphere_material("MAT_AIO_EARTH_ATMOSPHERE"))

    ring = add_security_ring(
        "AIO_SECURITY_RING",
        RING_MAJOR_RADIUS,
        core,
        image_material("MAT_AIO_SECURITY_RING", TEXTURES / "security-ring-strip-v1.png", 0.62, 0.38),
        image_material("MAT_AIO_SECURITY_RING_INNER", TEXTURES / "security-ring-strip-v1.png", 0.52, 0.34),
        glowing_material("MAT_AIO_SECURITY_RING_EDGE", (0.32, 0.11, 0.004), (1.0, 0.56, 0.04), 1.3, 0.42),
    )
    ring.parent = spatial_rig
    # Three.js: carrier.rotation.z = 0.22, plane.rotation.x = -1.12.
    # A prototípus XY/Z koordinátáit Blender XZ/Y koordinátáira konjugáljuk.
    axis_swap = Matrix(((1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 1.0, 0.0)))
    prototype_rotation = Matrix.Rotation(0.22, 3, "Z") @ Matrix.Rotation(-1.12, 3, "X")
    ring.rotation_euler = (axis_swap @ prototype_rotation @ axis_swap).to_euler("XYZ")
    ring["semantic_id"] = "AIO_SECURITY_RING"

    orbit_material = glowing_material(
        "MAT_AIO_ORBIT_PATH",
        (0.0004, 0.005, 0.008),
        (0.0, 0.08, 0.13),
        0.055,
        0.0,
    )
    add_orbit("AIO_ORBIT_INNER", 5.45, (66, -18, 7), data_paths, orbit_material)
    add_orbit("AIO_ORBIT_MIDDLE", 7.15, (74, 12, -11), data_paths, orbit_material)
    add_orbit("AIO_ORBIT_OUTER", 9.15, (81, -8, 18), data_paths, orbit_material)
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))
    if BUILD_STAGE == "core":
        return

    moon = empty("AIO_STORAGE_MOON", core, MOON_POSITION)
    moon.parent = spatial_rig
    moon["semantic_id"] = "AIO_STORAGE_MOON"
    moon["base_position"] = list(MOON_POSITION)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=MOON_DIAMETER * 0.5)
    moon_surface = bpy.context.object
    moon_surface.name = "AIO_STORAGE_MOON_SURFACE"
    move_to_collection(moon_surface, core)
    moon_surface.parent = moon
    moon_surface.data.materials.append(grayscale_image_material("MAT_AIO_MOON_BASE", TEXTURES / "moon-surface-aio.png", 0.12))
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=MOON_DIAMETER * 0.508)
    moon_network = bpy.context.object
    moon_network.name = "AIO_STORAGE_MOON_NETWORK"
    move_to_collection(moon_network, core)
    moon_network.parent = moon
    moon_network.data.materials.append(glowing_material("MAT_AIO_MOON_NETWORK", (0.022, 0.024, 0.026), (0.42, 0.44, 0.46), 0.14, 0.0))
    moon_wire = moon_network.modifiers.new("AIO_MOON_WIREFRAME", "WIREFRAME")
    moon_wire.thickness = 0.004
    moon_wire.use_replace = True
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))

    # Ügynökök: bal felső horgony, a textúrázott paneloldal a kamera felé néz.
    import_component("AIO_COMPONENT_AGENTS", "satellite-interstellar.glb", components, (-13.3, 0.1, 5.9), 1.25, (78, 15, -28))
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))
    import_component("AIO_COMPONENT_AI_PROVIDERS", "satellite-simple-low-poly.glb", components, (-5.3, 0.0, 8.3), 1.1, (70, 18, 8))
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))
    # Egyetlen ISS: a prototípus bal oldali Képességek-horgonyához kalibrálva.
    import_component("AIO_COMPONENT_SKILLS_ISS", "iss.glb", components, (-15.0, 0.2, 0.2), 1.6, (82, 10, -12))
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))
    # Rendszerkörnyezet: jól olvasható, két napelemes szárnyú műhold.
    import_component("AIO_COMPONENT_PLATFORM", "satellite-simple-low-poly.glb", components, (-11.7, 0.0, -6.7), 1.05, (68, 10, -18))
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))
    import_component("AIO_COMPONENT_DEVICES", "satellite-interstellar.glb", components, (-2.3, 0.1, -8.2), 0.95, (75, 22, 8))
    import_component("AIO_COMPONENT_AUTOMATION", "satellite-interstellar.glb", components, (9.5, 0.15, -6.8), 1.0, (76, -14, 22))
    import_component("AIO_COMPONENT_CONNECTIONS", "satellite-simple-low-poly.glb", components, (13.6, 0.0, 0.0), 1.0, (70, 14, -20))
    import_component("AIO_SHUTTLE_DISCOVERY", "shuttle-discovery.glb", shuttles, (-6.8, -0.9, 3.6), 0.82, (90, 0, -25))
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))
    import_component("AIO_SHUTTLE_ATLANTIS", "shuttle-atlantis.glb", shuttles, (-2.4, -0.85, -8.3), 0.82, (90, 0, 145))
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))

    anchor_positions = {
        "ANCHOR_LABEL_EARTH": (3.8, -0.35, 4.0),
        "ANCHOR_LABEL_SECURITY": (5.0, -0.35, 0.35),
        "ANCHOR_LABEL_STORAGE": (12.0, -0.35, 7.1),
        "ANCHOR_LABEL_AGENTS": (-12.0, -0.35, 6.9),
        "ANCHOR_LABEL_AI_PROVIDERS": (-3.8, -0.35, 8.8),
        "ANCHOR_LABEL_SKILLS": (-13.5, -0.35, 1.35),
        "ANCHOR_LABEL_PLATFORM": (-10.3, -0.35, -5.65),
        "ANCHOR_LABEL_DEVICES": (-1.1, -0.35, -7.2),
        "ANCHOR_LABEL_AUTOMATION": (8.1, -0.35, -5.8),
        "ANCHOR_LABEL_CONNECTIONS": (12.2, -0.35, 1.1),
        "ANCHOR_LABEL_DISCOVERY": (-5.9, -0.85, 4.6),
        "ANCHOR_LABEL_ATLANTIS": (-1.3, -0.35, -7.3),
    }
    for identifier, position in anchor_positions.items():
        add_anchor(identifier, position, anchors)

    label_material = glowing_material(
        "MAT_AIO_CALIBRATION_LABEL",
        (0.02, 0.12, 0.16),
        (0.15, 0.78, 1.0),
        0.9,
        0.0,
    )
    security_label_material = glowing_material(
        "MAT_AIO_CALIBRATION_LABEL_SECURITY",
        (0.18, 0.075, 0.005),
        (1.0, 0.54, 0.05),
        1.0,
        0.05,
    )
    calibration_labels = {
        "AIO_LABEL_EARTH": ("ALL-is-One", anchor_positions["ANCHOR_LABEL_EARTH"], "AIO_EARTH", label_material),
        "AIO_LABEL_SECURITY": ("Biztonság", anchor_positions["ANCHOR_LABEL_SECURITY"], "AIO_SECURITY_RING", security_label_material),
        "AIO_LABEL_STORAGE": ("Tárhely", anchor_positions["ANCHOR_LABEL_STORAGE"], "AIO_STORAGE_MOON", label_material),
        "AIO_LABEL_AGENTS": ("Ügynökök", anchor_positions["ANCHOR_LABEL_AGENTS"], "AIO_COMPONENT_AGENTS", label_material),
        "AIO_LABEL_AI_PROVIDERS": ("MI-szolgáltatók", anchor_positions["ANCHOR_LABEL_AI_PROVIDERS"], "AIO_COMPONENT_AI_PROVIDERS", label_material),
        "AIO_LABEL_SKILLS": ("Képességek", anchor_positions["ANCHOR_LABEL_SKILLS"], "AIO_COMPONENT_SKILLS_ISS", label_material),
        "AIO_LABEL_PLATFORM": ("Rendszerkörnyezet", anchor_positions["ANCHOR_LABEL_PLATFORM"], "AIO_COMPONENT_PLATFORM", label_material),
        "AIO_LABEL_DEVICES": ("Eszközök", anchor_positions["ANCHOR_LABEL_DEVICES"], "AIO_COMPONENT_DEVICES", label_material),
        "AIO_LABEL_AUTOMATION": ("Automatizálás", anchor_positions["ANCHOR_LABEL_AUTOMATION"], "AIO_COMPONENT_AUTOMATION", label_material),
        "AIO_LABEL_CONNECTIONS": ("Kapcsolatok", anchor_positions["ANCHOR_LABEL_CONNECTIONS"], "AIO_COMPONENT_CONNECTIONS", label_material),
        "AIO_LABEL_DISCOVERY": ("Discovery", anchor_positions["ANCHOR_LABEL_DISCOVERY"], "AIO_SHUTTLE_DISCOVERY", label_material),
        "AIO_LABEL_ATLANTIS": ("Atlantis", anchor_positions["ANCHOR_LABEL_ATLANTIS"], "AIO_SHUTTLE_ATLANTIS", label_material),
    }
    for identifier, (text, position, linked_object, material) in calibration_labels.items():
        add_calibration_label(identifier, text, position, linked_object, anchors, material)

    camera_data = bpy.data.cameras.new("AIO_CAMERA_MAIN")
    camera = bpy.data.objects.new("AIO_CAMERA_MAIN", camera_data)
    cameras.objects.link(camera)
    camera.location = (0, -25, 0)
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = 22.5
    # Stabil képernyőtengelyek: X = vízszintes, Z = függőleges. Az általános
    # look_at itt degenerált lenne, mert a nézeti irány párhuzamos az Y up
    # tengellyel, ami minden újraépítésnél eltérő kamera-rollt okozhatna.
    camera.rotation_euler = (math.radians(90), 0, 0)
    scene.camera = camera

    key_data = bpy.data.lights.new("AIO_KEY", "AREA")
    key_data.energy = 1150
    key_data.shape = "DISK"
    key_data.size = 9
    key = bpy.data.objects.new("AIO_KEY", key_data)
    lights.objects.link(key)
    key.location = (-5, -8, 8)
    look_at(key)

    fill_data = bpy.data.lights.new("AIO_FILL", "AREA")
    fill_data.energy = 620
    fill_data.color = (0.05, 0.45, 1.0)
    fill_data.size = 8
    fill = bpy.data.objects.new("AIO_FILL", fill_data)
    lights.objects.link(fill)
    fill.location = (6, -5, 2)
    look_at(fill)

    movable_identifiers = (
        "AIO_STORAGE_MOON",
        "AIO_COMPONENT_AGENTS",
        "AIO_COMPONENT_AI_PROVIDERS",
        "AIO_COMPONENT_SKILLS_ISS",
        "AIO_COMPONENT_PLATFORM",
        "AIO_COMPONENT_DEVICES",
        "AIO_COMPONENT_AUTOMATION",
        "AIO_COMPONENT_CONNECTIONS",
        "AIO_SHUTTLE_DISCOVERY",
        "AIO_SHUTTLE_ATLANTIS",
    )
    configure_calibration_workspace(scene, movable_identifiers)
    calibration_names = {
        "AIO_STORAGE_MOON": "01 | Tárhely",
        "AIO_COMPONENT_AGENTS": "02 | Ügynökök",
        "AIO_COMPONENT_AI_PROVIDERS": "03 | MI-szolgáltatók",
        "AIO_COMPONENT_SKILLS_ISS": "04 | Képességek (ISS)",
        "AIO_COMPONENT_PLATFORM": "05 | Rendszerkörnyezet",
        "AIO_COMPONENT_DEVICES": "06 | Eszközök",
        "AIO_COMPONENT_AUTOMATION": "07 | Automatizálás",
        "AIO_COMPONENT_CONNECTIONS": "08 | Kapcsolatok",
        "AIO_SHUTTLE_DISCOVERY": "09 | Discovery",
        "AIO_SHUTTLE_ATLANTIS": "10 | Atlantis",
    }
    for identifier, display_name in calibration_names.items():
        obj = bpy.data.objects.get(identifier)
        if obj is not None:
            obj["technical_id"] = identifier
            obj.name = display_name
    initial_object = bpy.data.objects.get("AIO_COMPONENT_AGENTS")
    if initial_object is None:
        initial_object = bpy.data.objects.get("02 | Ügynökök")
    if initial_object is not None:
        bpy.context.view_layer.objects.active = initial_object
        initial_object.select_set(True)
    # Ha interaktív Blenderből építjük, a futtató szerkesztőt azonnal a
    # rögzített Dashboard-kamerára állítjuk.
    if bpy.context.screen is not None:
        for area in bpy.context.screen.areas:
            if area.type in {"CONSOLE", "VIEW_3D"}:
                area.type = "VIEW_3D"
                space = area.spaces.active
                space.region_3d.view_perspective = "CAMERA"
                space.region_3d.view_camera_zoom = 18
                space.shading.type = "RENDERED"
                space.overlay.show_relationship_lines = False
                space.overlay.show_floor = False
                space.overlay.show_axis_x = False
                space.overlay.show_axis_y = False
                space.overlay.show_axis_z = False
            elif area.type == "PROPERTIES":
                area.type = "OUTLINER"
                area.spaces.active.display_mode = "VIEW_LAYER"
    bpy.ops.wm.save_as_mainfile(filepath=str(MASTER))


if __name__ == "__main__":
    main()
