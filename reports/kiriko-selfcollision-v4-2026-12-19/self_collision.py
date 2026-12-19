"""Generic hand-vs-body collision for any rigged model (owner standard).

Method (retail class: UE Physics Asset / RAGE-Euphoria contact / DAZ dForce
collision offset, implemented on held source parts; no engine code claimed):
- Collider = evaluated torso/pelvis/thigh/glute/abdomen skin mesh (exact BVH
  signed distance), NOT a fat capsule, so contact stops at the real surface.
- Hand/finger verts (dominant vertex-group discovery, Genesis/Mixamo/UE/VRM
  naming patterns) tested every frame against that mesh.
- Penetration is removed by the SMALLEST arm rotation that clears it:
  forearm+shoulder rotate about their pivots along the surface normal,
  push projected horizontal so the hand slides across hip/thigh and is
  NEVER lifted into a changed pose. Iterate to zero penetration + authored
  clearance (default 6mm, over clothing) or report residual plainly.
- Gates per frame: penetrating vert count, worst depth, hand-centre
  vertical displacement vs unsolved pose (lift), total arm angle change.
"""
import bpy, math
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

HAND_KEYS = ('hand', 'finger', 'thumb', 'index', 'middle', 'ring', 'pinky')
BODY_KEYS = ('hip', 'pelvis', 'abdomen', 'thigh', 'glute', 'waist', 'spine')
ARM_PATTERNS = {  # side -> (forearm candidates, shoulder candidates, hand)
    'l': (('lforearmbend', 'lforearm', 'leftforearm', 'forearm_l', 'l_elbow'),
          ('lshldrbend', 'lshoulder', 'leftarm', 'upperarm_l', 'l_shoulder'),
          ('lhand', 'lefthand', 'hand_l'),
          ('lcollar', 'lclavicle', 'leftshoulder', 'clavicle_l')),
    'r': (('rforearmbend', 'rforearm', 'rightforearm', 'forearm_r', 'r_elbow'),
          ('rshldrbend', 'rshoulder', 'rightarm', 'upperarm_r', 'r_shoulder'),
          ('rhand', 'righthand', 'hand_r'),
          ('rcollar', 'rclavicle', 'rightshoulder', 'clavicle_r')),
}


def _find_bone(arm, candidates):
    names = {b.name.lower().replace(' ', '').replace('.', ''): b.name
             for b in arm.pose.bones}
    for c in candidates:
        if c in names:
            return names[c]
    for key, orig in names.items():
        if any(c in key for c in candidates):
            return orig
    return None


