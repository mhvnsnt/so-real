#!/usr/bin/env python3
"""Kiriko + Adri alive proof. Blender 4.0.2 headless, Eevee, native 12fps.
In-hand GLBs carry 0 morph targets (Kiriko source 707 keys, Adri source 1458
named keys - none exported to GLB), so face/talk/blink/expression are driven
from each girl's own shipped face bones (jaw, lip corners, brows, eyelids,
eyes). Body: own rigs, CCD arms, procedural sway layer with distinct
identity per girl. Adri outfit swap dress -> top-pants on a turn.
Usage: blender -b --python scene.py -- still|anim
"""
import bpy, math, os, sys
from mathutils import Vector, Matrix, Quaternion

MODE = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else 'still'
W = os.path.expanduser('~/workspace/3d-show-casting/kiriko-adri-alive/work')
FPS, DUR = 12, 16.0
NFRAMES = int(FPS * DUR)

import time as _time
_T0=_time.time()
def log(*a):
    with open(os.path.join(W,'timing.log'),'a') as f:
        f.write(f"{_time.time()-_T0:8.1f} "+' '.join(str(x) for x in a)+'\n')
log('start',MODE)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

def import_glb(path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.expanduser(path))
    return [o for o in bpy.data.objects if o not in before]

log('import kir_objs')
kir_objs = import_glb('~/workspace/3d-show-casting/ryusan-megami-fix/kiriko-tattooed.glb')
log('import adri_body')
adri_body = import_glb('~/workspace/3d-show-ep1/models/Adri-served.glb')
log('import adri_dress')
adri_dress = import_glb('~/workspace/3d-show-casting/adri-outfits-fix/work/adri-dress-set.glb')
log('import adri_pants')
adri_pants = import_glb('~/workspace/3d-show-casting/adri-outfits-fix/work/adri-top-pants.glb')
log('import adri_hair')
adri_hair = import_glb('~/workspace/3d-show-casting/adri-outfits-fix/work/adri-hair1.glb')

def armatures(objs):
    return [o for o in objs if o.type == 'ARMATURE']
def meshes(objs):
    return [o for o in objs if o.type == 'MESH']

# delete stray icospheres / empties from exports, prune lists (by name, pre-captured)
_lists = [kir_objs, adri_body, adri_dress, adri_pants, adri_hair]
_names = [[o.name for o in lst] for lst in _lists]
for o in list(bpy.data.objects):
    if o.type == 'EMPTY' or o.name.startswith('Icosphere'):
        bpy.data.objects.remove(o, do_unlink=True)
kir_objs, adri_body, adri_dress, adri_pants, adri_hair = [
    [bpy.data.objects[n] for n in names if n in bpy.data.objects] for names in _names]

KIR_ARM = armatures(kir_objs)[0]
ADRI_ARMS = armatures(adri_body) + armatures(adri_dress) + armatures(adri_pants) + armatures(adri_hair)
DRESS_MESHES = [m for m in meshes(adri_dress) if not m.name.startswith('Bottom')]
for m in meshes(adri_dress):
    if m.name.startswith('Bottom'):
        m.hide_render = True; m.hide_viewport = True; m['keep_hidden'] = True
PANTS_MESHES = meshes(adri_pants)
print('KIR arm', KIR_ARM.name, len(KIR_ARM.data.bones))
print('ADRI arms', [(a.name, len(a.data.bones)) for a in ADRI_ARMS])
print('dress meshes', [m.name for m in DRESS_MESHES], 'pants', [m.name for m in PANTS_MESHES],
      'hair', [m.name for m in meshes(adri_hair)])

# placement: Kiriko left, Adri right, both facing -Y (camera at -Y)
for o in kir_objs:
    if o.parent is None:
        o.location.x -= 0.55
for objs in (adri_body, adri_dress, adri_pants, adri_hair):
    for o in objs:
        if o.parent is None:
            o.location.x += 0.55

