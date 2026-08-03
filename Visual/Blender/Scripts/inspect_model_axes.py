import bpy
from mathutils import Vector


def semantic(identifier):
    return next((o for o in bpy.context.scene.objects if o.get("semantic_id") == identifier), None)


def visual_body(anchor):
    return anchor.children[0] if anchor and anchor.type == "EMPTY" and anchor.children else anchor


for identifier in (
    "AIO_COMPONENT_AGENTS",
    "AIO_COMPONENT_AI_PROVIDERS",
    "AIO_COMPONENT_SKILLS_ISS",
    "AIO_COMPONENT_PLATFORM",
    "AIO_COMPONENT_DEVICES",
    "AIO_COMPONENT_AUTOMATION",
    "AIO_COMPONENT_CONNECTIONS",
    "AIO_SHUTTLE_DISCOVERY",
    "AIO_SHUTTLE_ATLANTIS",
):
    anchor = semantic(identifier)
    body = visual_body(anchor)
    inverse = body.matrix_world.inverted()
    points = []
    for obj in [body, *body.children_recursive]:
        if obj.type != "MESH":
            continue
        for corner in obj.bound_box:
            points.append(inverse @ obj.matrix_world @ Vector(corner))
    mins = Vector((min(p[i] for p in points) for i in range(3)))
    maxs = Vector((max(p[i] for p in points) for i in range(3)))
    extents = maxs - mins
    print("AIO_AXIS_EXTENTS", identifier, tuple(round(v, 4) for v in extents))
