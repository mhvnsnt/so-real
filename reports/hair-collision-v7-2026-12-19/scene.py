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
W = os.path.expanduser(os.environ.get('WORKDIR','~/workspace/3d-show-casting/hair-collision-v7/work'))
FPS, DUR = int(os.environ.get('FPS','8')), 12.0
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
        _d = _m.modifiers.new('bake_decimate','DECIMATE'); _d.ratio = 0.40
        bpy.context.view_layer.objects.active = _m
        try:
            bpy.ops.object.modifier_apply(modifier=_d.name)
            print('BAKE-DECIMATE', _m.name, len(_m.data.vertices))
        except Exception as e:
            print('BAKE-DECIMATE failed', _m.name, e)
            _m.modifiers.remove(_d)
        for md in _arm_mods: md.show_viewport = True
# v7: decimate heavy Kiriko hair/brows (weights preserved) for 8fps sync
for _m in list(ALL_MESHES):
    if 'Kiriko Hair' in _m.name or 'Eyebrowns' in _m.name:
        _arm_mods=[md for md in _m.modifiers if md.type=='ARMATURE']
        for md in _arm_mods: md.show_viewport=False
        _d=_m.modifiers.new('bake_decimate','DECIMATE'); _d.ratio=0.35 if 'Hair' in _m.name else 0.30
        bpy.context.view_layer.objects.active=_m
        try:
            bpy.ops.object.modifier_apply(modifier=_d.name)
            print('BAKE-DECIMATE',_m.name,len(_m.data.vertices),flush=True)
        except Exception as e:
            print('BAKE-DECIMATE failed',_m.name,e); _m.modifiers.remove(_d)
        for md in _arm_mods: md.show_viewport=True
KIR_HAIR=[m for m in meshes(kir_objs) if 'Kiriko Hair' in m.name][0]
KIR_BODY=[m for m in meshes(kir_objs) if m.name=='Kiriko Mesh'][0]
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
scene.render.resolution_x = int(os.environ.get('RESX','384'))
scene.render.resolution_y = int(os.environ.get('RESY','256'))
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
 scene.cycles.samples=4; scene.cycles.use_denoising=False; scene.cycles.device='CPU'
except Exception: pass

def set_outfit(t):
    for m in PANTS_MESHES:
        m.hide_render = False

# ================= COLLISION SYSTEM (v6, industry method) =================
# Bone capsules/ellipsoids AUTO-FITTED to each girl's actual skin mesh
# (UE Physics Asset / PhysX / GTA RAGE ragdoll method), updated every frame
# from live bone transforms. Hair chain joints are constraint-projected out
# of body + clothes (expanded) + other character + environment colliders
# (XPBD/Jolt guide-strand method: roots pinned, thickness offset, iterate).
# Penetration is MEASURED against the real evaluated skin mesh via BVH.
COLLIDE = os.environ.get('COLLIDE','1') == '1'
HAIR_THICK = 0.012
COLL_STATS = {'frames':0,'joint_pen_before':0,'joint_pen_after':0,'max_pen_before':0.0,'max_pen_after':0.0,'corrections':0}
REGIONS=['face','scalp','shoulder','body','object']
def _region(label):
    if 'face_' in label or 'nose' in label: return 'face'
    if 'scalp' in label or label.endswith('_head'): return 'scalp'
    if any(k in label for k in ('shoulder','neck','clavicle','collar')): return 'shoulder'
    if label=='env': return 'object'
    return 'body'
REGION_STATS={r:{'before':0,'after':0,'max_before':0.0,'max_after':0.0} for r in REGIONS}
KIR_STATS={r:{'before':0,'after':0,'max_before':0.0,'max_after':0.0} for r in REGIONS}
KIR_STATS['frames']=0; KIR_STATS['moved']=0; KIR_STATS['max_move']=0.0
def _acc(stats,pens,when):
    for d,chain,i,p,target,label in pens:
        r=_region(label); stats[r][when]+=1
        stats[r]['max_'+when]=max(stats[r]['max_'+when],d)

def _seg_dist(p,a,b):
    ab=b-a; L2=ab.length_squared
    u=0.0 if L2<1e-12 else max(0.0,min(1.0,(p-a).dot(ab)/L2))
    q=a+ab*u; return (p-q).length, q

def _bone_world(arm,name):
    pb=arm.pose.bones[name]
    return arm.matrix_world @ pb.head, arm.matrix_world @ pb.tail