for o in bpy.data.objects:
    if o.animation_data:
        o.animation_data.action = None
        for tr in list(o.animation_data.nla_tracks):
            o.animation_data.nla_tracks.remove(tr)
ALL_MESHES = [o for o in bpy.data.objects if o.type == 'MESH']
def set_meshes_hidden(h):
    for m in ALL_MESHES:
        if not m.get('keep_hidden'):
            m.hide_viewport = h

# ---------- pose helpers (armature-space world-axis rotations) ----------
def set_rot(arm, name, axis, angle):
    """Set pose bone rotation = rotation about armature-space axis (absolute, not compounding)."""
    pb = arm.pose.bones.get(name)
    if pb is None:
        return
    pb.rotation_mode = 'QUATERNION'
    rest = pb.bone.matrix_local.to_3x3()
    R = Matrix.Rotation(angle, 3, axis)
    pb.rotation_quaternion = (rest.inverted() @ R @ rest).to_quaternion()

def set_rot_euler(arm, name, rx, ry, rz):
    pb = arm.pose.bones.get(name)
    if pb is None:
        return
    pb.rotation_mode = 'QUATERNION'
    rest = pb.bone.matrix_local.to_3x3()
    R = (Matrix.Rotation(rz, 3, 'Z') @ Matrix.Rotation(ry, 3, 'Y') @ Matrix.Rotation(rx, 3, 'X'))
    pb.rotation_quaternion = (rest.inverted() @ R @ rest).to_quaternion()

def set_loc(arm, name, offset):
    """Pose-bone location so bone head moves by armature-space offset."""
    pb = arm.pose.bones.get(name)
    if pb is None:
        return
    rest = pb.bone.matrix_local.to_3x3()
    pb.location = rest.inverted() @ Vector(offset)

def bone_head(arm, name):
    bpy.context.view_layer.update()
    return arm.pose.bones[name].matrix.translation.copy()

def rotate_bone_arm(arm, name, axis, angle):
    """Rotate pose bone about its head, axis in armature space, via pb.matrix."""
    bpy.context.view_layer.update()
    pb = arm.pose.bones[name]
    head = pb.matrix.translation.copy()
    M = (Matrix.Translation(head) @ Matrix.Rotation(angle, 4, axis)
         @ Matrix.Translation(-head) @ pb.matrix)
    pb.matrix = M
    bpy.context.view_layer.update()

def ccd_arm(arm, chain, hand_name, target, iters=8, pole=None):
    """Analytic two-bone IK: shoulder aims at pole-plane elbow, forearm aims at target."""
    log('ccd', arm.name, hand_name)
    target = Vector(target)
    bpy.context.view_layer.update()
    S = arm.pose.bones[chain[0]].matrix.translation.copy()
    E = arm.pose.bones[chain[1]].matrix.translation.copy()
    H = arm.pose.bones[hand_name].matrix.translation.copy()
    L1, L2 = (E - S).length, (H - E).length
    to_t = target - S
    d = max(0.05, min(to_t.length, L1 + L2 - 0.002))
    u = to_t.normalized()
    T = S + u * d
    a = (L1 * L1 - L2 * L2 + d * d) / (2 * d)
    h = math.sqrt(max(L1 * L1 - a * a, 0.0))
    P = Vector(pole) if pole is not None else E + Vector((0, 0.3, 0))
    w = P - S
    wperp = w - u * w.dot(u)
    if wperp.length < 1e-5:
        w = E - S
        wperp = w - u * w.dot(u)
    wperp.normalize()
    E_des = S + u * a + wperp * h
    v1, v2 = E - S, E_des - S
    axis = v1.cross(v2)
    if axis.length > 1e-6:
        rotate_bone_arm(arm, chain[0], axis.normalized(), v1.angle(v2))
    bpy.context.view_layer.update()
    E = arm.pose.bones[chain[1]].matrix.translation.copy()
    H = arm.pose.bones[hand_name].matrix.translation.copy()
    v1, v2 = H - E, T - E
    axis = v1.cross(v2)
    if axis.length > 1e-6 and v1.length > 1e-5 and v2.length > 1e-5:
        rotate_bone_arm(arm, chain[1], axis.normalized(), v1.angle(v2))

