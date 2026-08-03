import bpy
from mathutils import Vector


MARGIN = 1.12
INCLUDED_COLLECTION_PREFIXES = ("30_", "40_", "50_", "70_")
EXCLUDED_NAME_PREFIXES = ("AIO_ORBIT", "AIO_SPATIAL")


scene = bpy.context.scene
camera = scene.camera or bpy.data.objects.get("AIO_CAMERA")
if camera is None or camera.type != "CAMERA":
    raise RuntimeError("Az aktív ortografikus kamera nem található.")
if camera.data.type != "ORTHO":
    raise RuntimeError("A kamera nem ortografikus típusú.")


included_collections = {
    collection
    for collection in bpy.data.collections
    if collection.name.startswith(INCLUDED_COLLECTION_PREFIXES)
}


def belongs_to_included_collection(obj):
    current = obj
    while current is not None:
        if any(collection in included_collections for collection in current.users_collection):
            return True
        current = current.parent
    return False


def is_render_subject(obj):
    if obj.type in {"CAMERA", "LIGHT"}:
        return False
    if obj.hide_render or obj.hide_viewport:
        return False
    if obj.name.startswith(EXCLUDED_NAME_PREFIXES):
        return False
    # Az importált GLB-modellek Empty-, Collection Instance- és egyéb köztes
    # gyökereket is használnak. Minden látható objektumtípust mérünk; csak a
    # kamera, fények és a külön kezelt pályagörbék maradnak ki.
    return True


subjects = [obj for obj in scene.objects if is_render_subject(obj)]
if not subjects:
    raise RuntimeError("Nem található kameraillesztéshez használható jelenetelem.")


camera_inverse = camera.matrix_world.inverted()
points = []
for obj in subjects:
    if obj.type == "EMPTY":
        points.append(camera_inverse @ obj.matrix_world.translation)
    elif obj.bound_box:
        points.extend(
            camera_inverse @ (obj.matrix_world @ Vector(corner))
            for corner in obj.bound_box
        )
    else:
        points.append(camera_inverse @ obj.matrix_world.translation)


minimum_x = min(point.x for point in points)
maximum_x = max(point.x for point in points)
minimum_y = min(point.y for point in points)
maximum_y = max(point.y for point in points)

center_x = (minimum_x + maximum_x) * 0.5
center_y = (minimum_y + maximum_y) * 0.5
width = maximum_x - minimum_x
height = maximum_y - minimum_y

resolution_x = scene.render.resolution_x * scene.render.resolution_percentage / 100.0
resolution_y = scene.render.resolution_y * scene.render.resolution_percentage / 100.0
pixel_aspect = scene.render.pixel_aspect_x / scene.render.pixel_aspect_y
aspect_ratio = (resolution_x * pixel_aspect) / resolution_y

# A kamerát csak a saját képsíkjában mozgatjuk. A távolsága, forgása és az
# összes jelenetobjektum transzformációja változatlan marad.
local_offset = Vector((center_x, center_y, 0.0))
world_offset = camera.matrix_world.to_quaternion() @ local_offset
camera.location += world_offset

camera.data.ortho_scale = max(height, width / aspect_ratio) * MARGIN
camera.data.lens = camera.data.lens

scene["aio_camera_fit_subject_count"] = len(subjects)
scene["aio_camera_fit_margin"] = MARGIN
scene["aio_camera_fit_ortho_scale"] = camera.data.ortho_scale

bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)

for area in bpy.context.screen.areas:
    if area.type == "CONSOLE":
        area.type = "VIEW_3D"
        region_3d = area.spaces.active.region_3d
        region_3d.view_perspective = "CAMERA"
        area.spaces.active.shading.type = "RENDERED"
        break

print(
    "AIO_CAMERA_FIT_OK",
    f"subjects={len(subjects)}",
    f"ortho_scale={camera.data.ortho_scale:.4f}",
)