def _fit_colliders(arm, body_mesh, spec):
    """spec: (label, bone_a, bone_b_or_None, kind) kind capsule|ellipsoid.
    Radius/radii fitted from skin verts weighted to those bones (p97)."""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    ev=body_mesh.evaluated_get(dg)
    wv=[ev.matrix_world@v.co for v in ev.data.vertices]
    groups={g.name:g.index for g in body_mesh.vertex_groups}
    cols=[]
    for label,ba,bb,kind in spec:
        if ba not in arm.pose.bones: continue
        a,_=_bone_world(arm,ba)
        b=_bone_world(arm,bb)[0] if bb and bb in arm.pose.bones else _bone_world(arm,ba)[1]
        names=[ba]+([bb] if bb else [])
        idx=[groups[n] for n in names if n in groups]
        pts=[]
        for v in list(body_mesh.data.vertices)[::3]:
            w=sum(g.weight for g in v.groups if g.group in idx)
            if w>0.4: pts.append(wv[v.index])
        if len(pts)<20:
            print('COLLIDER fit skip (few verts)',label,len(pts)); continue
        if kind=='ellipsoid':
            lo=Vector((sorted(p[i] for p in pts)[int(len(pts)*0.02)] for i in range(3)))
            hi=Vector((sorted(p[i] for p in pts)[int(len(pts)*0.98)] for i in range(3)))
            ctr=(lo+hi)/2; radii=(hi-lo)/2
            radii=Vector((max(0.03,radii.x*0.92),max(0.03,radii.y*0.92),max(0.03,radii.z*0.95)))
            if 'chest' in label: radii=Vector((min(radii.x,0.185),min(radii.y,0.14),min(radii.z,0.17)))
            if 'pelvis' in label: radii=Vector((min(radii.x,0.19),min(radii.y,0.135),min(radii.z,0.16)))
            if 'head' in label: radii=Vector((min(radii.x,0.105),min(radii.y,0.115),min(radii.z,0.13)))
            cols.append(dict(label=label,kind=kind,arm=arm,ba=ba,bb=bb,
                             offset=ctr-(a+b)/2, radii=radii,
                             rest_rot=(arm.matrix_world@arm.pose.bones[ba].matrix).to_quaternion(),
                             nverts=len(pts)))
        else:
            ds=[]
            ab=b-a; L2=max(ab.length_squared,1e-9)
            for p in pts:
                u=(p-a).dot(ab)/L2
                if 0.02<u<0.98:
                    d=_seg_dist(p,a,b)[0]
                    if d<0.25: ds.append(d)
            ds.sort()
            r=ds[int(len(ds)*0.90)]*0.95 if ds else 0.05
            cap={'neck':0.062,'clavicle':0.055,'shoulder':0.075,'upperarm':0.068,'forearm':0.052,'thigh':0.115}
            cmax=next((v for k,v in cap.items() if k in label),0.12)
            r=max(0.028,min(cmax,r))
            cols.append(dict(label=label,kind=kind,arm=arm,ba=ba,bb=bb,radius=r,nverts=len(pts)))
        print('COLLIDER fitted',label,kind,'verts',len(pts),
              'r',round(cols[-1].get('radius',0),3) if kind=='capsule' else [round(v,3) for v in cols[-1]['radii']])
    return cols

ADRI_SPEC=[('adri_head','DEF-spine.007',None,'ellipsoid'),
 ('adri_neck','DEF-spine.006','DEF-spine.007','capsule'),
 ('adri_chest','DEF-spine.003','DEF-spine.005','ellipsoid'),
 ('adri_pelvis','DEF-spine','DEF-spine.002','ellipsoid'),
 ('adri_clavicleL','DEF-spine.006','DEF-shoulder.L','capsule'),
 ('adri_clavicleR','DEF-spine.006','DEF-shoulder.R','capsule'),
 ('adri_shoulderL','DEF-shoulder.L','DEF-upper_arm.L','capsule'),
 ('adri_shoulderR','DEF-shoulder.R','DEF-upper_arm.R','capsule'),
 ('adri_upperarmL','DEF-upper_arm.L','DEF-forearm.L','capsule'),
 ('adri_upperarmR','DEF-upper_arm.R','DEF-forearm.R','capsule'),
 ('adri_forearmL','DEF-forearm.L','DEF-hand.L','capsule'),
 ('adri_forearmR','DEF-forearm.R','DEF-hand.R','capsule'),
 ('adri_thighL','DEF-thigh.L','DEF-shin.L','capsule'),
 ('adri_thighR','DEF-thigh.R','DEF-shin.R','capsule')]
KIR_SPEC=[('kir_head','head',None,'ellipsoid'),
 ('kir_neck','neckLower','head','capsule'),
 ('kir_chest','chestLower','neckLower','ellipsoid'),
 ('kir_pelvis','hip','abdomenLower','ellipsoid'),
 ('kir_clavicleL','neckLower','lCollar','capsule'),
 ('kir_clavicleR','neckLower','rCollar','capsule'),
 ('kir_shoulderL','lCollar','lShldrBend','capsule'),
 ('kir_shoulderR','rCollar','rShldrBend','capsule'),
 ('kir_upperarmL','lShldrBend','lForearmBend','capsule'),
 ('kir_upperarmR','rShldrBend','rForearmBend','capsule'),
 ('kir_forearmL','lForearmBend','lHand','capsule'),
 ('kir_forearmR','rForearmBend','rHand','capsule'),
 ('kir_thighL','lThighBend','lShin','capsule'),
 ('kir_thighR','rThighBend','rShin','capsule')]
