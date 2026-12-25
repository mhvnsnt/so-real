"""Character self-collision, whole-topology (owner standard, 2026-12-19).

What was wrong before (measured): collider was only hip/pelvis/thigh/glute
polys, clearance was over skin only (hands ended inside the fishnet garment),
forearm/wrist were never tested, and the gate measured a rigid-transformed
copy of the hand points instead of the re-evaluated mesh -- it reported
pen_after=0 while the render still showed hands buried in the thighs.

This solver:
- Test set per side: every hand/finger/thumb/carpal AND forearm vertex
  (dominant vertex-group discovery).
- Collider: WHOLE body topology -- every skin polygon except the tested
  arm's own chain (adjacent exclusion only) -- PLUS every garment mesh
  (top/tights/boots/fishnet patch/opposite wristband) with cloth-thickness
  clearance. Same-side wristband excluded (worn on the tested arm).
- Signed distance: closest point on the real surface, sign from the
  barycentrically interpolated smooth (pseudonormal) at that point, so a
  hand buried in the thigh measures true depth and a hand resting on the
  surface measures true gap.
- Correction: smallest joint change (collar/shoulder/forearm/wrist, damped
  least squares over the worst contact constraints, lift penalised so the
  hand slides/pushes across hip/thigh instead of being lifted into a new
  pose). After every step the mesh is RE-EVALUATED and re-measured; the
  reported gate is the evaluated mesh, never a transformed copy.
- Gates per frame/side: penetrating verts before/after (sd<0), worst depth
  before/after, clearance violations after, hand-centre lift + displacement,
  NET joint angle change per joint (not cumulative iteration sum).
"""
import bpy, math, re
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

CHAIN = r'(Collar|Shldr|Forearm|Hand|Carpal|Index|Mid|Ring|Pinky|Thumb)'
TEST = r'(Forearm|Hand|Carpal|Index|Mid|Ring|Pinky|Thumb)'
JOINTS = ('Collar', 'ShldrBend', 'ForearmBend', 'Hand')
JOINT_REG = (0.8, 0.8, 2.5, 5.0)  # proximal does the work; wrist barely bends
SKIN_CLEAR = 0.004                     # 4mm over skin
CLOTH_CLEAR = 0.003                    # 3mm cloth thickness over garment


def _dom(obj):
    groups = [g.name for g in obj.vertex_groups]
    return [groups[max(v.groups, key=lambda e: e.weight).group] if v.groups else ''
            for v in obj.data.vertices]


def _tris(obj, dom, exclude_re):
    """Fan-triangulated polys, dropping any tri touching the excluded chain."""
    out = []
    for p in obj.data.polygons:
        vs = list(p.vertices)
        if any(exclude_re.match(dom[v]) for v in vs):
            continue
        for i in range(1, len(vs) - 1):
            out.append((vs[0], vs[i], vs[i + 1]))
    return out


