# Same clay material, lights and cameras for every candidate, so a blind review compares shape only.
# Usage: blender -b --factory-startup --python clay3.py -- MODEL[,MODEL2,...] OUT_PREFIX
# MODEL: one .blend, or one or more .stl files (comma separated, imported together). Units mm, front faces -Y.
# Writes OUT_PREFIX_front.png, OUT_PREFIX_q34.png (about 32 degrees right, 14 up) and OUT_PREFIX_side.png.
import bpy, math, sys
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
model, out = args[0], args[1]
if model.endswith(".blend"):
    bpy.ops.wm.open_mainfile(filepath=model)
    for o in list(bpy.data.objects):  # drop cameras, lights and ground or display planes
        if o.type != "MESH" or max(o.dimensions) > 500:
            bpy.data.objects.remove(o, do_unlink=True)
else:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for path in model.split(","):
        bpy.ops.wm.stl_import(filepath=path)
scene = bpy.context.scene
clay = bpy.data.materials.new("clay")
clay.use_nodes = True
bsdf = clay.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (0.82, 0.80, 0.77, 1)
bsdf.inputs["Roughness"].default_value = 0.55
zmin, zmax = 1e9, -1e9
for o in scene.objects:
    if o.type == "MESH":
        o.data.materials.clear()
        o.data.materials.append(clay)
        for p in o.data.polygons:
            p.use_smooth = True
        zs = [(o.matrix_world @ Vector(c)).z for c in o.bound_box]
        zmin, zmax = min(zmin, *zs), max(zmax, *zs)
cz = (zmin + zmax) / 2
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 24
scene.cycles.use_denoising = False
scene.render.resolution_x = scene.render.resolution_y = 640
world = bpy.data.worlds.new("world")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.42, 0.41, 0.40, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.6


def light(name, loc, energy):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = energy
    data.size = 160
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = loc
    obj.rotation_euler = (Vector((0, 0, cz)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()


light("key", (-180, -260, cz + 220), 6.0e5)
light("rim", (220, 200, cz + 140), 2.5e5)
cam_data = bpy.data.cameras.new("cam")
cam_data.type = "ORTHO"
cam_data.ortho_scale = max(125, 1.4 * (zmax - zmin))
cam = bpy.data.objects.new("cam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
for tag, azimuth, elevation in (("front", 0, 8), ("q34", 32, 14), ("side", 90, 6)):
    a, e, r = math.radians(azimuth), math.radians(elevation), 460
    cam.location = (r * math.sin(a) * math.cos(e), -r * math.cos(a) * math.cos(e), cz + r * math.sin(e))
    cam.rotation_euler = (Vector((0, 0, cz)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = f"{out}_{tag}.png"
    bpy.ops.render.render(write_still=True)
print("CLAY_DONE", out)