COLLIDERS=[]
def _face_colliders(arm, body_mesh, prefix, head_bone):
    """Face (forehead/cheeks/jaw/nose) + scalp ellipsoids fitted by partitioning
    head-weighted skin verts in rest world space (girl faces -Y). Anchored to
    head bone; source hair seat untouched, roots pinned in solver."""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    ev=body_mesh.evaluated_get(dg)
    wv=[ev.matrix_world@v.co for v in ev.data.vertices]
    groups={g.name:g.index for g in body_mesh.vertex_groups}
    gi=groups.get(head_bone)
    pts=[]
    for v in body_mesh.data.vertices:
        w=sum(g.weight for g in v.groups if g.group==gi)
        if w>0.5: pts.append(wv[v.index])
    if len(pts)<100:
        print('FACE fit skip',prefix,len(pts)); return []
    lo=Vector((sorted(p[i] for p in pts)[int(len(pts)*0.01)] for i in range(3)))
    hi=Vector((sorted(p[i] for p in pts)[int(len(pts)*0.99)] for i in range(3)))
    ctr=(lo+hi)/2
    print('FACE head ctr',[round(v,3) for v in ctr],'lo',[round(v,3) for v in lo],'hi',[round(v,3) for v in hi],'verts',len(pts),flush=True)
    a,b=_bone_world(arm,head_bone)
    rest_rot=(arm.matrix_world@arm.pose.bones[head_bone].matrix).to_quaternion()
    def mk(label,sel,shrink,thick,minr=0.018):
        if len(sel)<15:
            print('FACE part skip',label,len(sel)); return None
        l=Vector((sorted(p[i] for p in sel)[int(len(sel)*0.02)] for i in range(3)))
        h=Vector((sorted(p[i] for p in sel)[int(len(sel)*0.98)] for i in range(3)))
        c=(l+h)/2; r=(h-l)/2
        r=Vector((max(minr,r.x*shrink),max(minr,r.y*shrink),max(minr,r.z*shrink)))
        print('FACE fitted',label,'verts',len(sel),'ctr',[round(v,3) for v in c],'radii',[round(v,3) for v in r],flush=True)
        return dict(label=label,kind='ellipsoid',arm=arm,ba=head_bone,bb=None,
                    offset=c-(a+b)/2,radii=r,rest_rot=rest_rot,nverts=len(sel),thick=thick)
    out=[]
    parts=[
      (prefix+'_face_forehead',[p for p in pts if p.y<ctr.y-0.015 and p.z>ctr.z+0.035],0.94,0.006),
      (prefix+'_face_cheekL',[p for p in pts if p.y<ctr.y-0.010 and abs(p.z-ctr.z)<=0.05 and p.x>ctr.x+0.015],0.94,0.006),
      (prefix+'_face_cheekR',[p for p in pts if p.y<ctr.y-0.010 and abs(p.z-ctr.z)<=0.05 and p.x<ctr.x-0.015],0.94,0.006),
      (prefix+'_face_jaw',[p for p in pts if p.y<ctr.y-0.005 and p.z<ctr.z-0.045],0.94,0.006),
      (prefix+'_face_nose',[p for p in pts if abs(p.x-ctr.x)<0.028 and p.y<lo.y+0.035 and ctr.z-0.045<p.z<ctr.z+0.035],0.90,0.004),
      (prefix+'_scalp',[p for p in pts if p.z>ctr.z+0.015 or p.y>ctr.y+0.01],0.96,0.008),
    ]
    for label,sel,sh,tk in parts:
        c=mk(label,sel,sh,tk)
        if c: out.append(c)
    return out

def build_colliders():
    global COLLIDERS
    COLLIDERS=_fit_colliders(BODY_ARM, meshes(adri_body)[0], ADRI_SPEC)
    _km=[m for m in meshes(kir_objs) if 'Hair' not in m.name and 'Eyebrow' not in m.name and 'Eyelash' not in m.name][0]
    print('KIR meshes',[(m.name,len(m.data.vertices),len(m.vertex_groups)) for m in meshes(kir_objs)])
    print('KIR groups sample',[g.name for g in _km.vertex_groups][:30])
    COLLIDERS+=_fit_colliders(KIR_ARM, _km, KIR_SPEC)
    # clothes = expanded chest/pelvis/thigh colliders (fabric sits on skin)
    for c in list(COLLIDERS):
        if c['label'] in ('adri_chest','adri_pelvis','adri_thighL','adri_thighR'):
            cc=dict(c); cc['label']=c['label']+'_clothes'
            if cc['kind']=='ellipsoid': cc['radii']=cc['radii']+Vector((0.007,0.007,0.007))
            else: cc['radius']=cc['radius']+0.007
            COLLIDERS.append(cc)
    COLLIDERS+=_face_colliders(BODY_ARM, meshes(adri_body)[0], 'adri', 'DEF-spine.007')
    COLLIDERS+=_face_colliders(KIR_ARM, _km, 'kir', 'head')
    print('COLLIDERS total',len(COLLIDERS),[c['label'] for c in COLLIDERS],flush=True)