# ---------- per-girl bone maps ----------
KIR = dict(
    hip='hip', pelvis='pelvis', spine1='abdomenLower', spine2='abdomenUpper',
    chest='chestUpper', chest_lo='chestLower', neck='neckUpper', neck_lo='neckLower', head='head',
    shL='lShldrBend', foL='lForearmBend', handL='lHand',
    shR='rShldrBend', foR='rForearmBend', handR='rHand',
    colL='lCollar', colR='rCollar',
    thighL='lThighBend', shinL='lShin', thighR='rThighBend', shinR='rShin',
    jaw='lowerJaw', lipL='lLipCorner', lipR='rLipCorner',
    browL=['lBrowInner', 'lBrowMid', 'lBrowOuter'], browR=['rBrowInner', 'rBrowMid', 'rBrowOuter'],
    lidL='lEyelidUpper', lidR='rEyelidUpper', eyeL='lEye', eyeR='rEye',
    breastL='lBreast', breastR='rBreast', lip_lo='LipLowerMiddle',
)
ADRI = dict(
    hip='DEF-spine', pelvis='DEF-spine.001', spine1='DEF-spine.002', spine2='DEF-spine.003',
    chest='DEF-spine.004', chest_lo='DEF-spine.003', neck='DEF-spine.006', neck_lo='DEF-spine.005', head='DEF-spine.007',
    shL='DEF-upper_arm.L', foL='DEF-forearm.L', handL='DEF-hand.L',
    shR='DEF-upper_arm.R', foR='DEF-forearm.R', handR='DEF-hand.R',
    colL='DEF-shoulder.L', colR='DEF-shoulder.R',
    thighL='DEF-thigh.L', shinL='DEF-shin.L', thighR='DEF-thigh.R', shinR='DEF-shin.R',
    jaw='lowerJaw', lipL='lipCorner.L', lipR='lipCorner.R',
    browL=['browInner.L', 'browMid.L', 'browOuter.L'], browR=['browInner.R', 'browMid.R', 'browOuter.R'],
    lidL='eyelidUpper.L', lidR='eyelidUpper.R', eyeL='eye.L', eyeR='eye.R',
    breastL='lBreast', breastR='rBreast', lip_lo='lipLowerMiddle',
)
# Adri .001 segment bones share rotation to keep arm/leg chain smooth
ADRI_EXTRA = {'DEF-upper_arm.L': 'DEF-upper_arm.L.001', 'DEF-upper_arm.R': 'DEF-upper_arm.R.001',
              'DEF-forearm.L': 'DEF-forearm.L.001', 'DEF-forearm.R': 'DEF-forearm.R.001',
              'DEF-thigh.L': 'DEF-thigh.L.001', 'DEF-thigh.R': 'DEF-thigh.R.001',
              'DEF-shin.L': 'DEF-shin.L.001', 'DEF-shin.R': 'DEF-shin.R.001'}

def smoothstep(a, b, t):
    x = max(0.0, min(1.0, (t - a) / (b - a))) if b > a else (1.0 if t >= b else 0.0)
    return x * x * (3 - 2 * x)

def blink(t, period, offset, double_at=None):
    ph = (t + offset) % period
    v = 0.0
    if ph < 0.22:
        v = math.sin(ph / 0.22 * math.pi)
    if double_at is not None and abs(t - double_at) < 0.35:
        v = max(v, math.sin((t - double_at + 0.35) / 0.7 * math.pi * 2) ** 2)
    return max(0.0, min(1.0, v))

def talk_amp(t, spans):
    a = 0.0
    for (s, e) in spans:
        a = max(a, smoothstep(s, s + 0.25, t) * (1 - smoothstep(e - 0.25, e, t)))
    return a

