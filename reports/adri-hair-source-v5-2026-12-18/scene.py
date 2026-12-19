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
W = os.path.expanduser('~/workspace/3d-show-casting/adri-hair-source-v5/work')
FPS, DUR = 8, 12.0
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
adri_dress = []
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
# ---- SINGLE-RIG FIX (industry standard): one body rig drives body+outfit;
# hair rig bone-parented to deform head bone so scalp follows head exactly.
BODY_ARM = armatures(adri_body)[0]
HAIR_RIG = [a for a in armatures(adri_hair) if a.name.startswith('Hair')][0]
HAIR_MESH = meshes(adri_hair)[0]
HAIR_SRC_POSE = {pb.name: pb.rotation_quaternion.copy() for pb in HAIR_RIG.pose.bones}
print('HAIRSRC chain-root pose quats', [(n,[round(v,3) for v in q]) for n,q in list(HAIR_SRC_POSE.items()) if n.endswith('_0')][:6])
for m in PANTS_MESHES:
    mw = m.matrix_world.copy()
    for mod in m.modifiers:
        if mod.type == 'ARMATURE':
            mod.object = BODY_ARM
    m.parent = BODY_ARM
    m.matrix_world = mw
bpy.context.view_layer.update()
# SOURCE-EXACT (owner order 2026-12-18): adri-hair1.glb already carries the
# full Adri Rig with Hair 1 Rig bone-parented under its 'head' bone, seated
# exactly as the source blend / first-shown Godot picture. NO manual offset,
# pitch or scale guess. Keep that hierarchy untouched; delete only the pants
# duplicate rig. Hair follows the animated body head bone by exact matrix
# delta from rest (auto, computed from source transforms) in pose_all().
HAIR_BODY_ARM = HAIR_RIG.parent
print('HAIRSRC parent chain', HAIR_RIG.name, '->', HAIR_BODY_ARM.name if HAIR_BODY_ARM else None,
      HAIR_RIG.parent_type, HAIR_RIG.parent_bone)
for a in armatures(adri_pants):
    bpy.data.objects.remove(a, do_unlink=True)
bpy.context.view_layer.update()
print('HAIRSRC hair rig world', [round(v,4) for v in HAIR_RIG.matrix_world.translation])
ADRI_ARMS = [BODY_ARM]
# cloth pinning technique: scalp pin group (head-weighted hair verts) +
# waistband pin group; body mesh is the collision object for cloth lanes
try:
    _hg = HAIR_MESH.vertex_groups.get('head')
    _pin = HAIR_MESH.vertex_groups.new(name='PIN_scalp')
    _idx = [v.index for v in HAIR_MESH.data.vertices
            if any(g.group == _hg.index and g.weight > 0.5 for g in v.groups)]
    _pin.add(_idx, 1.0, 'REPLACE')
    print('PIN scalp verts', len(_idx))
except Exception as e:
    print('PIN scalp failed', e)
adri_pants = PANTS_MESHES
adri_hair = [HAIR_BODY_ARM, HAIR_RIG, HAIR_MESH]
adri_body = [BODY_ARM] + meshes(adri_body)
_dg = bpy.context.evaluated_depsgraph_get()
_ev = HAIR_MESH.evaluated_get(_dg)
_vs = [_ev.matrix_world @ v.co for v in list(_ev.data.vertices)[::53]]
print('HAIRFIX evaluated hair bbox z', round(min(v.z for v in _vs),3), round(max(v.z for v in _vs),3),
      'x', round(min(v.x for v in _vs),3), round(max(v.x for v in _vs),3))


# placement: Kiriko left, Adri right, both facing -Y (camera at -Y)
for o in kir_objs:
    if o.parent is None:
        o.location.x -= 0.55
for objs in (adri_body, adri_dress, adri_pants, adri_hair):
    for o in objs:
        if o.parent is None:
            o.location.x += 0.55