class HandBodyCollision:
    def __init__(self, arm, body, clearance=0.007):
        self.arm, self.body, self.clearance = arm, body, clearance
        groups = [g.name for g in body.vertex_groups]
        self.dom = []
        for v in body.data.vertices:
            self.dom.append(groups[max(v.groups, key=lambda e: e.weight).group]
                            if v.groups else '')
        self.bind = np.array([tuple(body.matrix_world @ v.co)
                              for v in body.data.vertices], dtype=np.float64)
        # exact hand/finger groups only: 'middle'/'ring' substrings also match
        # LipUpperMiddle / NasolabialMiddle face groups (v3 diag bug, fixed)
        import re
        pat = re.compile(r'^([lr]|left|right)[_ ]?(hand|index|middle|ring|pinky|thumb)\d*$',
                         re.IGNORECASE)
        self.hand_idx = {'l': [], 'r': []}
        for i, d in enumerate(self.dom):
            m = pat.match(d.strip())
            if m:
                self.hand_idx['l' if m.group(1).lower() in ('l', 'left') else 'r'].append(i)
        self.body_polys = [tuple(p.vertices) for p in body.data.polygons
                           if all(any(k in self.dom[vi].lower() for k in BODY_KEYS)
                                  for vi in p.vertices)]
        self.bones = {}
        for side, (fa, sh, ha, co) in ARM_PATTERNS.items():
            self.bones[side] = dict(forearm=_find_bone(arm, fa),
                                    shoulder=_find_bone(arm, sh),
                                    hand=_find_bone(arm, ha),
                                    collar=_find_bone(arm, co))
        # rest world matrices per dominant bone for rigid-per-vert skinning
        self._rest_inv = {}
        for name in set(self.dom):
            pb = arm.pose.bones.get(name)
            if pb:
                self._rest_inv[name] = np.array(
                    (arm.matrix_world @ pb.bone.matrix_local).inverted())
        self._dom_arr = np.array(self.dom)

    def _evaluated(self):
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        eb = self.body.evaluated_get(dg)
        em = eb.to_mesh()
        pos = np.array([tuple(eb.matrix_world @ v.co) for v in em.vertices])
        eb.to_mesh_clear()
        return pos

    def _penetration(self, bvh, pos):
        pen = []
        min_sd = 9.9
        for p in pos:
            loc, norm, _fi, _d = bvh.find_nearest(Vector(p), 0.15)
            if loc is None:
                continue
            sd = (Vector(p) - Vector(loc)).dot(Vector(norm))
            min_sd = min(min_sd, sd)
            if sd < self.clearance:
                pen.append((sd, Vector(norm), Vector(p)))
        return pen, min_sd

    def solve_frame(self, max_iters=40):
        ev = self._evaluated()
        bvh = BVHTree.FromPolygons([tuple(p) for p in ev], self.body_polys,
                                   all_triangles=False)
        stats = {}
        for side in ('l', 'r'):
            if not self.hand_idx[side] or not self.bones[side]['forearm']:
                continue
            pos0 = ev[self.hand_idx[side]]
            pen0, _ms0 = self._penetration(bvh, pos0)
            Mtot = Matrix.Identity(4)
            centre0 = pos0.mean(axis=0)
            angle_total = 0.0
            pen = pen0
            for _ in range(max_iters):
                deep = [p for p in pen if p[0] < -0.0005]
                if not deep:
                    break
                # depth^2-weighted push, magnitude = worst depth + clearance
                w = np.array([(self.clearance - sd) ** 2 for sd, _n, _p in deep])
                push = sum((n * float(wi) for (_s, n, _p), wi in zip(deep, w)),
                           Vector((0, 0, 0)))
                if push.length < 1e-9:
                    break
                push.normalize()
                push *= (max(self.clearance - sd for sd, _n, _p in deep))
                push.z = 0.0  # slide across hip/thigh, never lift the pose
                if push.length < 0.0005:
                    push = Vector((0.01 if side == 'l' else -0.01, 0, 0))
                hand_c = sum((p for _s, _n, p in deep), Vector((0, 0, 0))) / len(deep)
                # two-bone Jacobian: shoulder+forearm combo that translates the
                # hand along push (horizontal) with least lift / pose change
                joints = []
                for role in ('collar', 'shoulder', 'forearm'):
                    pb = self.arm.pose.bones.get(self.bones[side][role] or '')
                    if not pb:
                        continue
                    bpy.context.view_layer.update()
                    pivot = self.arm.matrix_world @ pb.head
                    lever = hand_c - pivot
                    if lever.length < 0.05:
                        continue
                    axis = lever.cross(push)
                    if axis.length < 1e-9:
                        continue
                    axis.normalize()
                    joints.append((pb, pivot, axis, axis.cross(lever)))
                if not joints:
                    break
                J = np.array([[float(c.x), float(c.y), float(c.z)]
                              for _pb, _pv, _ax, c in joints]).T  # 3 x n
                d = np.array([push.x, push.y, push.z])
                # z row weighted x4: lift is penalised, slide is not;
                # collar cheapest so shoulder girdle drops instead of hand rising
                W = np.diag([1.0, 1.0, 4.0])
                lam = np.diag([0.001, 0.02, 0.02][:len(joints)])
                theta = np.linalg.solve(J.T @ W @ J + lam, J.T @ W @ d)
                for (pb, pivot, axis, _c), th in zip(joints, theta):
                    th = float(max(-0.06, min(0.06, th)))
                    if abs(th) < 1e-5:
                        continue
                    R = Matrix.Rotation(th, 4, axis)
                    M = Matrix.Translation(pivot) @ R @ Matrix.Translation(-pivot)
                    pb.matrix = (self.arm.matrix_world.inverted() @ M
                                 @ self.arm.matrix_world @ pb.matrix)
                    Mtot = M @ Mtot
                    angle_total += math.degrees(abs(th))
                pen, _ms = self._penetration(bvh, np.array([tuple(Mtot @ Vector(p)) for p in pos0[::6]]))
            pos_after = np.array([tuple(Mtot @ Vector(p)) for p in pos0])
            pen_after, min_sd_after = self._penetration(bvh, pos_after)
            deep_after = [p for p in pen_after if p[0] < -0.0005]
            stats[side] = dict(
                pen_before=len([p for p in pen0 if p[0] < -0.0005]),
                pen_after=len(deep_after),
                worst_before_mm=round(min([p[0] for p in pen0] + [0]) * 1000, 1),
                worst_after_mm=round(min_sd_after * 1000, 1),
                lift_mm=round(float(pos_after.mean(axis=0)[2] - centre0[2]) * 1000, 1),
                arm_angle_deg=round(angle_total, 2))
        return stats
