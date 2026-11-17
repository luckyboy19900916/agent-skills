# Orthographic front and side alpha silhouettes plus mesh statistics, for a silhouette gate.
# Usage: blender -b --factory-startup --python render_alpha.py -- MODEL OUT_DIR [MIN_ORTHO_MM]
# MODEL: .blend / .stl / .obj / .glb. Units mm, base on Z=0, front faces -Y.
# Writes OUT_DIR/alpha_front.png, alpha_side.png (1024x1024 RGBA) and mesh_stats.json; prints RENDER_DONE.
import bpy, bmesh, json, os, sys
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
model, out = args[0], args[1]
min_ortho = float(args[2]) if len(args) > 2 else 112.0
os.makedirs(out, exist_ok=True)
ext = model.lower().rsplit(".", 1)[-1]
if ext == "blend":
    bpy.ops.wm.open_mainfile(filepath=model)
else:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if ext == "stl":
        bpy.ops.wm.stl_import(filepath=model)
    elif ext == "obj":
        bpy.ops.wm.obj_import(filepath=model)
    elif ext in ("glb", "gltf"):
        bpy.ops.import_scene.gltf(filepath=model)
scene = bpy.context.scene
for o in list(scene.objects):
    if o.type in ("CAMERA", "LIGHT"):
        bpy.data.objects.remove(o)
meshes = [o for o in scene.objects if o.type == "MESH" and not o.hide_render]
dg = bpy.context.evaluated_depsgraph_get()
mn, mx = Vector((1e9,) * 3), Vector((-1e9,) * 3)
nonmanifold = triangles = 0
for o in meshes:
    ev = o.evaluated_get(dg)
    me = ev.to_mesh()
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.transform(o.matrix_world)
    nonmanifold += sum(1 for e in bm.edges if not e.is_manifold)
    triangles += sum(len(f.verts) - 2 for f in bm.faces)
    for v in bm.verts:
        mn = Vector(map(min, mn, v.co))
        mx = Vector(map(max, mx, v.co))
    bm.free()
    ev.to_mesh_clear()
cz = (mn.z + mx.z) / 2
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 4
scene.cycles.use_denoising = False
scene.render.film_transparent = True
scene.render.resolution_x = scene.render.resolution_y = 1024
scene.render.resolution_percentage = 100
scene.render.image_settings.color_mode = "RGBA"
cam_data = bpy.data.cameras.new("cam")
cam_data.type = "ORTHO"
cam_data.ortho_scale = max(min_ortho, 1.15 * max(mx - mn))
cam = bpy.data.objects.new("cam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
for name, loc in (("alpha_front", (0.0, -460.0, cz)), ("alpha_side", (460.0, 0.0, cz))):
    cam.location = Vector(loc)
    cam.rotation_euler = (Vector((0, 0, cz)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = os.path.join(out, name + ".png")
    bpy.ops.render.render(write_still=True)
with open(os.path.join(out, "mesh_stats.json"), "w") as handle:
    json.dump({"bbox_min_mm": list(mn), "bbox_max_mm": list(mx), "size_mm": list(mx - mn),
               "non_manifold_edges": nonmanifold, "triangles": triangles, "mesh_objects": len(meshes)}, handle, indent=1)
print("RENDER_DONE", out)
