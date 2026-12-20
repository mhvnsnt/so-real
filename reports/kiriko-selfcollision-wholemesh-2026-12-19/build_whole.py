"""Kiriko whole-topology self-collision proof build.
Modes: test (solve sample frames + stills), render START END (72f, 12fps)."""
import bpy, os, math, json, time, sys
import numpy as np
from mathutils import Vector
ROOT = os.path.expanduser('~/workspace/3d-show-casting/kiriko-selfcollision-wholemesh')
WORK = os.path.join(ROOT, 'work'); FR = os.path.join(WORK, 'frames')
os.makedirs(FR, exist_ok=True)
sys.path.insert(0, WORK)
from whole_collision import WholeTopologyCollision
T0 = time.time()
def log(*a): print('[%6.1fs]' % (time.time() - T0), *a, flush=True)
sc = bpy.context.scene
arm = bpy.data.objects['Kiriko']; body = bpy.data.objects['Kiriko Mesh']
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
MODE = args[0] if args else 'test'
for m in bpy.data.materials:
    try:
        if any(k in m.name.lower() for k in ('hair', 'eyebrow', 'eyelash', 'lash', 'brow')):
            m.blend_method = 'CLIP'; m.alpha_threshold = 0.35
        else:
            m.blend_method = 'OPAQUE'
    except Exception:
        pass
garments = [(bpy.data.objects[n], s) for n, s in [
    ('Kiriko_Thea_brassiere', None), ('Kiriko_Thea_tights', None),
    ('Kiriko_Thea_shoes', None), ('Kiriko_FishnetCoveragePatch', None),
    ('Kiriko_Thea_l_wrist', 'l'), ('Kiriko_Thea_r_wrist', 'r')]]
solver = WholeTopologyCollision(arm, body, garments)
# render setup (same as v5: workbench texture, hair rigid to head)
sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading; sh.light = 'STUDIO'; sh.color_type = 'TEXTURE'
sh.show_cavity = False
try: sh.show_shadows = False
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y = 384, 480
sc.render.resolution_percentage = 100
for im in bpy.data.images:
    w, h = im.size
    if max(w, h) > 1024:
        f = 1024 / max(w, h)
        try: im.scale(int(w * f), int(h * f))
        except Exception: pass
for name in ('Kiriko Hair Mesh', 'Kiriko Eyebrowns Mesh',
             'Genesis 8 Female Eyelashes Mesh'):
    o = bpy.data.objects.get(name)
    if o:
        for m in list(o.modifiers): o.modifiers.remove(m)
        mw = o.matrix_world.copy(); o.parent = arm; o.parent_type = 'BONE'
        o.parent_bone = 'head'
        o.matrix_parent_inverse = (arm.matrix_world @ arm.pose.bones['head'].matrix).inverted()
        o.matrix_basis = mw
HIDE_SOLVE = ('Kiriko Hair Mesh', 'Kiriko Eyebrowns Mesh',
              'Genesis 8 Female Eyelashes Mesh', 'Ground', 'Icosphere')
def reset_pose():
    # solver rotations on unkeyframed bones would otherwise accumulate
    # across frames; reset all pose inputs, action fcurves re-apply on update
    for pb in arm.pose.bones:
        pb.rotation_quaternion = (1, 0, 0, 0)
        pb.rotation_euler = (0, 0, 0)
        pb.location = (0, 0, 0)
        pb.scale = (1, 1, 1)
    arm.update_tag()
    bpy.context.view_layer.update()
def solve(max_iters=14):
    for n in HIDE_SOLVE:
        o = bpy.data.objects.get(n)
        if o: o.hide_viewport = True
    r = solver.solve_frame(max_iters=max_iters)
    for n in HIDE_SOLVE:
        o = bpy.data.objects.get(n)
        if o: o.hide_viewport = False
    bpy.context.view_layer.update()
    return r
co = sc.camera
def setcam(loc, target, lens=50):
    co.data.lens = lens; co.location = loc
    co.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
if not arm.animation_data: arm.animation_data_create()
idle = bpy.data.actions['KirikoIdle_Kiriko']
walk = bpy.data.actions['KirikoWalk_Kiriko']

if MODE == 'test':
    for act, fr in [(idle, 12), (walk, 16)]:
        arm.animation_data.action = act; sc.frame_set(fr)
        bpy.context.view_layer.update()
        solver._warm = {}
        r = solve()
        log('TEST', act.name, fr, json.dumps(r))
    # stills: idle f12 solved, front/side/back hand-hip closeups + full front
    arm.animation_data.action = idle; sc.frame_set(12)
    bpy.context.view_layer.update(); solver._warm = {}; solve()
    for name, loc, tgt, lens in [
            ('still_front', (0.55, -1.55, 1.02), (0, 0, 0.88), 55),
            ('still_side_l', (1.45, -0.25, 0.95), (0.15, 0, 0.88), 55),
            ('still_back', (-0.55, 1.55, 1.02), (0, 0.02, 0.88), 55),
            ('still_full_front', (0.35, -3.1, 1.15), (0, 0, 0.92), 50)]:
        setcam(loc, tgt, lens)
        sc.render.filepath = os.path.join(WORK, name + '.png')
        bpy.ops.render.render(write_still=True)
    arm.animation_data.action = walk; sc.frame_set(16)
    bpy.context.view_layer.update(); solver._warm = {}; solve()
    setcam((1.5, -0.6, 1.0), (0, 0, 0.90), 55)
    sc.render.filepath = os.path.join(WORK, 'still_walk_side.png')
    bpy.ops.render.render(write_still=True)
    log('TEST DONE'); sys.exit(0)

START, END = int(args[1]), int(args[2]); FPS = 8.0
solve_log = []
for f in range(START, END + 1):
    t = (f - 1) / FPS
    if t < 2.0:      # idle, front 3/4 -> side, hands/hips
        arm.animation_data.action = idle
        sc.frame_set(int(t * 24) % 60 + 1)
        u = t / 2.0
        az = math.radians(-28 + 78 * u)
        setcam((1.85 * math.sin(az), -1.85 * math.cos(az), 1.04), (0, 0, 0.90), 55)
    elif t < 4.0:    # walk, side closeup tracking hand/thigh
        arm.animation_data.action = walk
        sc.frame_set(int((t - 2.0) * 24) % 32 + 1)
        u = (t - 2.0) / 2.0
        az = math.radians(52 - 104 * u)
        setcam((1.95 * math.sin(az), -1.95 * math.cos(az), 1.02), (0, 0, 0.90), 55)
    else:            # walk back 3/4 -> idle front full
        if t < 5.0:
            arm.animation_data.action = walk
            sc.frame_set(int((t - 4.0) * 24) % 32 + 1)
        else:
            arm.animation_data.action = idle
            sc.frame_set(int((t - 5.0) * 24) % 60 + 1)
        u = (t - 4.0) / 2.0
        az = math.radians(150 - 178 * u)
        r = 2.1 + 1.0 * u
        setcam((r * math.sin(az), -r * math.cos(az), 1.06), (0, 0, 0.92), 52)
    bpy.context.view_layer.update()
    if f in (25, 49): solver._warm = {}
    r = solve(14 if (f - 1) % 3 == 0 else 3)
    solve_log.append(dict(frame=f, **r)); log('FRAME', f, json.dumps(r))
    sc.render.filepath = os.path.join(FR, 'f%04d.png' % f)
    bpy.ops.render.render(write_still=True)
json.dump(solve_log, open(os.path.join(WORK, 'solve_%d_%d.json' % (START, END)), 'w'), indent=1)
log('CHUNK DONE', START, END)
