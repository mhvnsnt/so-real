#!/usr/bin/env python3
"""Universal dials wave B: inject 254 G8F pack dials (80:193,60:57,61:4) into
Kiriko-complete (baked Kimiko shape, 414 body targets) via closest-triangle
barycentric transfer from the neutral G8F surface (Eirie pilot body, exact
vertex->Genesis8Female.dsf mapping). Also panty/brows/lashes/mask so they
follow; hair (217k verts) excluded, named defect.
Cross-gen attempt: pack81 G9 body dials (197) onto Kiriko via G9 neutral
surface correspondence (height-scaled match), shipped only as separate
targets prefixed xgen81_ so they can be judged/struck independently.
"""
import zipfile, json, gzip, os, struct, hashlib
import numpy as np
from scipy.spatial import cKDTree
from scipy import sparse

ROOT = '/home/hatch/workspace/universal-dials-dec19-pilot'
SRC = os.path.join(ROOT, 'src'); OUT = os.path.join(ROOT, 'out')
G8F_DSF = '/home/hatch/workspace/xxxsl-eirie-build/daz-lib/data/DAZ 3D/Genesis 8/Female/Genesis8Female.dsf'
G9_DSF = '/home/hatch/workspace/xxxsl-g9build/daz-lib/data/Daz 3D/Genesis 9/Base/Genesis9.dsf'

def load_glb(p):
    d = open(p, 'rb').read(); ln = struct.unpack('<I', d[12:16])[0]
    j = json.loads(d[20:20+ln]); off = 20+ln
    bln = struct.unpack('<I', d[off:off+4])[0]
    return j, bytearray(d[off+8:off+8+bln])

def save_glb(j, buf, dst):
    j['buffers'][0]['byteLength'] = len(buf)
    js = json.dumps(j, separators=(',', ':')).encode()
    while len(js) % 4: js += b' '
    while len(buf) % 4: buf.append(0)
    out = struct.pack('<III', 0x46546C67, 2, 12+8+len(js)+8+len(buf))
    out += struct.pack('<II', len(js), 0x4E4F534A) + js
    out += struct.pack('<II', len(buf), 0x004E4942) + bytes(buf)
    open(dst, 'wb').write(out)
    return len(out), hashlib.sha256(out).hexdigest()

def acc_data(j, buf, ai):
    a = j['accessors'][ai]; bv = j['bufferViews'][a['bufferView']]
    off = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    ct = {5126: '<f4', 5125: '<I', 5123: '<H', 5121: 'B'}[a['componentType']]
    ncomp = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
    arr = np.frombuffer(bytes(buf), dtype=ct, count=a['count']*ncomp, offset=off)
    return arr.reshape(a['count'], ncomp).copy()

def mesh_verts_tris(j, buf, mi):
    verts, tris, slices = [], [], []
    off = 0
    for pr in j['meshes'][mi]['primitives']:
        p = acc_data(j, buf, pr['attributes']['POSITION']).astype(np.float64)
        idx = acc_data(j, buf, pr['indices']).reshape(-1).astype(np.int64)
        verts.append(p); tris.append(idx.reshape(-1, 3) + off)
        slices.append((off, off+len(p))); off += len(p)
    return np.vstack(verts), np.vstack(tris), slices

def dsf_geom(path):
    raw = open(path, 'rb').read()
    if raw[:2] == b'\x1f\x8b': raw = gzip.decompress(raw)
    g = json.loads(raw)['geometry_library'][0]
    verts = np.array(g['vertices']['values'], dtype=np.float64)
    tris = []
    for poly in g['polylist']['values']:
        vs = poly[2:]
        for k in range(1, len(vs)-1):
            tris.append([vs[0], vs[k], vs[k+1]])
    return verts, np.array(tris)

def pack_dials(fn, want_vc):
    z = zipfile.ZipFile(os.path.join(SRC, fn)); out = []
    for n in sorted(z.namelist()):
        if not n.lower().endswith('.dsf'): continue
        raw = z.read(n)
        if raw[:2] == b'\x1f\x8b': raw = gzip.decompress(raw)
        d = json.loads(raw)
        for mod in d.get('modifier_library', []):
            morph = mod.get('morph') or {}; ch = mod.get('channel', {})
            vals = morph.get('deltas', {}).get('values', []) if morph else []
            if not vals: continue
            vc = morph.get('vertex_count')
            if want_vc is not None and vc not in want_vc: continue
            out.append(dict(id=mod.get('id'), label=ch.get('label'), min=ch.get('min'),
                            max=ch.get('max'), vertex_count=vc, vals=vals, dsf_path=n))
    return out

