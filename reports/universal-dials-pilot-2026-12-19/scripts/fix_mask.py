#!/usr/bin/env python3
"""Fix mask target deltas in Kiriko-universal-dials.glb: mask is parented to
head bone chain; recompute world positions, re-transfer 254 dials, append new
sparse accessors and repoint mask prim targets. Deltas converted back to
mask local space (inverse world rotation/scale)."""
import json, os, struct, hashlib, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inject_kiriko import (load_glb, save_glb, mesh_verts_tris, closest_tri_transfer,
                           pack_dials, apply_W, dsf_geom, G8F_DSF, SRC, OUT)

def delta_matrix(dials, nbase):
    D = np.zeros((len(dials), nbase, 3), dtype=np.float32)
    for i, e in enumerate(dials):
        for r in e['vals']:
            if int(r[0]) < nbase: D[i, int(r[0])] = r[1:4]
    return D

def add_sparse(j, buf, disp):
    idx = np.nonzero(np.abs(disp).sum(axis=1) > 1e-7)[0]
    while len(buf) % 4: buf.append(0)
    istart = len(buf); idata = idx.astype('<I').tobytes(); buf.extend(idata)
    j['bufferViews'].append(dict(buffer=0, byteOffset=istart, byteLength=len(idata)))
    ibv = len(j['bufferViews']) - 1
    while len(buf) % 4: buf.append(0)
    vstart = len(buf); vdata = disp[idx].astype('<f4').tobytes(); buf.extend(vdata)
    j['bufferViews'].append(dict(buffer=0, byteOffset=vstart, byteLength=len(vdata)))
    vbv = len(j['bufferViews']) - 1
    j['accessors'].append(dict(componentType=5126, count=len(disp), type='VEC3',
        min=disp.min(axis=0).tolist(), max=disp.max(axis=0).tolist(),
        sparse=dict(count=len(idx), indices=dict(bufferView=ibv, componentType=5125),
                    values=dict(bufferView=vbv))))
    return len(j['accessors']) - 1
from scipy.spatial import cKDTree

# neutral surface again
base8, _ = dsf_geom(G8F_DSF)
ej, ebuf = load_glb(os.path.join(SRC, 'creator_pilot_eirie_dials254.glb'))
e_verts, e_tris, _ = mesh_verts_tris(ej, ebuf, 0)
_, e_map = cKDTree(base8).query(e_verts * 100.0)

kj, kbuf = load_glb(os.path.join(OUT, 'Kiriko-universal-dials.glb'))
# world matrix of mask node 852 via parent chain
parent = {}
for i, n in enumerate(kj['nodes']):
    for c in n.get('children', []):
        parent[c] = i

def node_mat(n):
    t = np.array(n.get('translation', [0, 0, 0]), dtype=np.float64)
    x, y, z, w = n.get('rotation', [0, 0, 0, 1])
    R = np.array([
        [1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)],
        [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
        [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
    S = np.diag(n.get('scale', [1, 1, 1]))
    M = np.eye(4); M[:3, :3] = R @ S; M[:3, 3] = t
    return M

chain = []
i = 852
while True:
    chain.append(i)
    if i not in parent: break
    i = parent[i]
M = np.eye(4)
for i in reversed(chain):
    M = M @ node_mat(kj['nodes'][i])
print('mask world translation', M[:3, 3])

verts, tris, slices = mesh_verts_tris(kj, kbuf, 5)
world = (M[:3, :3] @ verts.T).T + M[:3, 3]
print('mask world bbox', world.min(0), world.max(0))
W, dists = closest_tri_transfer(world * 100.0, e_verts * 100.0, e_tris, e_map)
print('mask transfer dist cm median %.3f p95 %.3f max %.3f' %
      (np.median(dists), np.percentile(dists, 95), dists.max()))

d80 = pack_dials('pack80.zip', {16556}); d60 = pack_dials('pack60.zip', None)
d61 = pack_dials('pack61.zip', {16556})
all8 = [(80, e) for e in d80] + [(60, e) for e in d60] + [(61, e) for e in d61]
D8 = delta_matrix([e for _, e in all8], len(base8))
disp_world = apply_W(W, D8) / 100.0  # m, world axes
Minv3 = np.linalg.inv(M[:3, :3])
disp_local = np.einsum('ij,dvj->dvi', Minv3, disp_world.astype(np.float64)).astype(np.float32)

mesh = kj['meshes'][5]
assert len(mesh['extras']['targetNames']) == 254
for di in range(254):
    for (a, b), pr in zip(slices, mesh['primitives']):
        pr['targets'][di] = dict(POSITION=add_sparse(kj, kbuf, disp_local[di, a:b]))
size, sha = save_glb(kj, kbuf, os.path.join(OUT, 'Kiriko-universal-dials.glb'))
print('WROTE', size, sha)
man = json.load(open(os.path.join(OUT, 'kiriko_universal_manifest.json')))
man['meshes']['mask']['transfer_dist_cm'] = dict(median=float(np.median(dists)),
    p95=float(np.percentile(dists, 95)), max=float(dists.max()))
man['meshes']['mask']['note'] = 'recomputed with full head-bone-chain world transform (fix_mask.py)'
man['output'] = dict(glb='Kiriko-universal-dials.glb', bytes=size, sha256=sha)
json.dump(man, open(os.path.join(OUT, 'kiriko_universal_manifest.json'), 'w'), indent=1)
