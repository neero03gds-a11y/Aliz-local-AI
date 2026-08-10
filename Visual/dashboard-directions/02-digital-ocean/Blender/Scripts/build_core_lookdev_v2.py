"""Build a camera-faithful 2.5D Core reconstruction from the accepted target."""

import bpy
import os


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ASSET = os.path.join(ROOT, "Assets", "LookdevV2", "core_reference_crop.png")
DEPTH = os.path.join(ROOT, "Assets", "LookdevV2", "core_depth_mask.png")
MASTER = os.path.join(ROOT, "Masters", "digital-ocean-core-lookdev-v2.blend")
RENDER = os.path.join(ROOT, "DraftRenders", "digital-ocean-core-lookdev-v2.png")


def clean_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)


def make_heightfield():
    color = bpy.data.images.load(ASSET, check_existing=False)
    depth = bpy.data.images.load(DEPTH, check_existing=False)
    cols, rows = 300, 200
    width, height = 7.48, 5.0
    pixels = list(depth.pixels)
    dw, dh = depth.size
    verts, uvs, faces = [], [], []
    for y in range(rows + 1):
        v = y / rows
        py = min(dh - 1, int(v * (dh - 1)))
        for x in range(cols + 1):
            u = x / cols
            px = min(dw - 1, int(u * (dw - 1)))
            luminance = pixels[(py * dw + px) * 4]
            z = .05 + .62 * (luminance ** 1.55)
            verts.append(((u - .5) * width, (v - .5) * height, z))
            uvs.append((u, v))
    stride = cols + 1
    for y in range(rows):
        for x in range(cols):
            a = y * stride + x
            faces.append((a, a + 1, a + stride + 1, a + stride))
    mesh = bpy.data.meshes.new("MESH_CORE_REFERENCE_HEIGHTFIELD")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    uv_layer = mesh.uv_layers.new(name="REFERENCE_UV")
    for polygon in mesh.polygons:
        for loop_index in polygon.loop_indices:
            uv_layer.data[loop_index].uv = uvs[mesh.loops[loop_index].vertex_index]
        polygon.use_smooth = True
    obj = bpy.data.objects.new("CORE_REFERENCE_HEIGHTFIELD", mesh)
    bpy.context.collection.objects.link(obj)

    mat = bpy.data.materials.new("MAT_CORE_REFERENCE_EXACT")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    emission = nt.nodes.new("ShaderNodeEmission")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = color
    tex.interpolation = "Linear"
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "REFERENCE_UV"
    emission.inputs["Strength"].default_value = 1.0
    nt.links.new(uv.outputs["UV"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], emission.inputs["Color"])
    nt.links.new(emission.outputs["Emission"], out.inputs["Surface"])
    obj.data.materials.append(mat)
    obj["aio_method"] = "camera_faithful_2_5d_reference_reconstruction"
    return obj


def add_camera():
    data = bpy.data.cameras.new("CAM_CORE_REFERENCE")
    data.type = "ORTHO"
    data.ortho_scale = 5.0
    cam = bpy.data.objects.new("CAM_CORE_REFERENCE", data)
    bpy.context.collection.objects.link(cam)
    cam.location = (0, 0, 10)
    cam.rotation_euler = (0, 0, 0)
    # Camera looks along local -Z with zero rotation.
    bpy.context.scene.camera = cam


def setup_render():
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 1496
    scene.render.resolution_y = 1000
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.filepath = RENDER
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0
    scene.view_settings.gamma = 1
    scene.world.color = (0, 0, 0)


def main():
    clean_scene()
    setup_render()
    make_heightfield()
    add_camera()
    os.makedirs(os.path.dirname(MASTER), exist_ok=True)
    os.makedirs(os.path.dirname(RENDER), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=MASTER)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
