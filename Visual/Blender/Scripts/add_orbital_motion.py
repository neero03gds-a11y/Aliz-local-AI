import bpy
from math import pi
from mathutils import Matrix, Quaternion, Vector


SCENE = bpy.context.scene
SCENE.render.fps = 24
SCENE.frame_start = 1
# A driverek matematikailag korlátlan ideig futnak. A Blender előnézeti
# idővonalát a támogatott felső tartomány közelébe tesszük, így használat
# közben nincs visszacsévélési pont és abból eredő megtorpanás.
SCENE.frame_end = 1_048_000
SCENE.sync_mode = "FRAME_DROP"
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"


def semantic_object(identifier):
    for obj in SCENE.objects:
        if obj.get("semantic_id") == identifier:
            return obj
    return bpy.data.objects.get(identifier)


def visual_body(anchor):
    """A stabil szemantikai horgony alatt lévő tényleges 3D modellgyökér."""
    if anchor is None:
        return None
    if anchor.type == "EMPTY" and anchor.children:
        return anchor.children[0]
    return anchor


def geometry_center_pivot(body, name):
    """Forgáspont a teljes látható modell geometriai közepén, elmozdítás nélkül."""
    if body is None:
        return None

    mesh_objects = [
        obj for obj in [body, *body.children_recursive] if obj.type == "MESH"
    ]
    if not mesh_objects:
        return body

    world_points = [
        obj.matrix_world @ Vector(corner)
        for obj in mesh_objects
        for corner in obj.bound_box
    ]
    minimum = Vector((min(p[i] for p in world_points) for i in range(3)))
    maximum = Vector((max(p[i] for p in world_points) for i in range(3)))
    center_world = (minimum + maximum) * 0.5

    pivot = bpy.data.objects.new(name, None)
    SCENE.collection.objects.link(pivot)
    pivot.empty_display_type = "PLAIN_AXES"
    pivot.empty_display_size = 0.25
    pivot.parent = body
    pivot.matrix_world = Matrix.LocRotScale(
        center_world,
        body.matrix_world.to_quaternion(),
        (1.0, 1.0, 1.0),
    )

    # Csak a modell vizuális ágait tesszük a középponti pivot alá.
    # A szemantikai horgony és a címke nem változik.
    for child in [obj for obj in list(body.children) if obj is not pivot]:
        world_matrix = child.matrix_world.copy()
        child.parent = pivot
        child.matrix_world = world_matrix

    pivot["animation_pivot_role"] = "GEOMETRY_CENTER"
    pivot["source_model_root"] = body.name
    return pivot


def clear_old_pivots():
    for pivot in [obj for obj in list(SCENE.objects) if obj.name.startswith("AIO_ANIM_")]:
        for child in list(pivot.children):
            world_matrix = child.matrix_world.copy()
            child.parent = pivot.parent
            child.matrix_world = world_matrix
        bpy.data.objects.remove(pivot, do_unlink=True)


def animate_local_axis_rotation(obj, local_axis, period, direction, role):
    if obj is None:
        return

    # A GLB-ből érkező gyökérobjektumok Euler- és delta-tengelyei nem mindig
    # esnek egybe a modell szemmel látható tengelyeivel. A kiinduló lokális
    # orientációt quaternionként rögzítjük, majd a forgást JOBBRÓL szorozzuk
    # hozzá: base @ spin. Ettől a modell valódi saját tengelye körül fordul,
    # miközben a kalibrált helye és alaphelyzete változatlan marad.
    base_rotation = obj.matrix_basis.to_quaternion().normalized()
    obj.animation_data_clear()
    obj.delta_rotation_euler = (0.0, 0.0, 0.0)
    obj.delta_rotation_quaternion = (1.0, 0.0, 0.0, 0.0)
    obj.rotation_mode = "QUATERNION"
    obj.rotation_quaternion = base_rotation

    obj.delta_rotation_euler = (0.0, 0.0, 0.0)
    obj["animation_role"] = role
    obj["period_frames"] = int(period)
    obj["direction"] = 1 if direction >= 0 else -1
    obj["animation_uses_local_quaternion_rotation"] = True
    obj["calibrated_base_transform_preserved"] = True

    axis = Vector(local_axis).normalized()
    # Nincs kulcsképes interpoláció: a quaternion minden képkockán közvetlenül
    # az időből számolódik. Ettől a szögsebesség valóban állandó és folyamatos.
    bw, bx, by, bz = base_rotation
    ax, ay, az = axis
    theta = f"({float(direction)}*2*pi*(frame-1)/{float(period)})"
    c = f"cos(({theta})/2)"
    s = f"sin(({theta})/2)"
    expressions = (
        f"({bw})*{c}-(({bx})*({ax})+({by})*({ay})+({bz})*({az}))*{s}",
        f"({bx})*{c}+(({bw})*({ax})+({by})*({az})-({bz})*({ay}))*{s}",
        f"({by})*{c}+(({bw})*({ay})+({bz})*({ax})-({bx})*({az}))*{s}",
        f"({bz})*{c}+(({bw})*({az})+({bx})*({ay})-({by})*({ax}))*{s}",
    )
    for index, expression in enumerate(expressions):
        curve = obj.driver_add("rotation_quaternion", index)
        curve.driver.type = "SCRIPTED"
        curve.driver.expression = expression

    obj["animation_is_continuous_driver"] = True


clear_old_pivots()

# Föld: felület, négyszögletes háló és atmoszféra együtt, a saját Z tengelyükön.
for earth_part in (
    bpy.data.objects.get("AIO_EARTH"),
    bpy.data.objects.get("AIO_EARTH_NETWORK_SHELL"),
    bpy.data.objects.get("AIO_EARTH_ATMOSPHERE"),
):
    animate_local_axis_rotation(earth_part, (0, 0, 1), 720, 1.0, "EARTH_SPIN")

