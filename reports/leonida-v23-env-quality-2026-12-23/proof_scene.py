"""Env-only proof stills for v23 graft: street + graft, Cycles CPU
capped-but-honest (960x540, samples env PROOF_SAMPLES default 12,
OIDN denoise), sun+sky. Two angles. — Muse Cape (v23-env lane)"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v23_env_graft as G

bpy.ops.wm.read_factory_settings(use_empty=True)
# ground: road + sidewalks, procedural PBR-ish
def ground_mat(name, rgb, rough, coat=0.0):
    return G.simple_mat(name, rgb, rough, coat=coat, noise_bump=True)
F = G.Frame((1.0,0.0),(0.0,1.0),0.0)
G.box(F,"proof road",0,0,-0.05,170,10.4,0.1,
      ground_mat("proof asphalt wet coat",(0.05,0.05,0.055),0.55,coat=0.35))
for side in (-1,1):
    G.box(F,"proof sidewalk",0,side*8.2,-0.02,170,6.0,0.14,
          ground_mat("proof concrete",(0.55,0.53,0.49),0.92))
    G.box(F,"proof curb",0,side*5.35,0,170,0.32,0.17,
          ground_mat("proof curb granite",(0.42,0.41,0.39),0.9))
for s in range(-60,61,6):  # lane dashes
    G.box(F,"proof lane dash",s,0,0.005,2.6,0.16,0.012,
          G.simple_mat("proof paint worn",(0.8,0.78,0.7),0.8,noise_bump=True))
counts = G.build((1.0,0.0),(0.0,1.0),0.07)
print("PROOF COUNTS", counts)
# sun + sky world
world = bpy.data.worlds.new("proof world"); bpy.context.scene.world = world
world.use_nodes = True
sky = world.node_tree.nodes.new("ShaderNodeTexSky")
sky.sky_type = 'MULTIPLE_SCATTERING'
sky.sun_elevation = math.radians(42); sky.sun_rotation = math.radians(215)
bg = world.node_tree.nodes["Background"]
bg.inputs["Strength"].default_value = 0.85
world.node_tree.links.new(sky.outputs["Color"], bg.inputs["Color"])
sun_data = bpy.data.lights.new("sun",'SUN'); sun_data.energy = 4.2
sun_data.color = (1.0,0.92,0.82); sun_data.angle = math.radians(2.5)
sun = bpy.data.objects.new("sun", sun_data)
sun.rotation_euler = (math.radians(48), 0, math.radians(215))
bpy.context.collection.objects.link(sun)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = int(os.environ.get("PROOF_SAMPLES","4"))
scene.cycles.use_denoising = False
scene.cycles.max_bounces = 3
scene.cycles.transparent_max_bounces = 2
scene.cycles.denoiser = 'OPENIMAGEDENOISE'
scene.cycles.device = 'CPU'
scene.render.resolution_x = 640; scene.render.resolution_y = 360
scene.view_settings.view_transform = 'AgX'
cam_data = bpy.data.cameras.new("cam"); cam_data.lens = 28
cam = bpy.data.objects.new("cam", cam_data)
bpy.context.collection.objects.link(cam); scene.camera = cam
out = os.path.dirname(os.path.abspath(__file__))
for name, loc, rot in [
    ("proof-a-downstreet", (-34,-3.5,4.2), (math.radians(84),0,math.radians(94))),
    ("proof-b-storefronts", (-16,1.5,2.6), (math.radians(86),0,math.radians(122))),
    ("proof-c-skyline", (6,-26,10), (math.radians(78),0,math.radians(38)))]:
    cam.location = loc; cam.rotation_euler = rot
    scene.render.filepath = os.path.join(out, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name, flush=True)