# hand targets in armature space (rest A-pose: hand ~(+-0.52,-0.01,1.09), hip z~1.0)
HIPS_L = (0.215, -0.085, 1.055)
HIPS_R = (-0.215, -0.085, 1.055)

def pose_girl(arms, B, t, girl):
    """Pose all armature copies of one girl at time t. girl: 'kiriko'|'adri'"""
    if girl == 'kiriko':
        sway = math.sin(t * 0.9)          # slow sultry
        sway_amp, hip_shift, bounce = 0.045, 0.018, 0.004 * math.sin(t * 1.8)
        head_tilt = 0.10 + 0.05 * math.sin(t * 0.45)
        smile = 0.55 + 0.25 * smoothstep(12.5, 13.5, t)
        brow = 0.4 + 0.6 * talk_amp(t, [(4.0, 7.0)])
        talk = talk_amp(t, [(4.0, 7.0), (13.0, 14.2)])
        blink_v = blink(t, 3.4, 0.7)
        wink = smoothstep(14.6, 14.8, t) * (1 - smoothstep(15.3, 15.6, t))
        # gaze: look around, at Adri 7-10 (to her left = +X side? Adri is at +X, Kiriko faces -Y, Adri to her left), camera final
        gaze_yaw = 0.35 * math.sin(t * 0.55) + 0.55 * smoothstep(7.0, 7.6, t) * (1 - smoothstep(9.8, 10.4, t))
        gaze_yaw *= (1 - smoothstep(12.5, 13.2, t))
        gaze_pitch = 0.08 * math.sin(t * 0.8 + 1.0) - 0.12 * smoothstep(10.2, 10.6, t) * (1 - smoothstep(12.2, 12.6, t))
        # right hand: gesture while talking 4.6-6.4, wave 10.4-12.4
        gest = smoothstep(4.6, 5.0, t) * (1 - smoothstep(6.0, 6.5, t))
        wave = smoothstep(10.4, 10.9, t) * (1 - smoothstep(12.0, 12.5, t))
        handR_t = Vector(HIPS_R).lerp(Vector((-0.34, -0.30, 1.22)), gest)
        handR_t = handR_t.lerp(Vector((-0.42, -0.10, 1.72)), wave)
        handL_t = Vector(HIPS_L)
        wave_osc = wave * 0.10 * math.sin(t * 9.0)
    else:
        sway = math.sin(t * 1.7 + 0.8)    # bouncier, bigger
        sway_amp, hip_shift, bounce = 0.075, 0.028, 0.010 * abs(math.sin(t * 3.4))
        head_tilt = -0.07 + 0.07 * math.sin(t * 0.9 + 2.0)
        smile = 0.75 + 0.25 * smoothstep(12.5, 13.5, t)
        brow = 0.6 + 0.5 * talk_amp(t, [(7.0, 10.0)])
        talk = talk_amp(t, [(7.0, 10.0), (13.2, 14.6)])
        blink_v = blink(t, 2.7, 0.0, double_at=14.9)
        wink = 0.0
        gaze_yaw = 0.4 * math.sin(t * 0.7 + 1.5) - 0.55 * smoothstep(4.0, 4.6, t) * (1 - smoothstep(6.8, 7.4, t))
        gaze_yaw *= (1 - smoothstep(12.5, 13.2, t))
        gaze_pitch = 0.10 * math.sin(t * 1.1) + 0.10 * smoothstep(10.2, 10.6, t) * (1 - smoothstep(12.2, 12.6, t))
        # both hands gesture while talking 7.4-9.6; arms out during turn 10.4-12.4
        gest = smoothstep(7.4, 7.9, t) * (1 - smoothstep(9.2, 9.8, t))
        turn = smoothstep(10.3, 10.7, t) * (1 - smoothstep(12.1, 12.6, t))
        handL_t = Vector(HIPS_L).lerp(Vector((0.36, -0.32, 1.18 + 0.05 * math.sin(t * 5.0))), gest)
        handR_t = Vector(HIPS_R).lerp(Vector((-0.36, -0.32, 1.18 + 0.05 * math.cos(t * 5.0))), gest)
        handL_t = handL_t.lerp(Vector((0.55, -0.05, 1.30)), turn)
        handR_t = handR_t.lerp(Vector((-0.55, -0.05, 1.30)), turn)
        wave_osc = 0.0

    roll = sway_amp * sway
    # hair rigs (head-rooted chains): head-follow with lag sway
    for arm in arms:
        if B['handL'] not in arm.pose.bones and 'head' in arm.pose.bones:
            lag = 0.06 * math.sin(t * (1.7 if girl == 'adri' else 0.9) - 0.9)
            set_rot_euler(arm, 'head', gaze_pitch * 1.1, head_tilt * 1.7 - roll * 0.8 + lag, gaze_yaw * 1.1)
            for pb in arm.pose.bones:
                if pb.name.startswith('Hair_') and pb.name.endswith('_0'):
                    set_rot_euler(arm, pb.name, lag * 0.8, lag * 0.5, 0)
    body_arms = [a for a in arms if B['handL'] in a.pose.bones]
    for arm in body_arms:
        # hips / spine / chest / neck / head (armature-space axes: X pitch, Y roll-ish fwd, Z yaw)
        set_loc(arm, B['hip'], (hip_shift * sway, 0, bounce))
        set_rot_euler(arm, B['hip'], 0.02 * math.sin(t * 0.9), roll, 0.05 * sway)
        set_rot_euler(arm, B['pelvis'], 0, roll * 0.5, 0)
        set_rot_euler(arm, B['spine1'], 0.015 * math.sin(t * 1.1), -roll * 0.45, -0.03 * sway)
        set_rot_euler(arm, B['spine2'], 0, -roll * 0.3, 0)
        set_rot_euler(arm, B['chest'], -0.03 + 0.02 * math.sin(t * 1.9), -roll * 0.55, -0.06 * sway)  # breathing pitch
        set_rot_euler(arm, B['neck_lo'], gaze_pitch * 0.3, head_tilt * 0.4, gaze_yaw * 0.35)
        set_rot_euler(arm, B['neck'], gaze_pitch * 0.3, head_tilt * 0.3, gaze_yaw * 0.3)
        set_rot_euler(arm, B['head'], gaze_pitch * 0.5 + 0.04 * talk * math.sin(t * 6.0),
                      head_tilt, gaze_yaw * 0.45)
        # legs: weight shift - straighten loaded leg, soften other
        set_rot_euler(arm, B['thighL'], 0.01 + 0.02 * max(0.0, -sway), 0.008 * sway, 0)
        set_rot_euler(arm, B['thighR'], 0.01 + 0.02 * max(0.0, sway), 0.008 * sway, 0)
        set_rot_euler(arm, B['shinL'], -0.04 - 0.05 * max(0.0, -sway), 0, 0)
        set_rot_euler(arm, B['shinR'], -0.04 - 0.05 * max(0.0, sway), 0, 0)
        # breasts subtle jiggle oscillator (own bones)
        jig = 0.03 * math.sin(t * (2.6 if girl == 'kiriko' else 4.2)) * (0.5 + abs(sway))
        set_rot_euler(arm, B['breastL'], jig, 0, 0)
        set_rot_euler(arm, B['breastR'], jig * 0.9, 0, 0)
        # face: eyes look, blink/wink eyelids, brows, smile lip corners, jaw talk
        set_rot_euler(arm, B['eyeL'], -gaze_pitch * 0.7, 0, gaze_yaw * 0.55)
        set_rot_euler(arm, B['eyeR'], -gaze_pitch * 0.7, 0, gaze_yaw * 0.55)
        set_rot_euler(arm, B['lidL'], -0.85 * max(blink_v, wink), 0, 0)
        set_rot_euler(arm, B['lidR'], -0.85 * blink_v, 0, 0)
        for bn in B['browL'] + B['browR']:
            set_loc(arm, bn, (0, 0, 0.0045 * brow))
        jaw_open = talk * (0.10 + 0.09 * (0.5 + 0.5 * math.sin(t * 11.0)) + 0.04 * math.sin(t * 23.0))
        set_rot_euler(arm, B['jaw'], jaw_open, 0, 0)
        set_loc(arm, B['lip_lo'], (0, 0, -0.006 * talk))
        set_loc(arm, B['lipL'], (0.010 * smile, -0.002 * smile, 0.007 * smile))
        set_loc(arm, B['lipR'], (-0.010 * smile, -0.002 * smile, 0.007 * smile))
        # arms via CCD to targets (offset by hip shift so hands ride hips)
        off = Vector((hip_shift * sway, 0, bounce))
        ccd_arm(arm, [B['shL'], B['foL']], B['handL'], handL_t + off, pole=Vector((0.55, 0.24, 1.16)) + off)
        ccd_arm(arm, [B['shR'], B['foR']], B['handR'], handR_t + off + Vector((wave_osc, 0, 0)), pole=Vector((-0.55, 0.24, 1.16)) + off)