# Biztonsági gyűrű: saját síkjának normálisa, a Földdel ellentétes irányban.
animate_local_axis_rotation(
    # A gyűrű geometriája az X–Z síkban fekszik, ezért a normálisa a helyi Y.
    semantic_object("AIO_SECURITY_RING"), (0, 1, 0), 960, -1.0, "SECURITY_RING_PLANE_SPIN"
)

# Hold: lassú saját tengely körüli forgás.
animate_local_axis_rotation(
    semantic_object("AIO_STORAGE_MOON"), (0, 0, 1), 960, 1.0, "MOON_SPIN"
)

# Antennás műholdak: a modellek helyi Z tengelye a tányér/antenna iránya.
# A sebesség és irány eltérő, de determinisztikus: újranyitáskor nem változik.
satellite_motion = {
    # Háromszárnyú típus: az antenna tengelye a modell helyi Z iránya.
    "AIO_COMPONENT_AGENTS": ((0, 0, 1), 720, 1.0),
    "AIO_COMPONENT_DEVICES": ((0, 0, 1), 960, 1.0),
    "AIO_COMPONENT_AUTOMATION": ((0, 0, 1), 720, -1.0),
    # Kétszárnyú típus: a panelek közti test és az antenna tengelye helyi Y.
    "AIO_COMPONENT_AI_PROVIDERS": ((0, 1, 0), 720, -1.0),
    "AIO_COMPONENT_PLATFORM": ((0, 1, 0), 576, -1.0),
    "AIO_COMPONENT_CONNECTIONS": ((0, 1, 0), 960, 1.0),
}
for semantic_id, (axis, period, direction) in satellite_motion.items():
    anchor = semantic_object(semantic_id)
    if anchor is not None:
        anchor.animation_data_clear()
    animate_local_axis_rotation(
        visual_body(anchor),
        axis,
        period,
        direction,
        semantic_id.removeprefix("AIO_COMPONENT_") + "_ANTENNA_SPIN",
    )

# ISS és siklók: helyi X, vagyis hosszanti orr–farok tengely.
longitudinal_motion = {
    # ISS: a napelemszárnyak között futó központi modul/csőváz helyi Z.
    "AIO_COMPONENT_SKILLS_ISS": ((0, 0, 1), 720, 1.0),
    # A Discovery importált modelljében az orr–farok irány a helyi Y.
    "AIO_SHUTTLE_DISCOVERY": ((0, 1, 0), 576, -1.0),
    "AIO_SHUTTLE_ATLANTIS": ((1, 0, 0), 720, 1.0),
}
for semantic_id, (axis, period, direction) in longitudinal_motion.items():
    anchor = semantic_object(semantic_id)
    if anchor is not None:
        anchor.animation_data_clear()
    body = visual_body(anchor)
    if semantic_id == "AIO_COMPONENT_SKILLS_ISS":
        body = geometry_center_pivot(body, "AIO_ANIM_ISS_GEOMETRY_CENTER")
    animate_local_axis_rotation(
        body,
        axis,
        period,
        direction,
        semantic_id.removeprefix("AIO_") + "_LONGITUDINAL_SPIN",
    )

SCENE["aio_motion_profile"] = "orbital-preview-v3-local-quaternion"
SCENE["aio_motion_is_deterministic"] = True
SCENE["aio_calibrated_base_pose_preserved"] = True
SCENE["aio_motion_is_seamless_loop"] = True
SCENE["aio_loop_frames"] = 2880
SCENE["aio_preview_timeline_is_practically_unbounded"] = True

def pin_labels_to_camera_overlay():
    """A címkéket azonos képernyőpozícióban, a kamera előtti síkra rögzíti."""
    camera = SCENE.camera
    if camera is None:
        return

    depsgraph = bpy.context.evaluated_depsgraph_get()
    camera_inverse = camera.matrix_world.inverted()
    overlay_depth = -max(camera.data.clip_start * 10.0, 2.0)

    labels = [obj for obj in SCENE.objects if obj.type == "FONT"]
    evaluated_positions = {
        label.name: label.evaluated_get(depsgraph).matrix_world.translation.copy()
        for label in labels
    }

    for label in labels:
        source_targets = [
            constraint.target.name
            for constraint in label.constraints
            if getattr(constraint, "target", None) is not None
        ]
        camera_position = camera_inverse @ evaluated_positions[label.name]
        camera_position.z = overlay_depth
        world_position = camera.matrix_world @ camera_position

        # A címke képernyőpozícióját a jelenlegi constraint eredménye alapján
        # tartjuk meg, majd megszüntetjük a 3D mélységhez kötő kapcsolatot.
        label.constraints.clear()
        world_matrix = label.matrix_world.copy()
        world_matrix.translation = world_position
        label.matrix_world = world_matrix
        label.show_in_front = True
        label.hide_render = False
        label["dashboard_render_layer"] = "CAMERA_OVERLAY"
        label["overlay_depth"] = float(overlay_depth)
        if source_targets:
            label["semantic_anchor_sources"] = ",".join(source_targets)


# A Blender-master feliratai vizuális overlayek. A Dashboardban ugyanezek
# React/UI screen-space rétegen jelennek majd meg.
pin_labels_to_camera_overlay()
SCENE.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)

for area in bpy.context.screen.areas:
    if area.type == "CONSOLE":
        area.type = "VIEW_3D"
        area.spaces.active.region_3d.view_perspective = "CAMERA"
        area.spaces.active.shading.type = "RENDERED"
        break

print("AIO_ORBITAL_MOTION_OK", "profile=local-quaternion-v3", "frame_range=1-1048000", "fps=24", "continuous=true")