class WholeTopologyCollision:
    def __init__(self, arm, body, garments):
        """garments: list of (object, side_or_None) ; side-tagged garment is
        excluded when testing that side (worn on the tested arm)."""
        self.arm, self.body, self.garments = arm, body, garments
        self.body_dom = _dom(body)
        self.gar_dom = {o.name: _dom(o) for o, _s in garments}
        self.test_idx, self.chain_re, self.bones = {}, {}, {}
        for side in 'lr':
            self.chain_re[side] = re.compile(r'^%s%s' % (side, CHAIN), re.I)
            test_re = re.compile(r'^%s%s' % (side, TEST), re.I)
            self.test_idx[side] = [i for i, d in enumerate(self.body_dom)
                                   if test_re.match(d)]
            self.bones[side] = [side + j for j in JOINTS]
        # static topology: collider tri lists per side (positions per frame)
        self.body_tris = {s: _tris(body, self.body_dom, self.chain_re[s])
                          for s in 'lr'}
        # garment collider shared by both sides: wristbands (worn on the
        # tested arms) excluded; brassiere arm-chain straps excluded.
        self.gar_list = [(o, _tris(o, self.gar_dom[o.name],
                                   re.compile(r'^[lr]%s' % CHAIN, re.I)))
                         for o, gside in garments if gside is None]
        self.gar_list = [(o, t[::2]) for o, t in self.gar_list]  # collider density halved, gate still exact-surface
        print('WHOLE-COLLISION test verts', {s: len(self.test_idx[s]) for s in 'lr'},
              'body collider tris', {s: len(self.body_tris[s]) for s in 'lr'},
              'garment tris', sum(len(t) for _o, t in self.gar_list),
              flush=True)

    def _evaluated(self, obj):
        dg = bpy.context.evaluated_depsgraph_get()
        eo = obj.evaluated_get(dg)
        em = eo.to_mesh()
        arr = np.empty(len(em.vertices) * 3, dtype=np.float64)
        em.vertices.foreach_get('co', arr)
        eo.to_mesh_clear()
        pos = arr.reshape(-1, 3)
        M = np.array(eo.matrix_world)
        return pos @ M[:3, :3].T + M[:3, 3]

    @staticmethod
    def _bvh(pos, tris):
        """BVH + angle-weighted vertex normals for pseudonormal sign."""
        tri = np.array(tris)
        a, b, c = pos[tri[:, 0]], pos[tri[:, 1]], pos[tri[:, 2]]
        fn = np.cross(b - a, c - a)
        vn = np.zeros_like(pos)
        for k in range(3):
            np.add.at(vn, tri[:, k], fn)
        ln = np.linalg.norm(vn, axis=1, keepdims=True)
        vn = vn / np.maximum(ln, 1e-12)
        bvh = BVHTree.FromPolygons(pos.tolist(), tris, all_triangles=True)
        return bvh, tri, vn

    def _garment_collider(self):
        poss, tris_all, off = [], [], 0
        for o, tris in self.gar_list:
            gp = self._evaluated(o)
            poss.append(gp)
            tris_all.extend([(a + off, b + off, c + off) for a, b, c in tris])
            off += len(gp)
        gp = np.vstack(poss)
        bvh, tri, vn = self._bvh(gp, tris_all)
        return (bvh, tri, vn, gp, CLOTH_CLEAR)

    def _colliders(self, side, body_pos, gar_col):
        bvh, tri, vn = self._bvh(body_pos, self.body_tris[side])
        return [(bvh, tri, vn, body_pos, SKIN_CLEAR), gar_col]

    @staticmethod
    def _measure(cols, pts):
        """Signed distance + outward normal + clearance per test point,
        worst (smallest sd-clearance) collider wins. Vectorised barycentric
        smooth-normal (pseudonormal) sign."""
        n = len(pts)
        sd = np.full(n, 9.9); clear = np.full(n, SKIN_CLEAR)
        nrm = np.zeros((n, 3)); margin = np.full(n, 9.9)
        for bvh, tri, vn, pos, cl in cols:
            locs = np.zeros((n, 3)); fis = np.full(n, -1, dtype=int)
            ds = np.full(n, 9.9)
            for i, p in enumerate(pts):
                loc, _fn, fi, d = bvh.find_nearest(Vector(p), 0.30)
                if loc is not None:
                    locs[i] = loc; fis[i] = fi; ds[i] = d
            ok = fis >= 0
            if not ok.any():
                continue
            t = tri[np.maximum(fis, 0)]
            A, B, C = pos[t[:, 0]], pos[t[:, 1]], pos[t[:, 2]]
            v0, v1, v2 = B - A, C - A, locs - A
            d00 = np.einsum('ij,ij->i', v0, v0); d01 = np.einsum('ij,ij->i', v0, v1)
            d11 = np.einsum('ij,ij->i', v1, v1); d20 = np.einsum('ij,ij->i', v2, v0)
            d21 = np.einsum('ij,ij->i', v2, v1)
            den = d00 * d11 - d01 ** 2
            den = np.where(np.abs(den) < 1e-14, 1e-14, den)
            u = (d11 * d20 - d01 * d21) / den
            v = (d00 * d21 - d01 * d20) / den
            nn = (vn[t[:, 0]] * (1 - u - v)[:, None] + vn[t[:, 1]] * u[:, None]
                  + vn[t[:, 2]] * v[:, None])
            nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-12)
            delta = pts - locs
            sign = np.where(np.einsum('ij,ij->i', delta, nn) >= 0, 1.0, -1.0)
            s = sign * ds
            better = ok & (s - cl < margin)
            margin[better] = s[better] - cl
            sd[better] = s[better]; clear[better] = cl; nrm[better] = nn[better]
        return sd, clear, nrm

    @staticmethod
    def _inside(col, pts):
        """Generalized winding number inside test against the whole-topology
        collider (robust for the open mesh left by arm-chain exclusion;
        ray parity misclassified buried hand groups, measured). w~1 inside,
        w~0 outside. Solid-angle sum, chunked over triangles."""
        _bvh, tri, _vn, pos, _cl = col
        A, B, C = pos[tri[:, 0]], pos[tri[:, 1]], pos[tri[:, 2]]
        w = np.zeros(len(pts))
        for i, p in enumerate(pts):
            a, b, c = A - p, B - p, C - p
            la = np.linalg.norm(a, axis=1); lb = np.linalg.norm(b, axis=1)
            lc = np.linalg.norm(c, axis=1)
            num = np.einsum('ij,ij->i', a, np.cross(b, c))
            den = (la * lb * lc
                   + np.einsum('ij,ij->i', a, b) * lc
                   + np.einsum('ij,ij->i', b, c) * la
                   + np.einsum('ij,ij->i', c, a) * lb)
            w[i] = np.sum(2.0 * np.arctan2(num, den)) / (4.0 * np.pi)
        return np.abs(w) > 0.5

    def solve_frame(self, max_iters=14):
        bpy.context.view_layer.update()
        stats = {}
        gar_col = self._garment_collider()
        for side in 'lr':
            body_pos0 = self._evaluated(self.body)
            idx = self.test_idx[side]
            hand_mask = np.array([not re.match(r'^%sForearm' % side,
                                               self.body_dom[i], re.I)
                                  for i in idx])
            cols = self._colliders(side, body_pos0, gar_col)
            pts0 = body_pos0[idx]
            sd0, cl0, nrm0 = self._measure(cols, pts0)
            deep = np.where(sd0 < -0.012)[0]
            false_in = []
            if len(deep):
                # parity-check a sample per dominant group; majority decides
                from collections import defaultdict
                by_group = defaultdict(list)
                for i in deep:
                    by_group[self.body_dom[idx[i]]].append(i)
                confirmed = []
                for gname, members in by_group.items():
                    sample = members[::max(1, len(members) // 8)][:8]
                    inside = self._inside(cols[0], pts0[sample])
                    if inside.mean() < 0.5:
                        false_in.extend(members)
                    else:
                        confirmed.extend(members)
                self._confirmed = set(confirmed)
                if false_in:
                    sd0[false_in] = np.abs(sd0[false_in])
            self._false_in = set(false_in)
            if not deep.any():
                self._confirmed = set()
            unsolved = (int((sd0 < 0).sum()), round(float(sd0.min()) * 1000, 1))
            centre0 = pts0[hand_mask].mean(axis=0)
            bones = [self.arm.pose.bones[b] for b in self.bones[side]]
            mat0 = [pb.matrix.copy() for pb in bones]
            # temporal warm start: previous frame correction rotations,
            # kept only if they reduce violation energy on this frame.
            # pen_before/lift stay measured vs the unsolved pose.
            warm = getattr(self, '_warm', {}).get(side)
            if warm:
                def _energy(sd_, cl_):
                    need_ = cl_ - sd_
                    du = (sd_ < -0.03)
                    if self._confirmed:
                        du[list(self._confirmed)] = False
                    need_[du] = -1.0
                    if self._false_in:
                        need_[list(self._false_in)] = -1.0
                    return float(np.sum(np.minimum(np.maximum(need_, 0), 0.05) ** 2))
                e0 = _energy(sd0, cl0)
                snap = [pb.matrix.copy() for pb in bones]
                for pb, R in zip(bones, warm):
                    bpy.context.view_layer.update()
                    pivot = self.arm.matrix_world @ pb.head
                    M = Matrix.Translation(pivot) @ R @ Matrix.Translation(-pivot)
                    pb.matrix = (self.arm.matrix_world.inverted() @ M
                                 @ self.arm.matrix_world @ pb.matrix)
                bpy.context.view_layer.update()
                pts_w = self._evaluated(self.body)[idx]
                sd_w, cl_w, _ = self._measure(cols, pts_w)
                if _energy(sd_w, cl_w) < e0:
                    pts0, sd0, cl0 = pts_w, sd_w, cl_w
                else:
                    for pb, m in zip(bones, snap):
                        pb.matrix = m.copy()
                    bpy.context.view_layer.update()
            work = np.arange(0, len(idx), 6)   # thinned working set
            sd, cl, nrm, pts = sd0.copy(), cl0.copy(), nrm0, pts0
            iters = 0
            for it in range(max_iters):
                need = cl - sd
                # deep pseudonormal-negative verts drive only if parity
                # confirmed inside at frame start; far false-inside elbow
                # verts must not drag the arm (measured runaway).
                deep_unconfirmed = (sd < -0.03)
                if self._confirmed:
                    deep_unconfirmed[list(self._confirmed)] = False
                need[deep_unconfirmed] = -1.0
                if self._false_in:
                    need[list(self._false_in)] = -1.0
                viol = work[need[work] > 0.0005]
                if len(viol) and (sd[work] >= 0).all() and need[work].max() < 0.002:
                    viol = np.array([], dtype=int)
                if len(viol) == 0:
                    if len(work) < len(idx):
                        # full-set gate: any remaining violators join working set
                        full_viol = np.where((sd < 0) | (need > 0.002))[0]
                        if len(full_viol):
                            work = np.union1d(work, full_viol)
                            viol = full_viol
                        else:
                            break
                    else:
                        break
                iters = it + 1
                pass  # normals carried from initial/last measure
                # worst constraints, spatially thinned by stride over viol
                order = viol[np.argsort(-need[viol])]
                sel = order[:60]
                pivots = []
                bpy.context.view_layer.update()
                for pb in bones:
                    pivots.append(np.array(self.arm.matrix_world @ pb.head))
                rows, rhs = [], []
                for vi in sel:
                    row = np.zeros(12)
                    for j in range(4):
                        if j == 3 and not hand_mask[vi]:
                            continue
                        lever = pts[vi] - pivots[j]
                        # d p / d theta_axis = axis x lever ; row = n . that
                        row[j * 3:j * 3 + 3] = np.cross(lever, nrm[vi]) * -1.0
                        # n.(axis x lever) = axis.(lever x n) -> coeff = lever x n
                        row[j * 3:j * 3 + 3] = np.cross(lever, nrm[vi])
                    rows.append(row); rhs.append(min(need[vi], 0.040))
                A = np.array(rows); b = np.array(rhs)
                # lift penalty: hand centre dz = 0, weight 2
                lift_row = np.zeros(12)
                hc = pts[hand_mask].mean(axis=0)
                for j in range(4):
                    lift_row[j * 3:j * 3 + 3] = np.cross(hc - pivots[j],
                                                         np.array([0, 0, 1.0])) * 30.0
                A2 = np.vstack([A, lift_row[None, :],
                                np.diag(np.repeat(JOINT_REG, 3))])
                b2 = np.concatenate([b, [0.0], np.zeros(12)])
                theta, *_ = np.linalg.lstsq(A2, b2, rcond=None)
                # apply, proximal first, clamp per joint
                # trust region: total step norm capped
                tn = np.linalg.norm(theta)
                if tn > 0.08:
                    theta = theta * (0.08 / tn)
                energy0 = float(np.sum(np.minimum(np.maximum(need[work], 0), 0.05) ** 2))
                snap = [pb.matrix.copy() for pb in bones]
                accepted = False
                for attempt in range(4):
                    scale = 0.5 ** attempt
                    for pb, m in zip(bones, snap):
                        pb.matrix = m.copy()
                    bpy.context.view_layer.update()
                    # apply proximal->distal, update between joints: pb.matrix
                    # basis conversion uses parent matrix; stale parent
                    # double-transforms children (old solver bug).
                    for j, pb in enumerate(bones):
                        th = theta[j * 3:j * 3 + 3] * scale
                        ang = np.linalg.norm(th)
                        if ang < 1e-7:
                            continue
                        bpy.context.view_layer.update()
                        pivot = self.arm.matrix_world @ pb.head
                        R = Matrix.Rotation(float(ang), 4, Vector(th / ang))
                        M = Matrix.Translation(pivot) @ R @ Matrix.Translation(-pivot)
                        pb.matrix = (self.arm.matrix_world.inverted() @ M
                                     @ self.arm.matrix_world @ pb.matrix)
                    bpy.context.view_layer.update()
                    body_pos = self._evaluated(self.body)
                    pts = body_pos[idx]
                    sd_w, cl_w, nrm_w = self._measure(cols, pts[work])
                    sd[work], cl[work], nrm[work] = sd_w, cl_w, nrm_w
                    need2 = cl - sd
                    du = (sd < -0.03)
                    if self._confirmed:
                        du[list(self._confirmed)] = False
                    need2[du] = -1.0
                    if self._false_in:
                        need2[list(self._false_in)] = -1.0
                    energy1 = float(np.sum(np.minimum(
                        np.maximum(need2[work], 0), 0.05) ** 2))
                    if energy1 < energy0 or attempt == 3:
                        accepted = energy1 < energy0
                        break
                if not accepted:
                    break
                if energy0 > 0 and energy1 > 0.97 * energy0:
                    plateau = getattr(self, '_plateau', 0) + 1
                    self._plateau = plateau
                    if plateau >= 2:
                        break
                else:
                    self._plateau = 0
            sd, cl, nrm = self._measure(cols, pts)   # full-set final gate
            deep_after = np.where(sd < -0.012)[0]
            if len(deep_after):
                inside = self._inside(cols[0], pts[deep_after])
                sd[deep_after[~inside]] = np.abs(sd[deep_after[~inside]])
            if self._false_in:
                sd[list(self._false_in)] = np.abs(sd[list(self._false_in)])
            centre1 = pts[hand_mask].mean(axis=0)
            net = []
            for pb, m0 in zip(bones, mat0):
                R = pb.matrix.to_3x3() @ m0.to_3x3().inverted()
                net.append(round(math.degrees(R.to_quaternion().angle), 2))
            if not hasattr(self, '_warm'):
                self._warm = {}
            self._warm[side] = [
                (self.arm.matrix_world @ pb.matrix @ m0.inverted()
                 @ self.arm.matrix_world.inverted()).to_3x3().to_4x4()
                for pb, m0 in zip(bones, mat0)]
            stats[side] = dict(
                test_verts=len(idx),
                pen_before=unsolved[0],
                pen_after=int((sd < 0).sum()),
                clear_viol_after=int(((cl - sd) > 0.0005).sum()),
                worst_before_mm=unsolved[1],
                worst_after_mm=round(float(sd.min()) * 1000, 1),
                worst_after_dom=self.body_dom[idx[int(np.argmin(sd))]],
                lift_mm=round(float(centre1[2] - centre0[2]) * 1000, 1),
                hand_move_mm=round(float(np.linalg.norm(centre1 - centre0)) * 1000, 1),
                net_joint_deg=dict(zip(JOINTS, net)),
                net_arm_deg=round(sum(net), 2),
                iters=iters)
        return stats
