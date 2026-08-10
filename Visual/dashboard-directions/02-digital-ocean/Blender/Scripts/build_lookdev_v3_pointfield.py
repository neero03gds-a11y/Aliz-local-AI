"""Build the minimal Digital Ocean Lookdev v3 Geometry Nodes point-field gate."""

import bpy
import math
import os
from mathutils import Vector


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MASTER = os.path.join(ROOT, "Masters", "digital-ocean-lookdev-v3-pointfield-iteration3.blend")
RENDER = os.path.join(ROOT, "DraftRenders", "digital-ocean-lookdev-v3-pointfield-iteration3.png")
RES = 400
XMIN, XMAX = -9.0, 9.0
YMIN, YMAX = -6.0, 6.0


def rgba(value, alpha=1.0):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (alpha,)


def clean_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)


def material(name, base, emission, strength, roughness=.45, alpha=1.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.diffuse_color = rgba(base, alpha)
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = rgba(base)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Emission Color"].default_value = rgba(emission)
    bsdf.inputs["Emission Strength"].default_value = strength
    if alpha < 1:
        bsdf.inputs["Alpha"].default_value = alpha
        mat.surface_render_method = "DITHERED"
    return mat


def hash2(x, y):
    return (math.sin(x * 127.1 + y * 311.7) * 43758.5453) % 1.0


def island_field(x, y, cx, cy, sx, sy, height, phase):
    # v1-inspired irregular terraces: a continuous base profile is blended
    # with variable-height steps, avoiding both a smooth dome and hard walls.
    wx = x + .16 * math.sin(y * .73 + phase) + .06 * math.sin(x * 1.31)
    wy = y + .13 * math.sin(x * .61 - phase) + .05 * math.cos(y * 1.17)
    dx, dy = (wx-cx)/sx, (wy-cy)/sy
    angle = math.atan2(dy, dx)
    organic = (1 + .14*math.sin(3*angle+phase)
               + .065*math.sin(5*angle-phase*.7)
               + .035*math.sin(9*angle+phase*1.3))
    radial = math.sqrt(dx*dx + dy*dy) / max(.72, organic)
    t = max(0.0, 1.0-radial)
    if t <= 0:
        return 0.0
    smooth = height * (t ** .72)
    unit = .105 * (1 + .20*math.sin(angle*4+phase))
    stepped = math.floor(smooth/unit) * unit
    return smooth*.62 + stepped*.38


def field_height(x, y):
    wave = (.022*math.sin(x*.82 + math.sin(y*.33))
            + .012*math.sin(y*1.47+x*.21))
    core = island_field(x, y, 0, -.35, 2.8, 1.85, 2.25, .35)
    left = island_field(x, y, -4.55, 2.30, 1.65, 1.05, 1.18, 1.1)
    right = island_field(x, y, 4.65, 2.05, 1.55, 1.0, 1.26, 2.3) * 1.035
    return wave + core + left + right, core, left, right


def contour_band(height, interval, every=3):
    if height <= interval:
        return False
    scaled = height / interval
    level = int(scaled)
    fraction = scaled-level
    return level % every == 0 and (fraction < .11 or fraction > .89)


def point_mesh(name, predicate=None, step=1, z_offset=0.0, sparse_water=False):
    verts = []
    spacing = min((XMAX-XMIN)/(RES-1), (YMAX-YMIN)/(RES-1))
    for j in range(0, RES, step):
        y0 = YMIN + (YMAX-YMIN)*j/(RES-1)
        for i in range(0, RES, step):
            x0 = XMIN + (XMAX-XMIN)*i/(RES-1)
            jitter = spacing * .30
            x = x0 + (hash2(i+.17, j+.31)-.5)*2*jitter
            y = y0 + (hash2(i+7.41, j+3.73)-.5)*2*jitter
            z, core, left, right = field_height(x, y)
            if sparse_water:
                island = max(core,left,right)
                camera_fade = .12 + .18*(1-(y-YMIN)/(YMAX-YMIN))
                shore = min(1.0, max(0.0, island/.18))
                keep_probability = camera_fade + .68*(shore**1.25)
                if hash2(i+19,j+23) > min(.96,keep_probability):
                    continue
            if predicate is None or predicate(core, left, right, x, y):
                verts.append((x, y, z + z_offset))
    mesh = bpy.data.meshes.new("MESH_"+name)
    mesh.from_pydata(verts, [], [])
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def geometry_nodes_points(obj, mat, radius, name):
    mod = obj.modifiers.new(name, "NODES")
    ng = bpy.data.node_groups.new(name+"_TREE", "GeometryNodeTree")
    mod.node_group = ng
    ng.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    nodes, links = ng.nodes, ng.links
    inp = nodes.new("NodeGroupInput")
    out = nodes.new("NodeGroupOutput")
    to_points = nodes.new("GeometryNodeMeshToPoints")
    to_points.mode = "VERTICES"
    to_points.inputs["Radius"].default_value = radius
    ico = nodes.new("GeometryNodeMeshIcoSphere")
    ico.inputs["Radius"].default_value = radius
    ico.inputs["Subdivisions"].default_value = 1
    set_mat = nodes.new("GeometryNodeSetMaterial")
    set_mat.inputs["Material"].default_value = mat
    inst = nodes.new("GeometryNodeInstanceOnPoints")
    random_scale = nodes.new("FunctionNodeRandomValue")
    random_scale.data_type = "FLOAT_VECTOR"
    random_scale.inputs["Min"].default_value = (.72, .72, .72)
    random_scale.inputs["Max"].default_value = (1.22, 1.22, 1.22)
    links.new(inp.outputs["Geometry"], to_points.inputs["Mesh"])
    links.new(ico.outputs["Mesh"], set_mat.inputs["Geometry"])
    links.new(set_mat.outputs["Geometry"], inst.inputs["Instance"])
    links.new(to_points.outputs["Points"], inst.inputs["Points"])
    links.new(random_scale.outputs["Value"], inst.inputs["Scale"])
    links.new(inst.outputs["Instances"], out.inputs["Geometry"])


def make_water(mat):
    cols, rows = 180, 120
    verts, faces = [], []
    for j in range(rows+1):
        y = YMIN + (YMAX-YMIN)*j/rows
        for i in range(cols+1):
            x = XMIN + (XMAX-XMIN)*i/cols
            z = .035 + .025*math.sin(x*.82+math.sin(y*.33)) + .012*math.sin(y*1.47+x*.21)
            verts.append((x, y, z))
    stride = cols+1
    for j in range(rows):
        for i in range(cols):
            a = j*stride+i
            faces.append((a,a+1,a+stride+1,a+stride))
    mesh = bpy.data.meshes.new("MESH_WATER")
    mesh.from_pydata(verts, [], faces); mesh.update()
    obj = bpy.data.objects.new("DARK_WATER_SURFACE", mesh)
    bpy.context.collection.objects.link(obj); obj.data.materials.append(mat)
    return obj


def make_floor(mat):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=120, y_subdivisions=80, size=18, location=(0,0,-1.18))
    obj=bpy.context.object; obj.name="ABYSS_FLOOR"; obj.scale.y=.67; obj.data.materials.append(mat)
    return obj


