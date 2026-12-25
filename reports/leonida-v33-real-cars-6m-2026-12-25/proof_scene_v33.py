"""v33 proof: env graft at Fringe v22 floor+ — 1280x720, Cycles
samples 32, ATHR 0.10, bounces 4, OIDN ON, HDRI cloudy sky (Poly
Haven CC0, their v17), real 2K asphalt/concrete ground, AgX +
saturation 1.28 grade (their v20 floor grade). — Muse Cape"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v24_env_graft as V
import v33_env_overlay as W
import fringe_cars
import v23_env_graft as G

bpy.ops.wm.read_factory_settings(use_empty=True)
ASSETS = V.ASSETS

def pbr_ground(name, slug, tint, rough_scale=0.85, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.22, 0.22, 0.22)
    nt.links.new(geo.outputs["Position"], mp.inputs["Vector"])
    for kind, srgb in [("Diffuse", True), ("nor_gl", False),
                       ("Rough", False), ("AO", False)]:
        p = os.path.join(ASSETS, "tex2", f"{slug}_{kind}.jpg")
        if not os.path.exists(p): continue
        n = V._tex_node(nt, p, srgb)
        nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
        if kind == "Diffuse":
            hsv = nt.nodes.new("ShaderNodeHueSaturation")
            hsv.inputs["Saturation"].default_value = 1.3
            nt.links.new(n.outputs["Color"], hsv.inputs["Color"])
            tm = nt.nodes.new("ShaderNodeMixRGB"); tm.blend_type = 'MULTIPLY'
            tm.inputs[0].default_value = 1.0
            tm.inputs[2].default_value = (tint, tint, tint, 1)
            nt.links.new(hsv.outputs["Color"], tm.inputs[1])
            nt.links.new(tm.outputs["Color"], b.inputs["Base Color"])
        elif kind == "nor_gl":
            nm = nt.nodes.new("ShaderNodeNormalMap")
            nm.inputs["Strength"].default_value = 1.5
            nt.links.new(n.outputs["Color"], nm.inputs["Color"])
            nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
        elif kind == "Rough":
            nt.links.new(n.outputs["Color"], b.inputs["Roughness"])
    if coat:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.25
    return m

F = G.Frame((1.0, 0.0), (0.0, 1.0), 0.0)
G.box(F, "v33 road asphalt_02 2K wet coat", 0, 0, -0.05, 170, 10.4, 0.1,
      pbr_ground("v33 asphalt_02 PolyHaven CC0 2K", "asphalt_02", 0.35, coat=0.35))
for side in (-1, 1):
    G.box(F, "v33 sidewalk concrete_pavement_02 2K", 0, side*8.2, -0.02,
          170, 6.0, 0.14,
          pbr_ground("v33 concrete_pavement_02 CC0 2K",
                     "concrete_pavement_02", 0.75))
    G.box(F, "v33 curb", 0, side*5.35, 0, 170, 0.32, 0.17, G.CONC())
    # v16/v17 street detail: gutter puddles (reflection), drains, tactile
    for s in range(-60, 61, 15):
        G.box(F, "v33 gutter puddle reflection", s, side*4.9, 0.005,
              3.2, 0.7, 0.012,
              G.simple_mat("v33 puddle sky reflection", (0.015, 0.02, 0.028), 0.05))
        G.box(F, "v33 storm drain grate", s+6, side*5.1, 0.01,
              0.9, 0.45, 0.03, G.DARKMETAL())
for s in range(-60, 61, 6):
    G.box(F, "v33 lane dash worn paint", s, 0, 0.005, 2.6, 0.16, 0.012,
          G.simple_mat("v33 paint worn", (0.85, 0.82, 0.72), 0.7, noise_bump=True))
G.box(F, "v33 city ground plane leafy_grass 2K", 0, 0, -0.22, 340, 240, 0.1,
      pbr_ground("v33 leafy_grass CC0 2K", "leafy_grass", 0.30))
counts = V.build((1.0, 0.0), (0.0, 1.0), 0.07)
counts.update(W.build((1.0,0.0),(0.0,1.0),0.07))
counts.update(fringe_cars.build())
print("PROOF COUNTS", counts, flush=True)
# HDRI sky (their v17) + sun
world = bpy.data.worlds.new("v24 world"); bpy.context.scene.world = world
world.use_nodes = True
hdr = os.path.join(ASSETS, "sky", "kloofendal_48d_partly_cloudy_puresky_2k.hdr")
bg = world.node_tree.nodes["Background"]
if os.path.exists(hdr):
    env = world.node_tree.nodes.new("ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(hdr)
    world.node_tree.links.new(env.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 1.05
    print("SKY HDRI partly cloudy PolyHaven CC0", flush=True)
sun_data = bpy.data.lights.new("sun", 'SUN'); sun_data.energy = 3.2
sun_data.color = (1.0, 0.93, 0.83); sun_data.angle = math.radians(2.5)
sun = bpy.data.objects.new("sun", sun_data)
sun.rotation_euler = (math.radians(48), 0, math.radians(215))
bpy.context.collection.objects.link(sun)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = int(os.environ.get("PROOF_SAMPLES", "32"))
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.10
scene.cycles.max_bounces = 8
scene.cycles.glossy_bounces = 6
scene.cycles.transparent_max_bounces = 8
scene.cycles.use_denoising = True
scene.cycles.denoiser = 'OPENIMAGEDENOISE'
scene.cycles.device = 'CPU'
scene.render.resolution_x = 1280; scene.render.resolution_y = 720
scene.view_settings.view_transform = 'AgX'
scene.view_settings.exposure = W.GRADE["exposure"]
# saturation grade 1.28 (their floor grade) via compositor
scene.use_nodes = True
nt = scene.node_tree
rl = nt.nodes["Render Layers"]; comp = nt.nodes["Composite"]
hs = nt.nodes.new("CompositorNodeHueSat")
hs.inputs["Saturation"].default_value = W.GRADE["saturation"]
cb = nt.nodes.new("CompositorNodeColorBalance")
cb.gain = (W.GRADE["red_gain"], W.GRADE["green_gain"], W.GRADE["blue_gain"])
nt.links.new(hs.outputs["Image"], cb.inputs["Image"])
nt.links.new(rl.outputs["Image"], hs.inputs["Image"])
nt.links.new(cb.outputs["Image"], comp.inputs["Image"])
cam_data = bpy.data.cameras.new("cam"); cam_data.lens = 28
cam = bpy.data.objects.new("cam", cam_data)
bpy.context.collection.objects.link(cam); scene.camera = cam
out = os.path.dirname(os.path.abspath(__file__))
_only = os.environ.get("PROOF_ONLY","")
for name, loc, rot in [x for x in [
    ("proof-a-downstreet", (-26, 0, 4.2), (math.radians(82), 0, math.radians(90))),
    ("proof-b-storefronts", (-30, 1.5, 2.6), (math.radians(85), 0, math.radians(118))),
    ("proof-c-skyline", (-6, -38, 16), (math.radians(76), 0, math.radians(25)))] if not _only or _only in x[0]]:
    cam.location = loc; cam.rotation_euler = rot
    scene.render.filepath = os.path.join(out, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name, flush=True)