def _collider_now(c):
    arm=c['arm']; a,_=_bone_world(arm,c['ba'])
    b=_bone_world(arm,c['bb'])[0] if c['bb'] else _bone_world(arm,c['ba'])[1]
    if c['kind']=='capsule':
        return ('capsule',a,b,c['radius'],c.get('thick',HAIR_THICK))
    rot=(arm.matrix_world@arm.pose.bones[c['ba']].matrix).to_quaternion()
    delta=rot@c['rest_rot'].inverted()
    ctr=(a+b)/2+delta@c['offset']
    axes=[delta@Vector((1,0,0)),delta@Vector((0,1,0)),delta@Vector((0,0,1))]
    return ('ellipsoid',ctr,axes,c['radii'],c.get('thick',HAIR_THICK))

def _penetration(p,now):
    """return (depth, pushout_target) depth>0 means inside by depth (incl thickness)"""
    if now[0]=='capsule':
        _,a,b,r,tk=now; d,q=_seg_dist(p,a,b); need=r+tk
        if d>=need: return 0.0,None
        n=(p-q)/d if d>1e-6 else Vector((0,-1,0))
        return need-d, q+n*need
    _,ctr,axes,radii,tk=now
    local=Vector(((p-ctr).dot(axes[i]) for i in range(3)))
    rr=Vector((radii.x+tk,radii.y+tk,radii.z+tk))
    k=(local.x/rr.x)**2+(local.y/rr.y)**2+(local.z/rr.z)**2
    if k>=1.0: return 0.0,None
    s=1.0/math.sqrt(max(k,1e-9))
    surf_local=local*s
    target=ctr+axes[0]*surf_local.x+axes[1]*surf_local.y+axes[2]*surf_local.z
    return (target-p).length, target

ENV_AABBS=[('building',Vector((-8,3.8,0)),Vector((8,5.4,9.5))),
           ('sidewalk',Vector((-8,0.7,-0.1)),Vector((8,2.4,0.06)))]
def _env_penetration(p):
    if p.z<HAIR_THICK:
        return HAIR_THICK-p.z, Vector((p.x,p.y,HAIR_THICK))
    for label,lo,hi in ENV_AABBS:
        if lo.x<p.x<hi.x and lo.y<p.y<hi.y and lo.z<p.z<hi.z:
            # push out nearest face (front face -Y for buildings)
            return p.y-lo.y+HAIR_THICK, Vector((p.x,lo.y-HAIR_THICK,p.z))
    # car AABB (moving)
    cx,cy=car.location.x,car.location.y
    if abs(p.x-cx)<2.35 and abs(p.y-cy)<0.95 and p.z<1.25:
        return 1.25-p.z, Vector((p.x,p.y,1.25+HAIR_THICK))
    return 0.0,None

def _hair_chains():
    chains={}
    for pb in HAIR_RIG.pose.bones:
        if pb.name.startswith('Hair_'):
            base,seg=pb.name.rsplit('_',1)
            try: seg=int(seg)
            except Exception: seg=0
            chains.setdefault(base,[]).append((seg,pb.name))
    return [ [n for _,n in sorted(v)] for v in chains.values() if len(v)>1 ]
HAIR_CHAINS=None

def _joint_world(name):
    pb=HAIR_RIG.pose.bones[name]
    return HAIR_RIG.matrix_world @ pb.head
def _joint_tail_world(name):
    pb=HAIR_RIG.pose.bones[name]
    return HAIR_RIG.matrix_world @ pb.tail

def _rotate_hair_bone(name,pivot_w,joint_w,target_w):
    """Rotate hair pose bone about its head so joint moves toward target."""
    v1=joint_w-pivot_w; v2=target_w-pivot_w
    if v1.length<1e-6 or v2.length<1e-6: return False
    axis=v1.cross(v2)
    if axis.length<1e-8: return False
    angle=v1.angle(v2)
    if angle<1e-5: return False
    # world axis -> hair armature space axis
    Rinv=HAIR_RIG.matrix_world.to_3x3().inverted()
    axis_a=(Rinv@axis.normalized()).normalized()
    pb=HAIR_RIG.pose.bones[name]
    head=pb.head.copy()
    M=(Matrix.Translation(head)@Matrix.Rotation(angle,4,axis_a)
       @Matrix.Translation(-head)@pb.matrix)
    pb.matrix=M
    return True