def curve_path(name, points, mat, depth=.012):
    curve=bpy.data.curves.new(name+"_CURVE","CURVE"); curve.dimensions="3D"; curve.bevel_depth=depth; curve.bevel_resolution=3
    spline=curve.splines.new("BEZIER"); spline.bezier_points.add(len(points)-1)
    for bp,p in zip(spline.bezier_points,points):
        bp.co=p; bp.handle_left_type="AUTO"; bp.handle_right_type="AUTO"
    obj=bpy.data.objects.new(name,curve); bpy.context.collection.objects.link(obj); obj.data.materials.append(mat)
    return obj


def add_impulse(mat):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=.10, location=(-4.3,2.1,-.92))
    obj=bpy.context.object; obj.name="DATA_IMPULSE"; obj.data.materials.append(mat)
    path=[(-4.3,2.1,-.92),(-3.1,1.3,-.98),(-1.8,.3,-.96),(-.3,-.2,-.88)]
    obj.location=path[0]; obj.keyframe_insert("location",frame=1)
    obj.location=path[1]; obj.keyframe_insert("location",frame=36)
    obj.location=path[2]; obj.keyframe_insert("location",frame=72)
    obj.location=path[3]; obj.keyframe_insert("location",frame=110)


def add_camera():
    data=bpy.data.cameras.new("CAM_LOOKDEV_V3"); cam=bpy.data.objects.new("CAM_LOOKDEV_V3",data); bpy.context.collection.objects.link(cam)
    cam.location=(0,-13.8,9.4); target=Vector((0,.15,.25)); cam.rotation_euler=(target-cam.location).to_track_quat("-Z","Y").to_euler(); data.lens=52
    bpy.context.scene.camera=cam