def closest_tri_transfer(query, surf_verts, surf_tris, surf_ids, k=24):
    """For each query point, closest point on surface; return sparse matrix
    (nq x n_ids) of barycentric weights + distance array. Units: same as input."""
    A = surf_verts[surf_tris[:, 0]]; B = surf_verts[surf_tris[:, 1]]; C = surf_verts[surf_tris[:, 2]]
    cent = (A + B + C) / 3.0
    tree = cKDTree(cent)
    _, cand = tree.query(query, k=k)
    rows, cols, data = [], [], []
    dists = np.zeros(len(query))
    for qi in range(len(query)):
        p = query[qi]; best = (1e18, None, None)
        for ti in cand[qi]:
            a, b, c = A[ti], B[ti], C[ti]
            ab, ac, ap = b-a, c-a, p-a
            d1, d2 = ab@ap, ac@ap
            if d1 <= 0 and d2 <= 0:
                w = np.array([1., 0, 0]); cp = a
            else:
                bp = p-b; d3, d4 = ab@bp, ac@bp
                if d3 >= 0 and d4 <= d3:
                    w = np.array([0., 1, 0]); cp = b
                else:
                    vc = d1*d4 - d3*d2
                    if vc <= 0 and d1 >= 0 and d3 <= 0:
                        v = d1/(d1-d3); w = np.array([1-v, v, 0]); cp = a + v*ab
                    else:
                        cp_ = p-c; d5, d6 = ab@cp_, ac@cp_
                        if d6 >= 0 and d5 <= d6:
                            w = np.array([0., 0, 1]); cp = c
                        else:
                            vb = d5*d2 - d1*d6
                            if vb <= 0 and d2 >= 0 and d6 <= 0:
                                w_ = d2/(d2-d6); w = np.array([1-w_, 0, w_]); cp = a + w_*ac
                            else:
                                va = d3*d6 - d5*d4
                                if va <= 0 and (d4-d3) >= 0 and (d5-d6) >= 0:
                                    w_ = (d4-d3)/((d4-d3)+(d5-d6)); w = np.array([0., 1-w_, w_]); cp = b + w_*(c-b)
                                else:
                                    denom = 1.0/(va+vb+vc)
                                    v = vb*denom; w_ = vc*denom
                                    w = np.array([1-v-w_, v, w_]); cp = a + ab*v + ac*w_
            dd = float(np.sum((p-cp)**2))
            if dd < best[0]: best = (dd, ti, w)
        dd, ti, w = best
        dists[qi] = np.sqrt(dd)
        for corner in range(3):
            if w[corner] > 0:
                rows.append(qi); cols.append(int(surf_ids[surf_tris[ti, corner]])); data.append(w[corner])
    W = sparse.csr_matrix((data, (rows, cols)), shape=(len(query), int(surf_ids.max())+1))
    return W, dists


def apply_W(W, D):
    """W (nq x nbase) sparse, D (ndials, nbase, 3) -> (ndials, nq, 3) float32"""
    out = np.empty((D.shape[0], W.shape[0], 3), dtype=np.float32)
    for c in range(3):
        out[:, :, c] = (W @ D[:, :, c].T).T
    return out