def solve_hair_collision(t):
    global HAIR_CHAINS
    if HAIR_CHAINS is None:
        HAIR_CHAINS=_hair_chains()
        print('HAIR chains',len(HAIR_CHAINS),'bones',sum(len(c) for c in HAIR_CHAINS))
    bpy.context.view_layer.update()
    nows=[(c['label'],_collider_now(c)) for c in COLLIDERS]
    _bounds=[]
    for label,now in nows:
        if now[0]=='capsule':
            ctr=(now[1]+now[2])/2; rad=(now[1]-now[2]).length/2+now[3]+now[4]
        else:
            ctr=now[1]; rad=max(now[3])+now[4]
        _bounds.append((ctr,rad))
    def scan():
        pens=[]
        for chain in HAIR_CHAINS:
            for i,name in enumerate(chain):
                if i==0: continue  # root pinned at scalp (source seat)
                _jh=_joint_world(name); _jt=_joint_tail_world(name)
                for p in (_jh,(_jh+_jt)/2,_jt):
                    for (label,now),(bctr,brad) in zip(nows,_bounds):
                        if (p-bctr).length>brad: continue
                        # roots pinned (i=0 skipped): face enforced from seg1
                        # (strands rest/slide on face), scalp/head from seg2 so
                        # source seat is untouched; kiriko colliders = other girl
                        if ('_scalp' in label or label.endswith('_head')) and i<2: continue
                        d,target=_penetration(p,now)
                        if d>0.001: pens.append((d,chain,i,p.copy(),target,label))
                    d,target=_env_penetration(p)
                    if d>0.001: pens.append((d,chain,i,p.copy(),target,'env'))
        return pens
    before=scan()
    _acc(REGION_STATS,before,'before')
    COLL_STATS['frames']+=1
    COLL_STATS['joint_pen_before']+=len(before)
    if before: COLL_STATS['max_pen_before']=max(COLL_STATS['max_pen_before'],max(p[0] for p in before))
    if COLLIDE:
        for _pass in range(7):
            pens=scan()
            if not pens: break
            # deepest first, root->tip order preserved per chain by sorting seg asc within depth bands
            pens.sort(key=lambda x:-x[0])
            moved=0
            for d,chain,i,p,target,label in pens[:180]:
                pivot_name=chain[i-1]
                pivot=_joint_world(pivot_name)
                # recompute current joint point nearest stored p (head or tail of chain[i])
                cand=[_joint_world(chain[i]),_joint_tail_world(chain[i])]
                joint=min(cand,key=lambda q:(q-p).length)
                if _rotate_hair_bone(pivot_name,pivot,joint,target):
                    moved+=1; COLL_STATS['corrections']+=1
            bpy.context.view_layer.update()
            if moved==0: break
    after=scan()
    _acc(REGION_STATS,after,'after')
    COLL_STATS['joint_pen_after']+=len(after)
    if after: COLL_STATS['max_pen_after']=max(COLL_STATS['max_pen_after'],max(p[0] for p in after))
    if COLL_STATS['frames']%12==1:
        log(f"COLLIDE t={t:.2f} pen_before={len(before)} max_before={max([p[0] for p in before],default=0)*1000:.1f}mm pen_after={len(after)} max_after={max([p[0] for p in after],default=0)*1000:.1f}mm labels_after={sorted(set(p[5] for p in after))}")
    bpy.context.view_layer.update()

def measure_penetration_bvh(t):
    """Exact-ish gate: sampled verts vs evaluated skin/clothes mesh BVH, signed."""
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    def tree_of(mesh):
        ev=mesh.evaluated_get(dg)
        verts=[ev.matrix_world@v.co for v in ev.data.vertices]
        polys=[[v for v in p.vertices] for p in ev.data.polygons]
        return BVHTree.FromPolygons(verts,polys),verts
    def signed_inside(pts,tree):
        inside=0; worst=0.0; tot=0
        for p in pts:
            loc,norm,idx,dist=tree.find_nearest(p)
            if loc is None: continue
            tot+=1
            if (p-loc).dot(norm)<-0.002:
                inside+=1; worst=max(worst,dist)
        return inside,tot,worst
    body_tree,_=tree_of(meshes(adri_body)[0])
    hair_ev=HAIR_MESH.evaluated_get(dg)
    hair_pts=[hair_ev.matrix_world@v.co for v in list(hair_ev.data.vertices)[::23]]
    hi,ht,hw=signed_inside(hair_pts,body_tree)
    cloth_pts=[]
    for m in PANTS_MESHES:
        ev=m.evaluated_get(dg)
        cloth_pts+=[ev.matrix_world@v.co for v in list(ev.data.vertices)[::17]]
    ci,ct,cw=signed_inside(cloth_pts,body_tree)
    # hair vs clothes
    cloth_tree=None; hci=hct=0; hcw=0.0
    if PANTS_MESHES:
        # merge approx: test against each clothes mesh tree, count inside any
        trees=[tree_of(m)[0] for m in PANTS_MESHES]
        for p in hair_pts:
            hct+=1
            for tr in trees:
                loc,norm,idx,dist=tr.find_nearest(p)
                if loc is not None and (p-loc).dot(norm)<-0.002:
                    hci+=1; hcw=max(hcw,dist); break
    # feet vs ground, girls vs each other (bbox gap), car wheels vs road
    kir_ev=[m for m in meshes(kir_objs) if 'Hair' not in m.name and 'Eyebrow' not in m.name and 'Eyelash' not in m.name][0].evaluated_get(dg)
    kir_minz=min((kir_ev.matrix_world@v.co).z for v in list(kir_ev.data.vertices)[::31])
    body_ev=meshes(adri_body)[0].evaluated_get(dg)
    adri_minz=min((body_ev.matrix_world@v.co).z for v in list(body_ev.data.vertices)[::31])
    kir_body_tree,_=tree_of(KIR_BODY)
    kev=KIR_HAIR.evaluated_get(dg)
    kir_hair_pts=[kev.matrix_world@v.co for v in list(kev.data.vertices)[::17]]
    khi,kht,khw=signed_inside(kir_hair_pts,kir_body_tree)
    log(f"BVHGATE kir_hair_in_body {khi}/{kht} worst{khw*1000:.1f}mm")
    print(f"BVHGATE kir_hair_in_body {khi}/{kht} worst{khw*1000:.1f}mm",flush=True)
    log(f"BVHGATE t={t:.2f} hair_in_body {hi}/{ht} worst{hw*1000:.1f}mm clothes_in_body {ci}/{ct} worst{cw*1000:.1f}mm hair_in_clothes {hci}/{hct} worst{hcw*1000:.1f}mm adri_minz{adri_minz:.3f} kir_minz{kir_minz:.3f} car_x{car.location.x:.2f}")
    print(f"BVHGATE t={t:.2f} hair_in_body {hi}/{ht} worst{hw*1000:.1f}mm clothes_in_body {ci}/{ct} worst{cw*1000:.1f}mm hair_in_clothes {hci}/{hct} worst{hcw*1000:.1f}mm adri_minz{adri_minz:.3f} kir_minz{kir_minz:.3f}",flush=True)