# Adri turn yaw on armature objects (all copies) 10.3-12.6, outfit swap at back-facing ~11.45
def adri_turn_yaw(t):
    return -2 * math.pi * smoothstep(10.3, 12.6, t)

# ---------- stage ----------
def add_light(name, loc, energy, size=2.0):
    ld = bpy.data.lights.new(name, 'AREA')
    ld.energy = energy
    ld.shape = 'DISK'
    ld.size = size
    o = bpy.data.objects.new(name, ld)
    scene.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector((0, 0, 1.0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o

add_light('Key', (-2.2, -3.2, 2.6), 260, 2.5)
add_light('Fill', (2.4, -2.6, 1.8), 110, 2.5)
add_light('Rim', (0.4, 2.2, 2.8), 220, 2.0)
world = bpy.data.worlds.new('World')
scene.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (0.16, 0.17, 0.20, 1)
world.node_tree.nodes['Background'].inputs[1].default_value = 0.30

bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 0, 0))
floor = bpy.context.active_object
fm = bpy.data.materials.new('floor')
fm.use_nodes = True
fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.23, 0.24, 0.27, 1)
fm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.9
floor.data.materials.append(fm)

cam_data = bpy.data.cameras.new('Cam')
cam = bpy.data.objects.new('Cam', cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
cam.location = (0, -3.55, 1.32)
cam.rotation_euler = (Vector((0, 0, 0.98)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam_data.lens = 42

scene.render.engine = 'BLENDER_EEVEE_NEXT' if hasattr(scene, 'eevee') and bpy.app.version >= (4, 2, 0) else 'BLENDER_EEVEE'
try:
    scene.eevee.taa_render_samples = 1
    scene.eevee.use_shadow = False
    scene.eevee.use_bloom = False
except Exception as e:
    print('eevee settings', e)
scene.render.resolution_x = 640
scene.render.resolution_y = 427
scene.render.resolution_percentage = 100
scene.render.fps = FPS
scene.view_settings.view_transform = 'AgX'
scene.view_settings.exposure = -0.35

def set_outfit(t):
    dress_on = t < 11.45
    for m in DRESS_MESHES:
        m.hide_render = not dress_on
    for m in PANTS_MESHES:
        m.hide_render = dress_on

def pose_all(t):
    log('pose_all',t)
    set_meshes_hidden(True)
    pose_girl([KIR_ARM], KIR, t, 'kiriko')
    pose_girl(ADRI_ARMS, ADRI, t, 'adri')
    yaw = adri_turn_yaw(t)
    for arm in ADRI_ARMS:
        arm.rotation_euler = (0, 0, yaw)
    set_outfit(t)
    bpy.context.view_layer.update()

if MODE == 'debug':
    for t in (0.0, 1.5, 5.5, 8.5, 11.0, 14.0):
        pose_all(t)
        set_meshes_hidden(False)
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        for nm, arm, B in [('KIR', KIR_ARM, KIR), ('ADRI', ADRI_ARMS[0], ADRI)]:
            ev = arm.evaluated_get(dg)
            log(f"EVAL t={t} {nm} handR{[round(v,3) for v in ev.pose.bones[B['handR']].matrix.translation]} arm_rot{[round(v,3) for v in arm.rotation_euler]} arm_loc{[round(v,3) for v in arm.location]} parent={arm.parent.name if arm.parent else None}")
        for nm, arm, B in [('KIR', KIR_ARM, KIR), ('ADRI', ADRI_ARMS[0], ADRI)]:
            def P(n): return [round(v,3) for v in arm.pose.bones[n].matrix.translation]
            log(f"CONS {nm} " + str([(n,[c.type for c in arm.pose.bones[n].constraints]) for n in (B['shR'],B['foR'],B['handR'],B['head']) if arm.pose.bones[n].constraints]))
            log(f"DBG t={t} {nm} shL{P(B['shL'])} elbL{P(B['foL'])} handL{P(B['handL'])} shR{P(B['shR'])} elbR{P(B['foR'])} handR{P(B['handR'])} head{P(B['head'])}")
elif MODE == 'still':
    import time
    for t, tag in [(1.5, 'idle'), (5.5, 'kirtalk'), (8.5, 'adritalk'), (11.0, 'turn'), (14.0, 'final')]:
        t0 = time.time()
        pose_all(t)
        for nm, arm, B in [('KIR', KIR_ARM, KIR), ('ADRI', ADRI_ARMS[0], ADRI)]:
            print(nm, 'handL', flush=True) if False else print(nm, 'handL', [round(v,3) for v in arm.pose.bones[B['handL']].matrix.translation], 'elbL', [round(v,3) for v in arm.pose.bones[B['foL']].matrix.translation], 'handR', [round(v,3) for v in arm.pose.bones[B['handR']].matrix.translation], 'elbR', [round(v,3) for v in arm.pose.bones[B['foR']].matrix.translation])
        set_meshes_hidden(False)
        bpy.context.view_layer.update()
        scene.render.filepath = os.path.join(W, f'still-{tag}.png')
        bpy.ops.render.render(write_still=True)
        print(f'STILL {tag} t={t} {time.time()-t0:.1f}s')
else:
    # keyframe everything driven, every frame (native frames, no interpolation tricks)
    scene.frame_start = 1
    scene.frame_end = NFRAMES
    driven_kir = [v for v in KIR.values() if isinstance(v, str)] + KIR['browL'] + KIR['browR']
    driven_adri = [v for v in ADRI.values() if isinstance(v, str)] + ADRI['browL'] + ADRI['browR'] + list(ADRI_EXTRA.values()) + ['head']
    for f in range(1, NFRAMES + 1):
        t = (f - 1) / FPS
        scene.frame_set(f)
        pose_all(t)
        for arm, names in [(KIR_ARM, driven_kir)] + [(a, driven_adri) for a in ADRI_ARMS]:
            for n in names:
                pb = arm.pose.bones.get(n)
                if pb:
                    pb.keyframe_insert('rotation_quaternion', frame=f)
                    pb.keyframe_insert('location', frame=f)
        for arm in ADRI_ARMS:
            arm.keyframe_insert('rotation_euler', frame=f)
        for m in DRESS_MESHES + PANTS_MESHES:
            m.keyframe_insert('hide_render', frame=f)
        if f % 24 == 0:
            print(f'KEYED {f}/{NFRAMES}', flush=True)
    set_meshes_hidden(False)
    frames_dir = os.path.join(W, 'frames')
    os.makedirs(frames_dir, exist_ok=True)
    scene.render.filepath = os.path.join(frames_dir, 'f_')
    scene.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(animation=True)
    print('RENDER DONE')
print('SCRIPT DONE', MODE)