if __name__ == '__main__':
    # --- neutral G8F surface from Eirie pilot (exact base mapping) ---
    base8, _ = dsf_geom(G8F_DSF)
    ej, ebuf = load_glb(os.path.join(SRC, 'creator_pilot_eirie_dials254.glb'))
    e_verts, e_tris, _ = mesh_verts_tris(ej, ebuf, 0)
    dist, e_map = cKDTree(base8).query(e_verts*100.0)
    print('Eirie->G8F base NN max cm', float(dist.max()), 'distinct', len(set(e_map.tolist())))
    assert dist.max() < 0.05
    # surface in cm, ids = base vertex index
    surf8_verts = e_verts*100.0

    # --- dials ---
    d80 = pack_dials('pack80.zip', {16556})
    d60 = pack_dials('pack60.zip', None)
    d61 = pack_dials('pack61.zip', {16556})
    print('G8F dials', len(d80), len(d60), len(d61))
    assert (len(d80), len(d60), len(d61)) == (193, 57, 4)
    groups8 = [(80, d80), (60, d60), (61, d61)]

    d81all = pack_dials('pack81.zip', None)
    d81 = [d for d in d81all if d['vertex_count'] == 25182]
    print('G9 body dials', len(d81))
    assert len(d81) == 197

    def delta_matrix(dials, nbase):
        """(ndials, nbase, 3) cm"""
        D = np.zeros((len(dials), nbase, 3), dtype=np.float32)
        for i, e in enumerate(dials):
            for r in e['vals']:
                if int(r[0]) < nbase: D[i, int(r[0])] = r[1:4]
        return D

    # --- Kiriko ---
    kj, kbuf = load_glb(os.path.join(SRC, 'Kiriko-complete.glb'))
    manifest = {'source': 'Kiriko-complete.glb', 'source_sha256': '4f6b5143566dbe906c38caf4fbdfb4bab362e1ab344be3c809111617d64e2525',
                'method': 'closest-triangle barycentric transfer from neutral G8F surface (Eirie pilot body, exact DSF vertex mapping)',
                'meshes': {}, 'dials': [], 'xgen_dials': []}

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

    # precompute per-dial base deltas
    all8 = [(q, e) for q, ds in groups8 for e in ds]
    D8 = delta_matrix([e for _, e in all8], len(base8))  # 254 x 16556 x 3 cm

    # cross-gen: G9 surface -> G8F base verts correspondence, then to Kiriko via W8
    base9, tris9 = dsf_geom(G9_DSF)
    yscale = 180.03/170.0
    surf9_scaled = base9 * np.array([1.0, yscale, 1.0])
    W_xgen, d_xgen = closest_tri_transfer(base8, surf9_scaled, tris9, np.arange(len(base9)))
    print('xgen G8Fbase->G9surf dist cm median %.3f p95 %.3f max %.3f' %
          (np.median(d_xgen), np.percentile(d_xgen, 95), d_xgen.max()))
    manifest['xgen_correspondence'] = dict(median_cm=float(np.median(d_xgen)),
        p95_cm=float(np.percentile(d_xgen, 95)), max_cm=float(d_xgen.max()), yscale=float(yscale))
    D81 = delta_matrix(d81, len(base9))
    # G9 deltas -> G8F base space (cm), y component scaled
    D81_on8 = apply_W(W_xgen, D81)
    D81_on8[:, :, 1] *= yscale

    TARGET_MESHES = {3: 'body', 4: 'panty', 1: 'brows', 0: 'lashes', 5: 'mask'}
    for mi, label in TARGET_MESHES.items():
        verts, tris, slices = mesh_verts_tris(kj, kbuf, mi)
        # mask node has transform; approximate with node T/R/S applied for matching only
        q = verts*100.0
        if mi == 5:
            node = [n for n in kj['nodes'] if n.get('mesh') == 5][0]
            s = node.get('scale', [1, 1, 1])[0]; t = np.array(node.get('translation', [0, 0, 0]))
            q = (verts*s + t)*100.0
        W, dists = closest_tri_transfer(q, surf8_verts, e_tris, e_map)
        print(label, 'verts', len(verts), 'transfer dist cm median %.3f p95 %.3f max %.3f' %
              (np.median(dists), np.percentile(dists, 95), dists.max()))
        mesh = kj['meshes'][mi]
        names = mesh.setdefault('extras', {}).setdefault('targetNames', [])
        before = len(names)
        # 254 G8 dials
        disp_all = apply_W(W, D8) / 100.0
        for di, (q_item, e) in enumerate(all8):
            tname = f"pack{q_item}_{e['id']}"
            for (a, b), pr in zip(slices, mesh['primitives']):
                pr.setdefault('targets', []).append(dict(POSITION=add_sparse(kj, kbuf, disp_all[di, a:b])))
            names.append(tname)
            if mi == 3:
                manifest['dials'].append(dict(target_name=tname, queue_item=q_item, id=e['id'],
                    label=e['label'], min=e['min'], max=e['max'], delta_count=len(e['vals'])))
        # 197 cross-gen G9 dials (body only, judged separately)
        if mi == 3:
            disp_x = apply_W(W, D81_on8) / 100.0
            for di, e in enumerate(d81):
                tname = f"xgen81_{e['id']}"
                for (a, b), pr in zip(slices, mesh['primitives']):
                    pr.setdefault('targets', []).append(dict(POSITION=add_sparse(kj, kbuf, disp_x[di, a:b])))
                names.append(tname)
                manifest['xgen_dials'].append(dict(target_name=tname, id=e['id'], label=e['label'],
                    min=e['min'], max=e['max'], delta_count=len(e['vals'])))
        mesh['weights'] = (mesh.get('weights') or [0.0]*before) + [0.0]*(len(names)-before)
        manifest['meshes'][label] = dict(mesh_index=mi, verts=int(len(verts)),
            targets_before=before, targets_after=len(names),
            transfer_dist_cm=dict(median=float(np.median(dists)), p95=float(np.percentile(dists, 95)),
                                  max=float(dists.max())))

    os.makedirs(OUT, exist_ok=True)
    size, sha = save_glb(kj, kbuf, os.path.join(OUT, 'Kiriko-universal-dials.glb'))
    manifest['output'] = dict(glb='Kiriko-universal-dials.glb', bytes=size, sha256=sha)
    json.dump(manifest, open(os.path.join(OUT, 'kiriko_universal_manifest.json'), 'w'), indent=1)
    print('WROTE', size, sha)
    print(json.dumps(manifest['meshes'], indent=1))