# ================= KIRIKO HAIR VERTEX PUSH-OUT (v7) =================
# Kiriko teal hair has NO hair bones (head/body-weighted mesh, source seat
# untouched). Measured vertex push-out vs the same colliders in evaluated
# pose, written via a shape key, capped + neighbour-smoothed, scalp-root
# zone pinned. Plainly: not a strand sim.
import numpy as _np
KIR_HAIR_STATE={}
def _np_collider_depth(P, now):
    """P (n,3) -> depth (n,) >0 inside, target (n,3), margin (n,) outside dist approx"""
    if now[0]=='capsule':
        _,a,b,r,tk=now; a=_np.array(a); b=_np.array(b); need=r+tk
        ab=b-a; L2=max(float(ab@ab),1e-12)
        u=_np.clip(((P-a)@ab)/L2,0,1); q=a+_np.outer(u,ab)
        d=_np.linalg.norm(P-q,axis=1)
        n=_np.where(d[:,None]>1e-6,(P-q)/_np.maximum(d,1e-6)[:,None],_np.array([0,-1,0.0]))
        return need-d, q+n*need, d-need
    _,ctr,axes,radii,tk=now
    ctr=_np.array(ctr); A=_np.array([list(ax) for ax in axes])  # rows=axes
    rr=_np.array([radii.x+tk,radii.y+tk,radii.z+tk])
    local=(P-ctr)@A.T
    k=_np.sum((local/rr)**2,axis=1)
    sq=_np.sqrt(_np.maximum(k,1e-12))
    surf=local/sq[:,None]
    target=ctr+surf@A
    depth=_np.linalg.norm(target-P,axis=1)
    depth=_np.where(k<1.0,depth,-(sq-1.0)*rr.min())
    return depth, target, _np.maximum(0.0,-depth)

def _np_env_depth(P):
    depth=_np.full(len(P),-1.0); target=P.copy()
    m=P[:,2]<HAIR_THICK
    depth[m]=HAIR_THICK-P[m,2]; target[m,2]=HAIR_THICK
    for label,lo,hi in ENV_AABBS:
        m=(P[:,0]>lo.x)&(P[:,0]<hi.x)&(P[:,1]>lo.y)&(P[:,1]<hi.y)&(P[:,2]>lo.z)&(P[:,2]<hi.z)
        d=P[m,1]-lo.y+HAIR_THICK
        upd=m.copy(); idx=_np.where(m)[0][d>depth[m]]
        depth[idx]=P[idx,1]-lo.y+HAIR_THICK; target[idx,1]=lo.y-HAIR_THICK
    cx,cy=car.location.x,car.location.y
    m=(_np.abs(P[:,0]-cx)<2.35)&(_np.abs(P[:,1]-cy)<0.95)&(P[:,2]<1.25)
    idx=_np.where(m)[0][(1.25-P[m,2])>depth[m]]
    depth[idx]=1.25-P[idx,2]; target[idx,2]=1.25+HAIR_THICK
    return depth,target

def _kir_scan(P, nows):
    best=_np.full(len(P),-1.0); tgt=P.copy(); lab=_np.array(['']*len(P),dtype=object)
    for label,now in nows:
        if label in ('kir_head','kir_scalp') or (label.startswith('kir_face_') and label!='kir_face_jaw'):
            continue
        if label.startswith('adri_') and label not in ('adri_face_cheekL',):
            pass  # other character still a collider (cheap, numpy)
        d,t,_=_np_collider_depth(P,now)
        m=d>best; best[m]=d[m]; tgt[m]=t[m]; lab[m]=label
    d,t=_np_env_depth(P)
    m=d>best; best[m]=d[m]; tgt[m]=t[m]; lab[m]='env'
    return best,tgt,lab

