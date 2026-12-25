#!/usr/bin/env python3
"""Blender proof renders: blender -b --python render_proof.py -- config.json
config: {glb, outdir, label, height_m, shots:[{name, keys:{keyname:value}, cam:'full'|'face'}]}
Shape keys set on every object that has them (body/panty/brows/lashes/mask follow).
"""
import bpy, json, sys, os, math
from mathutils import Vector

cfg = json.load(open(sys.argv[sys.argv.index('--') + 1]))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=cfg['glb'])

scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
try:
    scene.eevee.taa_render_samples = 16
except Exception:
    pass
scene.render.resolution_x = 540
scene.render.resolution_y = 720
scene.render.film_transparent = False
world = bpy.data.worlds.new('W'); scene.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (0.16, 0.17, 0.20, 1)
world.node_tree.nodes['Background'].inputs[1].default_value = 1.0

def add_light(name, loc, energy):
    ld = bpy.data.lights.new(name, 'AREA'); ld.energy = energy; ld.shape = 'DISK'; ld.size = 2.0
    lo = bpy.data.objects.new(name, ld); scene.collection.objects.link(lo)
    lo.location = loc
    lo.rotation_euler = (Vector((0, 0, 1.0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

add_light('Key', (1.6, -2.4, 2.2), 900)
add_light('Fill', (-1.8, -2.0, 1.4), 450)
add_light('Top', (0, -0.6, 3.2), 500)

cam_data = bpy.data.cameras.new('Cam'); cam_data.lens = 50
cam = bpy.data.objects.new('Cam', cam_data); scene.collection.objects.link(cam)
scene.camera = cam

H = cfg.get('height_m', 1.80)
# glTF import: character faces -Y? DAZ +Z front becomes Blender -Y front after import.
# Camera at -Y looking +Y sees front (verified by eye-check step; flip via cfg front_sign)
front = cfg.get('front_sign', -1)
CAMS = {
    'full': (Vector((0, front * 3.4, H * 0.52)), Vector((0, 0, H * 0.50))),
    'face': (Vector((0.12, front * 0.85, H * 0.94)), Vector((0, 0, H * 0.92))),
    'torso': (Vector((0.5, front * 1.7, H * 0.68)), Vector((0, 0, H * 0.62))),
}

mesh_objs = [o for o in bpy.data.objects if o.type == 'MESH']
print('OBJECTS', [(o.name, len(o.data.shape_keys.key_blocks) if o.data.shape_keys else 0) for o in mesh_objs])

def set_keys(keys):
    found = {}
    for o in mesh_objs:
        if not o.data.shape_keys:
            continue
        for kb in o.data.shape_keys.key_blocks:
            kb.value = 0.0
        for kname, val in keys.items():
            kb = o.data.shape_keys.key_blocks.get(kname)
            if kb:
                kb.value = val
                found.setdefault(kname, []).append(o.name)
    return found

os.makedirs(cfg['outdir'], exist_ok=True)
for shot in cfg['shots']:
    found = set_keys(shot.get('keys', {}))
    loc, tgt = CAMS[shot.get('cam', 'full')]
    cam.location = loc
    cam.rotation_euler = (tgt - loc).to_track_quat('-Z', 'Y').to_euler()
    if shot.get('cam') == 'face':
        scene.render.resolution_x, scene.render.resolution_y = 512, 512
    else:
        scene.render.resolution_x, scene.render.resolution_y = 540, 720
    scene.render.filepath = os.path.join(cfg['outdir'], shot['name'] + '.png')
    bpy.ops.render.render(write_still=True)
    print('SHOT', shot['name'], 'keys found on', found)
print('RENDER DONE')
