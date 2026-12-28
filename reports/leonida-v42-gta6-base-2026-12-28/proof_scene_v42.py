"""v42 proof: hero street + continuation, no visible edge.
960x540 Cycles s16 OIDN, HDRI sky. — Muse Cape"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("SO_REAL_ASSETS",
    os.path.expanduser("~/workspace/so-real/work-v24/assets"))
import v42_graft as V
bpy.ops.wm.read_factory_settings(use_empty=True)
# hero street segment (stand-in for Fringe approved street, same dims)
asphalt = V.mat("v42 asphalt 2K", (0.32, 0.32, 0.34), 0.5,
                tex="asphalt_02", coat=0.3)
conc = V.mat("v42 concrete 2K", (0.72, 0.70, 0.66), 0.85,
             tex="concrete_pavement_02")
V.box("hero road", (0, 0, -0.05), (172, 10.4, 0.1), asphalt)
for side in (-1, 1):
    V.box("hero walk", (0, side * 8.2, -0.02), (172, 6.0, 0.14), conc)
paint = V.mat("v42 lane paint", (0.9, 0.86, 0.7), 0.7)
for s in range(-80, 81, 6):
    V.box("hero dash", (s, 0, 0.01), (2.6, 0.16, 0.02), paint)
V.box("ground disc standin", (60, 0, -0.16), (1100, 1100, 0.3), conc)
counts = V.build()
print("PROOF COUNTS", counts, flush=True)
world = bpy.data.worlds.new("v42 world"); bpy.context.scene.world = world
world.use_nodes = True
hdr = os.path.join(os.environ["SO_REAL_ASSETS"], "sky",
                   "kloofendal_48d_partly_cloudy_puresky_2k.hdr")
bg = world.node_tree.nodes["Background"]
if os.path.exists(hdr):
    env = world.node_tree.nodes.new("ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(hdr)
    world.node_tree.links.new(env.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 1.05
# fog: aerial-perspective fade baked into horizon materials (graft);
# world volume scatter measured too slow on CPU proof — GPU render
# path (v36/v37 Kaggle) can enable volume at density 0.0016.
sun_data = bpy.data.lights.new("sun", 'SUN'); sun_data.energy = 3.2
sun_data.color = (1.0, 0.93, 0.83); sun_data.angle = math.radians(2.5)
sun = bpy.data.objects.new("sun", sun_data)
sun.rotation_euler = (math.radians(48), 0, math.radians(215))
bpy.context.collection.objects.link(sun)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 4; scene.cycles.use_denoising = True
scene.cycles.device = 'CPU'
scene.render.resolution_x = 960; scene.render.resolution_y = 540
scene.view_settings.view_transform = 'AgX'
scene.view_settings.exposure = -0.3
cam_data = bpy.data.cameras.new("cam"); cam_data.lens = 32
cam_data.clip_end = 2000
cam = bpy.data.objects.new("cam", cam_data)
bpy.context.collection.objects.link(cam); scene.camera = cam
def look(cam, loc, target):
    import mathutils
    cam.location = loc
    d = mathutils.Vector(target) - mathutils.Vector(loc)
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "proof")
shots = [("proof-a-street-districts.png", (-60, 0, 3.2), (160, 4, 7)),
         ("proof-b-hotel-mar-vixen.png", (-38, -1, 4.2), (-12, 16, 6)),
         ("proof-c-grounded-oblique.png", (-40, -85, 52), (120, 10, 0))]
for name, loc, tgt in shots:
    look(cam, loc, tgt)
    scene.render.filepath = os.path.join(out, name)
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name, flush=True)
# — Muse Cape (v42 lane)
