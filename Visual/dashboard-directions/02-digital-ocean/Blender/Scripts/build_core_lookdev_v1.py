"""Build the isolated Digital Ocean Core look-development gate v1."""

import bpy
import math
import os
import random
from mathutils import Vector


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MASTER = os.path.join(ROOT, "Masters", "digital-ocean-core-lookdev-v1.blend")
RENDER = os.path.join(ROOT, "DraftRenders", "digital-ocean-core-lookdev-v1.png")
SEED = 20260810
random.seed(SEED)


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


def node_material(name, base, roughness=.35, metallic=.0, emission=None,
                  strength=0.0, alpha=1.0, transmission=0.0):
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
        bsdf.inputs["Emission Strength"].default_value = strength
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
        mat.surface_render_method = "DITHERED"
    return mat


def core_shell_material():
    mat = bpy.data.materials.new("MAT_CORE_TRANSLUCENT_SHELL")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tex = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.noise_dimensions = "4D"
    noise.inputs["Scale"].default_value = 3.4
    noise.inputs["Detail"].default_value = 6.0
    noise.inputs["Roughness"].default_value = .58
    noise.inputs["Distortion"].default_value = .32
    micro = nt.nodes.new("ShaderNodeTexNoise")
    micro.inputs["Scale"].default_value = 28.0
    micro.inputs["Detail"].default_value = 3.0
    micro.inputs["Roughness"].default_value = .48
    fresnel = nt.nodes.new("ShaderNodeLayerWeight")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = rgba("020a0d")
    ramp.color_ramp.elements[0].position = .22
    ramp.color_ramp.elements[1].color = rgba("176b72")
    ramp.color_ramp.elements[1].position = .92
    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = .36
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = .16
    bump.inputs["Distance"].default_value = .055
    bsdf.inputs["Roughness"].default_value = .29
    bsdf.inputs["Metallic"].default_value = .04
    bsdf.inputs["Alpha"].default_value = .56
    if "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = .24
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = .22
        bsdf.inputs["Coat Roughness"].default_value = .18
    bsdf.inputs["Emission Color"].default_value = rgba("0a4c55")
    bsdf.inputs["Emission Strength"].default_value = .18
    mat.surface_render_method = "DITHERED"
    nt.links.new(tex.outputs["Generated"], noise.inputs["Vector"])
    nt.links.new(tex.outputs["Generated"], micro.inputs["Vector"])
    nt.links.new(fresnel.outputs["Facing"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], mix.inputs[1])
    nt.links.new(noise.outputs["Fac"], mix.inputs[2])
    nt.links.new(mix.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(micro.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def ocean_material():
    mat = bpy.data.materials.new("MAT_LOOKDEV_OCEAN")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tex = nt.nodes.new("ShaderNodeTexCoord")
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = "BANDS"
    wave.bands_direction = "X"
    wave.inputs["Scale"].default_value = .72
    wave.inputs["Distortion"].default_value = 4.1
    wave.inputs["Detail Scale"].default_value = 2.0
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 7.0
    noise.inputs["Detail"].default_value = 5.0
    noise.inputs["Roughness"].default_value = .58
    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = .32
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = .12
    bump.inputs["Distance"].default_value = .07
    layer = nt.nodes.new("ShaderNodeLayerWeight")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = rgba("010407")
    ramp.color_ramp.elements[0].position = .12
    ramp.color_ramp.elements[1].color = rgba("06313b")
    ramp.color_ramp.elements[1].position = .96
    bsdf.inputs["Roughness"].default_value = .32
    bsdf.inputs["Metallic"].default_value = .12
    bsdf.inputs["Emission Color"].default_value = rgba("05252e")
    bsdf.inputs["Emission Strength"].default_value = .07
    nt.links.new(tex.outputs["Generated"], wave.inputs["Vector"])
    nt.links.new(tex.outputs["Generated"], noise.inputs["Vector"])
    nt.links.new(wave.outputs["Color"], mix.inputs[1])
    nt.links.new(noise.outputs["Fac"], mix.inputs[2])
    nt.links.new(mix.outputs["Color"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(layer.outputs["Facing"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_ocean(material):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=180, y_subdivisions=120,
                                    size=28, location=(0, 0, -.10))
    ocean = bpy.context.object
    ocean.name = "LOOKDEV_OCEAN"
    for vertex in ocean.data.vertices:
        x, y = vertex.co.x, vertex.co.y
        vertex.co.z += (.035 * math.sin(x * .78 + math.sin(y * .34))
                        + .018 * math.sin(y * 1.42 + x * .31)
                        + .009 * math.sin((x + y) * 3.1))
    ocean.data.materials.append(material)
    return ocean


def profile(angle, level=0.0):
    return (1.0 + .105 * math.sin(3 * angle + .4)
            + .052 * math.sin(5 * angle - 1.1)
            + .025 * math.sin(8 * angle + .7)
            + .010 * math.sin(11 * angle + level * .37))


def make_core_shell(material):
    rings = 34
    segments = 192
    verts = []
    faces = []
    for j in range(rings):
        t = j / (rings - 1)
        radius = 4.35 * (1.0 - .79 * (t ** 1.42))
        height = -.025 + 2.25 * (math.sin(t * math.pi / 2) ** 1.62)
        for i in range(segments):
            a = math.tau * i / segments
            radial = radius * profile(a, t)
            x = radial * math.cos(a) + .11 * math.sin(2 * a) * (1-t)
            y = radial * .68 * math.sin(a) + .07 * math.cos(3 * a) * (1-t)
            z = height + .025 * math.sin(6*a + 1.8*t) * (1-t)
            verts.append((x, y, z))
    for j in range(rings - 1):
        for i in range(segments):
            n = (i + 1) % segments
            a = j * segments + i
            b = j * segments + n
            c = (j + 1) * segments + n
            d = (j + 1) * segments + i
            faces.append((a, b, c, d))
    mesh = bpy.data.meshes.new("MESH_CORE_SHELL")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("CORE_TRANSLUCENT_SHELL", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(material)
    for poly in mesh.polygons:
        poly.use_smooth = True
    solid = obj.modifiers.new("Subtle shell thickness", "SOLIDIFY")
    solid.thickness = .045
    bevel = obj.modifiers.new("Soft organic edge", "BEVEL")
    bevel.width = .025
    bevel.segments = 3
    return obj


def add_closed_curve(name, points, material, depth):
    curve = bpy.data.curves.new(name + "_CURVE", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = depth
    curve.bevel_resolution = 3
    spline = curve.splines.new("NURBS")
    spline.points.add(len(points))
    for idx, p in enumerate(points + [points[0]]):
        spline.points[idx].co = (*p, 1)
    spline.order_u = 3
    spline.use_cyclic_u = True
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(material)
    return obj


def make_contours(material_main, material_minor):
    count = 23
    for idx in range(count):
        t = idx / (count - 1)
        radius = 4.37 * (1.0 - .79 * (t ** 1.42))
        height = .005 + 2.25 * (math.sin(t * math.pi / 2) ** 1.62)
        pts = []
        for i in range(160):
            a = math.tau * i / 160
            radial = radius * profile(a, t)
            pts.append((radial * math.cos(a) + .11 * math.sin(2*a)*(1-t),
                        radial * .68 * math.sin(a) + .07 * math.cos(3*a)*(1-t),
                        height + .035))
        major = idx % 4 == 0 or idx == count - 1
        add_closed_curve("CORE_CONTOUR_%02d" % idx, pts,
                         material_main if major else material_minor,
                         .012 if major else .0055)


def add_hotspot(name, location, scale, material):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=1,
                                         location=location)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(material)
    displace = obj.modifiers.new("Irregular inner light", "DISPLACE")
    tex = bpy.data.textures.new(name + "_NOISE", type="CLOUDS")
    tex.noise_scale = .42
    tex.noise_depth = 2
    displace.texture = tex
    displace.strength = .22
    return obj


def make_internal_light():
    deep = node_material("MAT_CORE_DEEP_AMBER", "5a2608", .48,
                         emission="e78b2f", strength=3.0, alpha=.48)
    champagne = node_material("MAT_CORE_CHAMPAGNE", "8a5a24", .38,
                              emission="ffd391", strength=5.2, alpha=.60)
    glow = node_material("MAT_CORE_GLOW_VOLUME", "3c1605", .60,
                         emission="d66b18", strength=1.7, alpha=.30)
    add_hotspot("CORE_INNER_MASS", (0, 0, .74), (2.55, 1.55, .78), glow)
    spots = [
        ((-.92, -.12, .70), (.72, .50, .38), deep),
        ((.62, .22, .94), (.58, .42, .54), champagne),
        ((1.34, -.24, .49), (.42, .32, .28), deep),
        ((-.18, .54, 1.28), (.46, .31, .43), champagne),
        ((-.38, -.58, .43), (.54, .34, .26), deep),
    ]
    for idx, (loc, scale, mat) in enumerate(spots):
        add_hotspot("CORE_HOTSPOT_%02d" % idx, loc, scale, mat)


def add_lights():
    world = bpy.context.scene.world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = rgba("000307")
    bg.inputs["Strength"].default_value = .05
    settings = [
        ("KEY_CHAMPAGNE", "ffd28c", 900, (1.0, -2.8, 6.6), 5.0),
        ("RIM_CYAN", "36d6df", 720, (-5.5, 1.0, 4.1), 4.0),
        ("SOFT_TEAL", "0f7680", 430, (5.2, 3.8, 3.0), 3.5),
    ]
    for name, color, energy, loc, size in settings:
        data = bpy.data.lights.new(name, "AREA")
        data.color = rgba(color)[:3]
        data.energy = energy
        data.shape = "DISK"
        data.size = size
        obj = bpy.data.objects.new(name, data)
        bpy.context.collection.objects.link(obj)
        obj.location = loc
        direction = Vector((0, 0, .6)) - obj.location
        obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def add_camera():
    data = bpy.data.cameras.new("CAM_CORE_LOOKDEV")
    cam = bpy.data.objects.new("CAM_CORE_LOOKDEV", data)
    bpy.context.collection.objects.link(cam)
    cam.location = (0, -11.6, 7.6)
    target = Vector((0, 0, .58))
    cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
    data.lens = 54
    bpy.context.scene.camera = cam


def setup_render():
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 900
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.film_transparent = False
    scene.render.filepath = RENDER
    scene.render.image_settings.color_depth = "8"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.render.resolution_percentage = 100

    # Blender 5.2's compositor API is intentionally not used in this gate.
    # The material must remain readable without post-process glow.


def main():
    clean_scene()
    setup_render()
    ocean = make_ocean(ocean_material())
    ocean["aio_role"] = "lookdev_environment"
    shell = make_core_shell(core_shell_material())
    shell["aio_role"] = "core_lookdev_subject"
    contour_main = node_material("MAT_CONTOUR_MAIN", "8b7551", .38,
                                 emission="ffd493", strength=1.65, alpha=.70)
    contour_minor = node_material("MAT_CONTOUR_MINOR", "35565a", .42,
                                  emission="8bc6c5", strength=.46, alpha=.42)
    make_contours(contour_main, contour_minor)
    make_internal_light()
    add_lights()
    add_camera()
    os.makedirs(os.path.dirname(MASTER), exist_ok=True)
    os.makedirs(os.path.dirname(RENDER), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