# ---- AUTO ATTACHMENT GATE: source scalp coverage, no guessed offset ----
def hair_gate(tag):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    bm=meshes(adri_body)[0]; bev=bm.evaluated_get(dg); hev=HAIR_MESH.evaluated_get(dg)
    bv=[bev.matrix_world@v.co for v in bev.data.vertices]
    hv=[hev.matrix_world@v.co for v in hev.data.vertices]
    head=[v for v in bv if v.z>1.48]
    scalp=[v for v in head if v.z>1.62]
    htop=[v for v in hv if v.z>1.62]
    def bb(vs): return ([round(min(v[i] for v in vs),4) for i in range(3)],[round(max(v[i] for v in vs),4) for i in range(3)])
    def ctr(vs): return [round(sum(v[i] for v in vs)/len(vs),4) for i in range(3)]
    # nearest hair distance for sampled scalp points (brute force sampled)
    import random; random.seed(7); sample=random.sample(scalp,min(250,len(scalp))); hs=hv[::17]
    ds=[]
    for v in sample: ds.append(min((v-h).length for h in hs))
    ds.sort()
    front_h=[v for v in hv if abs(v.x-0.55)<0.035 and v.z>1.58]
    front_b=[v for v in head if abs(v.x-0.55)<0.035 and v.z>1.58]
    print('HAIRGATE',tag,'head_bbox',bb(head),'hair_bbox',bb(hv),'scalp_ctr',ctr(scalp),'hairtop_ctr',ctr(htop),
          'center_dx_mm',round(1000*(ctr(htop)[0]-ctr(scalp)[0]),1),
          'scalp_nearest_med_mm',round(1000*ds[len(ds)//2],1),'p90_mm',round(1000*ds[int(len(ds)*.9)],1),
          'front_hair_y',round(min(v.y for v in front_h),4) if front_h else None,
          'front_head_y',round(min(v.y for v in front_b),4) if front_b else None, flush=True)
hair_gate('rest')

for o in bpy.data.objects:
    if o.animation_data:
        o.animation_data.action = None
        for tr in list(o.animation_data.nla_tracks):
            o.animation_data.nla_tracks.remove(tr)
    if o.type == 'ARMATURE' and not o.name.startswith('Hair'):
        for pb in o.pose.bones:
            pb.location = (0,0,0); pb.rotation_mode='QUATERNION'
            pb.rotation_quaternion = (1,0,0,0); pb.scale = (1,1,1)
# SCALP SHELL REMOVED (owner order 2026-12-18): actual Hair 1 only, no backdrop/illusion.
# capture source-exact rest transforms (after +0.55 placement, poses reset)
bpy.context.view_layer.update()
HAIR_REST_WORLD = HAIR_RIG.matrix_world.copy()
HEAD_REST_WORLD = BODY_ARM.matrix_world @ BODY_ARM.pose.bones['DEF-spine.007'].matrix.copy()
print('HAIRSRC rest hair world', [round(v,4) for v in HAIR_REST_WORLD.translation],
      'head world', [round(v,4) for v in HEAD_REST_WORLD.translation])
hair_gate('source-rest')
ALL_MESHES = [o for o in bpy.data.objects if o.type == 'MESH']
# bake-decimate heavy hair at rest (weights preserved) for render sync speed
for _m in list(ALL_MESHES):
    if len(_m.data.vertices) > 600000:
        _arm_mods = [md for md in _m.modifiers if md.type=='ARMATURE']
        for md in _arm_mods: md.show_viewport = False
        _d = _m.modifiers.new('bake_decimate','DECIMATE'); _d.ratio = 0.30
        bpy.context.view_layer.objects.active = _m
        try:
            bpy.ops.object.modifier_apply(modifier=_d.name)
            print('BAKE-DECIMATE', _m.name, len(_m.data.vertices))
        except Exception as e:
            print('BAKE-DECIMATE failed', _m.name, e)
            _m.modifiers.remove(_d)
        for md in _arm_mods: md.show_viewport = True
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
        smile = 0.55 + 0.3 * smoothstep(8.5, 9.5, t)
        brow = 0.4 + 0.6 * talk_amp(t, [(6.0, 8.5)])
        talk = talk_amp(t, [(6.0, 8.5)])
        blink_v = blink(t, 3.4, 0.7)
        wink = smoothstep(10.8, 11.0, t) * (1 - smoothstep(11.4, 11.8, t))
        # gaze: look around, at Adri 7-10 (to her left = +X side? Adri is at +X, Kiriko faces -Y, Adri to her left), camera final
        gaze_yaw = 0.35 * math.sin(t * 0.55) + 0.55 * smoothstep(3.0, 3.6, t) * (1 - smoothstep(5.8, 6.4, t))
        gaze_yaw *= (1 - smoothstep(8.5, 9.2, t))
        gaze_pitch = 0.08 * math.sin(t * 0.8 + 1.0) - 0.12 * smoothstep(10.2, 10.6, t) * (1 - smoothstep(12.2, 12.6, t))
        # right hand: gesture while talking 4.6-6.4, wave 10.4-12.4
        gest = smoothstep(6.4, 6.8, t) * (1 - smoothstep(8.0, 8.5, t))
        wave = smoothstep(9.2, 9.6, t) * (1 - smoothstep(10.6, 11.0, t))
        handR_t = Vector(HIPS_R).lerp(Vector((-0.34, -0.30, 1.22)), gest)
        handR_t = handR_t.lerp(Vector((-0.42, -0.10, 1.72)), wave)
        handL_t = Vector(HIPS_L)
        wave_osc = wave * 0.10 * math.sin(t * 9.0)
    else:
        sway = math.sin(t * 1.7 + 0.8)    # bouncier, bigger
        sway_amp, hip_shift, bounce = 0.075, 0.028, 0.010 * abs(math.sin(t * 3.4))
        head_tilt = -0.07 + 0.07 * math.sin(t * 0.9 + 2.0)
        smile = 0.75 + 0.25 * smoothstep(8.5, 9.5, t)
        brow = 0.6 + 0.5 * talk_amp(t, [(3.0, 6.0)]) + 0.3*math.sin(t*2.3)
        talk = talk_amp(t, [(3.0, 6.0), (9.0, 11.6)])
        blink_v = blink(t, 2.7, 0.0, double_at=11.7)
        wink = 0.0
        gaze_yaw = 0.4 * math.sin(t * 0.7 + 1.5) - 0.55 * smoothstep(6.0, 6.6, t) * (1 - smoothstep(8.3, 8.9, t)) + 0.85*math.sin((t-8.5)*1.9)*smoothstep(8.5,9.2,t)
        gaze_yaw *= (1 - smoothstep(12.5, 13.2, t))
        gaze_pitch = 0.10 * math.sin(t * 1.1) + 0.10 * smoothstep(10.2, 10.6, t) * (1 - smoothstep(12.2, 12.6, t))
        # both hands gesture while talking 7.4-9.6; arms out during turn 10.4-12.4
        gest = smoothstep(3.4, 3.9, t) * (1 - smoothstep(5.6, 6.1, t))
        turn = 0.0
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
        # expanded dials: viseme cycle (jaw+lip width), brow asymmetry, saccades
        vis = talk * (0.5 + 0.5 * math.sin(t * 7.3))
        set_loc(arm, B['lipL'], (0.010*smile - 0.006*vis, -0.004*vis, 0.007*smile))
        set_loc(arm, B['lipR'], (-0.010*smile + 0.006*vis, -0.004*vis, 0.007*smile))
        for bn in B['browL']:
            set_loc(arm, bn, (0, 0, 0.0045*brow + 0.0022*math.sin(t*1.7)))
        if girl == 'adri':
            curl = 0.35 + 0.45*talk*(0.5+0.5*math.sin(t*5.1)) + 0.2*math.sin(t*2.2)
            for side in ('L','R'):
                for f in ('index','middle','ring','pinky'):
                    for seg in (1,2,3):
                        set_rot_euler(arm, f'DEF-f_{f}.0{seg}.{side}', curl*(0.9 if seg==1 else 0.6), 0, 0)
                set_rot_euler(arm, f'DEF-thumb.01.{side}', curl*0.4, 0, 0)

        # arms via CCD to targets (offset by hip shift so hands ride hips)
        off = Vector((hip_shift * sway, 0, bounce))
        ccd_arm(arm, [B['shL'], B['foL']], B['handL'], handL_t + off, pole=Vector((0.55, 0.24, 1.16)) + off)
        ccd_arm(arm, [B['shR'], B['foR']], B['handR'], handR_t + off + Vector((wave_osc, 0, 0)), pole=Vector((-0.55, 0.24, 1.16)) + off)

# Adri turn yaw on armature objects (all copies) 10.3-12.6, outfit swap at back-facing ~11.45
def adri_turn_yaw(t):
    return 0.0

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


# ---- street backdrop: pastel Vice buildings (facade tex at metre scale), road, car
def box(name, loc, scale, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.active_object; o.name = name; o.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat: o.data.materials.append(mat)
    if bevel:
        mod = o.modifiers.new('bev','BEVEL'); mod.width = bevel; mod.segments = 2
    return o
def simple_mat(name, col, rough=0.85, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col,1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    return m
facade_img = bpy.data.images.load(os.path.expanduser('~/workspace/so-real-leonida-v4/work/tex/facade.png'))
for i,(bx,bw,bh,col) in enumerate([(-4.5,3.4,7,(0.95,0.72,0.66)),(-1.2,3.0,9,(0.62,0.85,0.90)),
                                   (1.9,3.2,8,(0.98,0.85,0.55)),(5.0,3.4,6,(0.78,0.70,0.92))]):
    m = bpy.data.materials.new(f'facade{i}'); m.use_nodes = True
    bsdf = m.node_tree.nodes['Principled BSDF']
    tex = m.node_tree.nodes.new('ShaderNodeTexImage'); tex.image = facade_img; tex.extension='REPEAT'
    mix = m.node_tree.nodes.new('ShaderNodeMixRGB'); mix.blend_type='MULTIPLY'; mix.inputs[0].default_value=1.0
    mix.inputs[2].default_value = (*col,1)
    m.node_tree.links.new(tex.outputs['Color'], mix.inputs[1])
    m.node_tree.links.new(mix.outputs['Color'], bsdf.inputs['Base Color'])
    b = box(f'building{i}', (bx, 4.6, bh/2), (bw, 1.6, bh), m)
    # metre-scale UVs on front face via box projection-ish: scale uv by size/12
    uv = b.data.uv_layers.active
    for loop in b.data.loops:
        u,v = uv.data[loop.index].uv; uv.data[loop.index].uv = (u*bw/4, v*bh/4)
box('sidewalk', (0, 1.55, 0.03), (16, 1.7, 0.06), simple_mat('conc',(0.62,0.63,0.65),0.95))
box('road', (0, 3.15, 0.015), (16, 1.6, 0.03), simple_mat('asph',(0.16,0.16,0.18),0.95))
for i in range(-4,5):
    box(f'lane{i}', (i*1.8, 3.15, 0.035), (0.9, 0.09, 0.01), simple_mat('lane',(0.95,0.85,0.4),0.8))
for px in (-3.4, 3.6):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.07, depth=3.2, location=(px,1.5,1.6))
    trunk = bpy.context.active_object; trunk.data.materials.append(simple_mat('trunk',(0.45,0.36,0.28),0.95))
    for k in range(7):
        bpy.ops.mesh.primitive_cone_add(radius1=0.16, radius2=0.01, depth=1.7,
            location=(px+0.75*math.cos(k*0.9), 1.5+0.75*math.sin(k*0.9), 3.45))
        fr = bpy.context.active_object
        fr.rotation_euler = (math.radians(72)*math.sin(k*0.9), -math.radians(72)*math.cos(k*0.9), 0)
        fr.data.materials.append(simple_mat('palm',(0.25,0.62,0.35),0.9))
# detailed car (authored; no GTA car mesh held - labelled in report)
car = bpy.data.objects.new('car_root', None); scene.collection.objects.link(car)
car_body_mat = simple_mat('carpaint',(0.75,0.12,0.18),0.35,0.4)
glass_mat = simple_mat('glass',(0.08,0.12,0.16),0.15,0.6)
tyre_mat = simple_mat('tyre',(0.05,0.05,0.05),0.95)
chrome_mat = simple_mat('chrome',(0.8,0.82,0.85),0.25,0.9)
def car_part(name, loc, scale, mat, bevel=0.04):
    o = box(name, loc, scale, mat, bevel); o.parent = car; return o
car_part('car_lower',(0,0,0.42),(4.6,1.85,0.55),car_body_mat,0.09)
car_part('car_cabin',(-0.15,0,0.92),(2.3,1.65,0.5),glass_mat,0.12)
car_part('car_roof',(-0.15,0,1.19),(2.0,1.55,0.07),car_body_mat,0.03)
car_part('car_bumper_f',(2.32,0,0.32),(0.18,1.8,0.28),chrome_mat,0.05)
car_part('car_bumper_r',(-2.32,0,0.32),(0.18,1.8,0.28),chrome_mat,0.05)
for sx in (-1,1):
    car_part(f'headlight{sx}',(2.28,sx*0.62,0.55),(0.1,0.42,0.16),simple_mat('hl',(1,0.95,0.8),0.3),0.03)
    car_part(f'taillight{sx}',(-2.28,sx*0.62,0.58),(0.1,0.42,0.14),simple_mat('tl',(0.9,0.05,0.05),0.3),0.03)
    car_part(f'mirror{sx}',(0.95,sx*0.98,0.95),(0.22,0.1,0.16),car_body_mat,0.03)
WHEELS=[]
for wx,wy in [(1.55,0.85),(1.55,-0.85),(-1.55,0.85),(-1.55,-0.85)]:
    bpy.ops.mesh.primitive_cylinder_add(radius=0.34, depth=0.24, location=(wx,wy,0.34))
    w = bpy.context.active_object; w.rotation_euler=(math.pi/2,0,0)
    w.data.materials.append(tyre_mat); w.parent=car; WHEELS.append(w)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.17, depth=0.26, location=(wx,wy,0.34))
    hub = bpy.context.active_object; hub.rotation_euler=(math.pi/2,0,0)
    hub.data.materials.append(chrome_mat); hub.parent=car; WHEELS.append(hub)
car.location = (-9, 3.15, 0.03)

cam_data = bpy.data.cameras.new('Cam')
cam = bpy.data.objects.new('Cam', cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
cam.location = (0, -3.55, 1.32)
cam.rotation_euler = (Vector((0, 0, 0.98)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam_data.lens = 42

scene.render.engine = os.environ.get('ENGINE','BLENDER_WORKBENCH')
scene.display.shading.light = 'STUDIO'
scene.display.shading.color_type = 'TEXTURE'
scene.display.shading.show_cavity = True
scene.display.shading.cavity_type = 'BOTH'
try:
    scene.eevee.taa_render_samples = 1
    scene.eevee.use_shadow = False
    scene.eevee.use_bloom = False
except Exception as e:
    print('eevee settings', e)
scene.render.resolution_x = 512
scene.render.resolution_y = 341
scene.render.resolution_percentage = 100
scene.render.fps = FPS
scene.render.use_simplify = True
scene.render.simplify_subdivision_render = 0
for _img in bpy.data.images:
    if max(_img.size) > 1024:
        _img.scale(1024, 1024)
scene.view_settings.view_transform = 'AgX'
scene.view_settings.exposure = -0.35
try:
 scene.cycles.samples=8; scene.cycles.use_denoising=False; scene.cycles.device='CPU'
except Exception: pass

def set_outfit(t):
    for m in PANTS_MESHES:
        m.hide_render = False

def pose_all(t):
    log('pose_all',t)
    set_meshes_hidden(True)
    pose_girl([KIR_ARM], KIR, t, 'kiriko')
    pose_girl(ADRI_ARMS, ADRI, t, 'adri')
    bpy.context.view_layer.update()
    _head_now = BODY_ARM.matrix_world @ BODY_ARM.pose.bones['DEF-spine.007'].matrix.copy()
    HAIR_RIG.matrix_world = _head_now @ HEAD_REST_WORLD.inverted() @ HAIR_REST_WORLD
    bpy.context.view_layer.update()
    # hair physics: velocity lag + wind gust, composed ON TOP of source chain
    # pose, amplitude grows down each chain (roots pinned at scalp)
    lag = 0.05 * math.sin(t * 1.7 - 0.9)
    wind = 0.035 * math.sin(t * 2.3) + 0.02 * math.sin(t * 5.7 + 1.3)
    for pb in HAIR_RIG.pose.bones:
        if pb.name.startswith('Hair_'):
            try: seg = int(pb.name.rsplit('_', 1)[1])
            except Exception: seg = 0
            amp = 0.25 + 0.30 * seg
            rest = pb.bone.matrix_local.to_3x3()
            R = (Matrix.Rotation((lag * 0.5 + wind) * amp, 3, 'Y')
                 @ Matrix.Rotation(lag * 0.8 * amp, 3, 'X'))
            dq = (rest.inverted() @ R @ rest).to_quaternion()
            pb.rotation_mode = 'QUATERNION'
            pb.rotation_quaternion = dq @ HAIR_SRC_POSE[pb.name]
    set_outfit(t)
    # car passes behind on road 0.5-7s, wheels roll
    cx = -9 + 18 * smoothstep(0.5, 7.0, t)
    car.location = (cx, 3.15, 0.03)
    for w in WHEELS:
        w.rotation_euler = (math.pi/2, 0, -cx/0.34)
    # camera: wide, push to Adri head close-up 8.2-9.4 for hair-attach proof
    k = smoothstep(8.2, 9.4, t)
    cam.location = Vector((0,-3.55,1.32)).lerp(Vector((0.55,-1.05,1.66)), k)
    look = Vector((0,0,0.98)).lerp(Vector((0.55,0,1.60)), k)
    cam.rotation_euler = (look - cam.location).to_track_quat('-Z','Y').to_euler()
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
elif MODE == 'stillone':
    _tag=os.environ.get('TAG','one')
    for _ts in os.environ.get('T','10.2').split(','):
        _t=float(_ts)
        pose_all(_t); set_meshes_hidden(False); bpy.context.view_layer.update()
        hair_gate(f'stillone t={_t}')
        scene.render.filepath=os.path.join(W,f'still-{_tag}-{_t}.png')
        bpy.ops.render.render(write_still=True)
        print('STILLONE',_tag,_t,flush=True)
elif MODE == 'still':
    import time
    for t, tag in [(1.5, 'idle'), (4.5, 'adritalk'), (7.2, 'kirtalk'), (10.2, 'hairclose'), (11.5, 'final')]:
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
    set_meshes_hidden(False)
    frames_dir = os.path.join(W, 'frames')
    os.makedirs(frames_dir, exist_ok=True)
    scene.render.image_settings.file_format = 'PNG'
    _fa=int(os.environ.get('FRAME_A','1')); _fb=int(os.environ.get('FRAME_B',str(NFRAMES)))
    for f in range(_fa, _fb + 1):
        t = (f - 1) / FPS
        pose_all(t)
        set_meshes_hidden(False)
        bpy.context.view_layer.update()
        if f % 12 == 1 or f == NFRAMES:
            dg = bpy.context.evaluated_depsgraph_get()
            ev = HAIR_MESH.evaluated_get(dg)
            vs = [ev.matrix_world @ v.co for v in list(ev.data.vertices)[::37]]
            top = max(v.z for v in vs)
            head_w = BODY_ARM.matrix_world @ BODY_ARM.pose.bones['DEF-spine.007'].matrix.translation
            log(f"HAIRMEASURE t={t:.2f} hair_top_z={top:.3f} head_z={head_w.z:.3f} gap_top_head={top-head_w.z:.3f} hair_cx={sum(v.x for v in vs)/len(vs):.3f} head_x={head_w.x:.3f}")
        scene.render.filepath = os.path.join(frames_dir, f'f_{f:04d}')
        bpy.ops.render.render(write_still=True)
        if f % 24 == 0:
            print(f'RENDERED {f}/{NFRAMES}', flush=True)
    print('RENDER DONE')
print('SCRIPT DONE', MODE)