def setup_kiriko_hair():
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    ev=KIR_HAIR.evaluated_get(dg)
    n=len(ev.data.vertices)
    arr=_np.empty(n*3,dtype=_np.float32); ev.data.vertices.foreach_get('co',arr)
    P=arr.reshape(n,3).astype(_np.float64)
    M=_np.array(KIR_HAIR.matrix_world)
    P=P@M[:3,:3].T+M[:3,3]
    nows=[(c['label'],_collider_now(c)) for c in COLLIDERS]
    # Cap/scalp-root pinned zone: verts inside Kiriko head/scalp/face
    # ellipsoids at rest are the hair cap interior, rigid with the head;
    # source seat untouched, never pushed. Push-out acts where relative
    # motion exists: neck/shoulders/body/jaw/environment/other girl.
    pinned=_np.zeros(n,dtype=bool); cap_face=0
    for lab,now in nows:
        if lab in ('kir_head','kir_scalp') or lab.startswith('kir_face_'):
            d,_,_=_np_collider_depth(P,now); pinned|=d>0.0
            if lab.startswith('kir_face_'): cap_face+=int((d>0.0).sum())
    print('KIRHAIR cap_interior_face_ellipsoid_verts_static',cap_face,flush=True)
    KIR_STATS['cap_face_static']=cap_face
    near=_np.zeros(n,dtype=bool)
    for label,now in nows:
        if label in ('kir_head','kir_scalp') or (label.startswith('kir_face_') and label!='kir_face_jaw'):
            continue
        d,_,margin=_np_collider_depth(P,now)
        near|=(d>0.0)|(margin<0.05)
    cand=_np.where(near & ~pinned)[0]
    print('KIRHAIR verts',n,'pinned_scalp_root',int(pinned.sum()),'candidates',len(cand),flush=True)
    # shape key
    if not KIR_HAIR.data.shape_keys:
        KIR_HAIR.shape_key_add(name='Basis')
    sk=KIR_HAIR.shape_key_add(name='COLLIDE'); sk.value=1.0
    base=_np.empty(n*3,dtype=_np.float32); sk.data.foreach_get('co',base)
    base=base.reshape(n,3).astype(_np.float64)
    # candidate adjacency for smoothing
    ne=len(KIR_HAIR.data.edges)
    ea=_np.empty(ne*2,dtype=_np.int32); KIR_HAIR.data.edges.foreach_get('vertices',ea)
    ea=ea.reshape(ne,2)
    pos=-_np.ones(n,dtype=_np.int64); pos[cand]=_np.arange(len(cand))
    m=(pos[ea[:,0]]>=0)&(pos[ea[:,1]]>=0)
    adj=pos[ea[m]]
    KIR_HAIR_STATE.update(cand=cand,base=base,sk=sk,adj=adj,prev=_np.array([],dtype=_np.int64),
                          Rinv=_np.linalg.inv(M[:3,:3]))
    print('KIRHAIR adj edges',len(adj),flush=True)

def solve_kiriko_hair(t):
    if not KIR_HAIR_STATE: return
    KIR_HAIR.hide_viewport=False  # evaluated mesh must refresh for push-out
    st=KIR_HAIR_STATE; cand=st['cand']; base=st['base']; sk=st['sk']
    # restore previous frame displacement
    if len(st['prev']):
        coords=_np.empty(len(base)*3,dtype=_np.float32); sk.data.foreach_get('co',coords)
        coords=coords.reshape(-1,3); coords[st['prev']]=base[st['prev']].astype(_np.float32)
        sk.data.foreach_set('co',coords.reshape(-1)); KIR_HAIR.data.update(); KIR_HAIR.update_tag()
    nows=[(c['label'],_collider_now(c)) for c in COLLIDERS]
    written=_np.array([],dtype=_np.int64)
    for it in range(2):
        bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
        ev=KIR_HAIR.evaluated_get(dg)
        arr=_np.empty(len(base)*3,dtype=_np.float32); ev.data.vertices.foreach_get('co',arr)
        Pall=arr.reshape(-1,3).astype(_np.float64)
        M=_np.array(KIR_HAIR.matrix_world); Pall=Pall@M[:3,:3].T+M[:3,3]
        P=Pall[cand]
        depth,tgt,lab=_kir_scan(P,nows)
        pen=depth>0.001
        if it==0:
            KIR_STATS['frames']+=1
            for r in REGIONS:
                m=pen&_np.array([_region(l)==r for l in lab])
                KIR_STATS[r]['before']+=int(m.sum())
                if m.any(): KIR_STATS[r]['max_before']=max(KIR_STATS[r]['max_before'],float(depth[m].max()))
            log(f"KIRHAIR t={t:.2f} pen_before={int(pen.sum())} max={float(depth.max())*1000 if len(depth) else 0:.1f}mm labels={sorted(set(lab[pen]))}")
        if not pen.any():
            if it==1: pass
            break
        delta=_np.zeros_like(P); delta[pen]=tgt[pen]-P[pen]
        ln=_np.linalg.norm(delta,axis=1); cap=0.030
        over=ln>cap; delta[over]*=(cap/ln[over])[:,None]
        # neighbour smoothing (falloff, anti-spike)
        if len(st['adj']):
            acc=_np.zeros_like(delta); cnt=_np.zeros(len(delta))
            _np.add.at(acc,st['adj'][:,0],delta[st['adj'][:,1]]); _np.add.at(cnt,st['adj'][:,0],1)
            _np.add.at(acc,st['adj'][:,1],delta[st['adj'][:,0]]); _np.add.at(cnt,st['adj'][:,1],1)
            avg=acc/_np.maximum(cnt,1)[:,None]
            delta=0.65*delta+0.35*avg
        move=_np.linalg.norm(delta,axis=1)>0.0005
        if not move.any(): break
        idx=cand[move]
        coords=_np.empty(len(base)*3,dtype=_np.float32); sk.data.foreach_get('co',coords)
        coords=coords.reshape(-1,3)
        dlocal=(st['Rinv']@delta[move].T).T
        coords[idx]=(coords[idx].astype(_np.float64)+dlocal).astype(_np.float32)
        sk.data.foreach_set('co',coords.reshape(-1)); KIR_HAIR.data.update(); KIR_HAIR.update_tag()
        written=_np.union1d(written,idx)
        KIR_STATS['moved']+=int(move.sum())
        KIR_STATS['max_move']=max(KIR_STATS['max_move'],float(_np.linalg.norm(delta,axis=1).max()))
    st['prev']=written
    # after scan
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    ev=KIR_HAIR.evaluated_get(dg)
    arr=_np.empty(len(base)*3,dtype=_np.float32); ev.data.vertices.foreach_get('co',arr)
    Pall=arr.reshape(-1,3).astype(_np.float64)
    M=_np.array(KIR_HAIR.matrix_world); Pall=Pall@M[:3,:3].T+M[:3,3]
    depth,tgt,lab=_kir_scan(Pall[cand],nows)
    pen=depth>0.001
    for r in REGIONS:
        m=pen&_np.array([_region(l)==r for l in lab])
        KIR_STATS[r]['after']+=int(m.sum())
        if m.any(): KIR_STATS[r]['max_after']=max(KIR_STATS[r]['max_after'],float(depth[m].max()))
    if KIR_STATS['frames']%12==1:
        log(f"KIRHAIR t={t:.2f} pen_after={int(pen.sum())} max_after={float(depth.max())*1000 if len(depth) else 0:.1f}mm labels_after={sorted(set(lab[pen]))}")
    bpy.context.view_layer.update()