def setup():
    scene=bpy.context.scene; scene.render.engine="BLENDER_EEVEE"; scene.render.resolution_x=1600; scene.render.resolution_y=900; scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="PNG"; scene.render.filepath=RENDER; scene.view_settings.view_transform="AgX"; scene.view_settings.look="AgX - Medium High Contrast"
    scene.frame_start=1; scene.frame_end=110; scene.frame_set(1)
    scene.world.use_nodes=True; bg=scene.world.node_tree.nodes.get("Background"); bg.inputs["Color"].default_value=rgba("000307"); bg.inputs["Strength"].default_value=.035


def main():
    clean_scene(); setup()
    mat_points=material("MAT_POINTFIELD_DEEP","000509","0a5360",.135,.58)
    mat_gold=material("MAT_CORE_POINTS","160d04","d99442",.92,.5)
    mat_green=material("MAT_DOMAIN_POINTS","03100e","278f82",.40,.54)
    mat_hover=material("MAT_HOVER_POINTS","051713","53b9a7",.68,.5)
    mat_water=material("MAT_DARK_WATER","000509","05232c",.075,.24,.58)
    mat_floor=material("MAT_ABYSS","000103","010910",.012,.72)
    mat_route=material("MAT_DATA_ROUTE","01090c","17616d",.24,.55,.40)
    mat_impulse=material("MAT_DATA_IMPULSE","281808","c98a45",1.35,.38)

    base=point_mesh("COMMON_400X400_POINTFIELD", sparse_water=True)
    geometry_nodes_points(base,mat_points,.0034,"GN_COMMON_POINTFIELD")
    core=point_mesh("CORE_GOLD_OVERLAY",lambda c,l,r,x,y:c>.16 and ((contour_band(c,.105,3) and hash2(x*13,y*17)<.62) or hash2(x*31,y*37)<.045),step=1,z_offset=.010)
    geometry_nodes_points(core,mat_gold,.0058,"GN_CORE_OVERLAY")
    domains=point_mesh("DOMAIN_CYAN_OVERLAY",lambda c,l,r,x,y:max(l,r)>.11 and ((contour_band(max(l,r),.085,3) and hash2(x*11,y*19)<.54) or hash2(x*41,y*43)<.035),step=1,z_offset=.010)
    geometry_nodes_points(domains,mat_green,.0052,"GN_DOMAIN_OVERLAY")
    hover=point_mesh("HOVER_RIGHT_DOMAIN",lambda c,l,r,x,y:r>.27 and hash2(x*23,y*29)<.16,step=1,z_offset=.020)
    geometry_nodes_points(hover,mat_hover,.0066,"GN_HOVER_OVERLAY")
    make_floor(mat_floor); make_water(mat_water)
    curve_path("ROUTE_LEFT_TO_CORE",[(-4.55,2.3,-.96),(-3.2,1.25,-1.02),(-1.8,.35,-.98),(0,-.35,-.90)],mat_route)
    curve_path("ROUTE_CORE_TO_RIGHT",[(0,-.35,-.90),(1.8,.15,-.98),(3.2,1.0,-1.02),(4.65,2.05,-.94)],mat_route)
    add_impulse(mat_impulse); add_camera()
    os.makedirs(os.path.dirname(MASTER),exist_ok=True); os.makedirs(os.path.dirname(RENDER),exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=MASTER); bpy.ops.render.render(write_still=True)


if __name__=="__main__": main()