build_colliders()
setup_kiriko_hair()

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
    lag = 0.08 * math.sin(t * 1.7 - 0.9)
    wind = 0.055 * math.sin(t * 2.3) + 0.03 * math.sin(t * 5.7 + 1.3) + 0.05*math.sin(t*0.9)*smoothstep(8.5,9.5,t)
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
    # car passes behind on road 0.5-7s, wheels roll (set BEFORE collision
    # solve so moving-car collider is at this frame's position)
    cx = -9 + 18 * smoothstep(0.5, 7.0, t)
    car.location = (cx, 3.15, 0.03)
    for w in WHEELS:
        w.rotation_euler = (math.pi/2, 0, -cx/0.34)
    bpy.context.view_layer.update()
    solve_hair_collision(t)
    solve_kiriko_hair(t)
    set_outfit(t)
    # camera: wide, push to Adri head close-up 8.2-9.4 for hair-attach proof
    k = smoothstep(8.2, 9.2, t) * (1 - smoothstep(9.9, 10.5, t))
    k2 = smoothstep(9.9, 10.7, t) * (1 - smoothstep(11.3, 12.0, t))
    cam.location = Vector((0,-3.55,1.32)).lerp(Vector((0.55,-1.02,1.64)), k)
    cam.location = cam.location.lerp(Vector((-0.55,-1.02,1.70)), k2)
    look = Vector((0,0,0.98)).lerp(Vector((0.55,0,1.58)), k)
    look = look.lerp(Vector((-0.55,0,1.64)), k2)
    _cam_env=os.environ.get('CAM','')
    if _cam_env=='side':
        cam.location=Vector((2.6,-1.4,1.55)); look=Vector((0.2,0,1.35))
    elif _cam_env=='kirclose':
        cam.location=Vector((-0.55,-1.02,1.70)); look=Vector((-0.55,0,1.64))
    elif _cam_env=='adriclose':
        cam.location=Vector((0.55,-1.02,1.64)); look=Vector((0.55,0,1.58))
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
        hair_gate(f'stillone t={_t}'); measure_penetration_bvh(_t); print('COLL_STATS',COLL_STATS,flush=True); print('REGION_STATS',REGION_STATS,flush=True); print('KIR_STATS',KIR_STATS,flush=True)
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
        if f % 24 == 1 and os.environ.get('BVH')=='1':
            measure_penetration_bvh(t)
        if f % 24 == 0:
            print(f'RENDERED {f}/{NFRAMES}', flush=True)
    print('COLL_STATS',COLL_STATS,flush=True); print('REGION_STATS',REGION_STATS,flush=True); print('KIR_STATS',KIR_STATS,flush=True)
    log('COLL_STATS',COLL_STATS); log('REGION_STATS',REGION_STATS); log('KIR_STATS',KIR_STATS)
    import json as _json
    with open(os.path.join(W,f"stats-{_fa}-{_fb}.json"),'w') as _f:
        _json.dump({'coll':COLL_STATS,'regions':REGION_STATS,'kiriko':KIR_STATS},_f,indent=1)
    print('RENDER DONE')
print('SCRIPT DONE', MODE)
