#!/usr/bin/env python3
"""Software proof renderer: GLB morph weights -> perspective raster (PIL).
Blender glTF import of 865 shape keys was too slow on this VM (>4min, 0 frames).
Usage: soft_render.py config.json  (same config shape as render_proof.py,
plus optional 'skip_meshes': [names], 'front_sign': +1 if character faces +Z)
"""
import json, struct, os, sys, io
import numpy as np
from PIL import Image, ImageDraw

def load_glb(p):
    d = open(p, 'rb').read(); ln = struct.unpack('<I', d[12:16])[0]
    j = json.loads(d[20:20+ln]); off = 20+ln
    bln = struct.unpack('<I', d[off:off+4])[0]
    return j, d[off+8:off+8+bln]

def acc(j, buf, ai):
    a = j['accessors'][ai]
    ct = {5126: '<f4', 5125: '<I', 5123: '<H', 5121: 'B', 5122: '<h'}[a['componentType']]
    ncomp = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
    if 'bufferView' in a:
        bv = j['bufferViews'][a['bufferView']]
        off = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
        stride = bv.get('byteStride')
        if stride and stride != np.dtype(ct).itemsize * ncomp:
            raw = np.frombuffer(buf, dtype='B', count=stride * a['count'], offset=off).reshape(a['count'], stride)
            arr = raw[:, :np.dtype(ct).itemsize * ncomp].copy().view(ct).reshape(a['count'], ncomp)
        else:
            arr = np.frombuffer(buf, dtype=ct, count=a['count']*ncomp, offset=off).reshape(a['count'], ncomp).copy()
    else:
        arr = np.zeros((a['count'], ncomp), dtype=ct)
    sp = a.get('sparse')
    if sp:
        ibv = j['bufferViews'][sp['indices']['bufferView']]
        ict = {5125: '<I', 5123: '<H', 5121: 'B'}[sp['indices']['componentType']]
        idx = np.frombuffer(buf, dtype=ict, count=sp['count'],
                            offset=ibv.get('byteOffset', 0) + sp['indices'].get('byteOffset', 0))
        vbv = j['bufferViews'][sp['values']['bufferView']]
        vals = np.frombuffer(buf, dtype=ct, count=sp['count']*ncomp,
                             offset=vbv.get('byteOffset', 0) + sp['values'].get('byteOffset', 0)).reshape(sp['count'], ncomp)
        arr[idx] = vals
    return arr

def node_world(j):
    parent = {}
    for i, n in enumerate(j['nodes']):
        for c in n.get('children', []):
            parent[c] = i
    def mat(n):
        if 'matrix' in n:
            return np.array(n['matrix'], dtype=np.float64).reshape(4, 4).T
        t = np.array(n.get('translation', [0, 0, 0]), dtype=np.float64)
        x, y, z, w = n.get('rotation', [0, 0, 0, 1])
        R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)],
                      [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
                      [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
        M = np.eye(4); M[:3, :3] = R @ np.diag(n.get('scale', [1, 1, 1])); M[:3, 3] = t
        return M
    cache = {}
    def world(i):
        if i in cache: return cache[i]
        M = mat(j['nodes'][i])
        if i in parent: M = world(parent[i]) @ M
        cache[i] = M; return M
    return world

class Model:
    def __init__(self, path, skip=(), wanted=None):
        self.j, self.buf = load_glb(path)
        j, buf = self.j, self.buf
        world = node_world(j)
        self.images = []
        for im in j.get('images', []):
            bv = j['bufferViews'][im['bufferView']]
            raw = buf[bv.get('byteOffset', 0):bv.get('byteOffset', 0)+bv['byteLength']]
            try:
                img = Image.open(io.BytesIO(raw)).convert('RGB')
                img.thumbnail((512, 512))
                self.images.append(np.asarray(img).astype(np.float32))
            except Exception:
                self.images.append(None)
        self.parts = []  # dict(pos, tris, uv, tex, base_color, targets{name:disp}, node_mat, weights0)
        for ni, n in enumerate(j['nodes']):
            if 'mesh' not in n: continue
            mesh = j['meshes'][n['mesh']]
            if mesh.get('name') in skip: continue
            names = mesh.get('extras', {}).get('targetNames', [])
            w0 = mesh.get('weights', [0.0]*len(names))
            M = world(ni)
            # skinned meshes: positions already in bind world space in these exports; ignore skin
            for pr in mesh['primitives']:
                pos = acc(j, buf, pr['attributes']['POSITION']).astype(np.float64)
                tris = acc(j, buf, pr['indices']).reshape(-1, 3).astype(np.int64)
                uv = acc(j, buf, pr['attributes']['TEXCOORD_0']).astype(np.float64) if 'TEXCOORD_0' in pr['attributes'] else None
                mat = j['materials'][pr['material']] if 'material' in pr else {}
                pbr = mat.get('pbrMetallicRoughness', {})
                base = np.array(pbr.get('baseColorFactor', [0.8, 0.8, 0.8, 1])[:3])
                tex = None
                if 'baseColorTexture' in pbr:
                    src = j['textures'][pbr['baseColorTexture']['index']]['source']
                    tex = self.images[src] if src < len(self.images) else None
                targets = {}
                for ti, t in enumerate(pr.get('targets', [])):
                    if ti < len(names) and (wanted is None or names[ti] in wanted or (ti < len(w0) and abs(w0[ti]) > 1e-6)):
                        targets[names[ti]] = acc(j, buf, t['POSITION']).astype(np.float32)
                self.parts.append(dict(pos=pos, tris=tris, uv=uv, tex=tex, base=base,
                                       targets=targets, M=M, names=names, w0=w0,
                                       mesh=mesh.get('name')))
        print('parts', len(self.parts), 'tris', sum(len(p['tris']) for p in self.parts))

    def posed(self, keys):
        """Return list of (world_pos, tris, vert_colors)"""
        out = []
        for p in self.parts:
            rel = tuple(sorted((k, keys[k]) for k in keys if k in p['targets']))
            if p.get('_cache_key') == rel and '_cache_val' in p:
                out.append(p['_cache_val']); continue
            pos = p['pos'].copy()
            for ti, name in enumerate(p['names']):
                w = keys.get(name, p['w0'][ti] if ti < len(p['w0']) else 0.0)
                if w and name in p['targets']:
                    pos += p['targets'][name] * w
            wp = (p['M'][:3, :3] @ pos.T).T + p['M'][:3, 3]
            if p['tex'] is not None and p['uv'] is not None:
                h, wdt = p['tex'].shape[:2]
                u = np.clip((p['uv'][:, 0] % 1.0) * (wdt - 1), 0, wdt - 1).astype(int)
                v = np.clip((p['uv'][:, 1] % 1.0) * (h - 1), 0, h - 1).astype(int)
                col = p['tex'][v, u] / 255.0 * p['base']
            else:
                col = np.tile(p['base'], (len(pos), 1))
            val = (wp, p['tris'], col)
            p['_cache_key'] = rel; p['_cache_val'] = val
            out.append(val)
        return out

def render(model, keys, cam_pos, target, W, H, fov_deg=40):
    parts = model.posed(keys)
    cam = np.array(cam_pos, dtype=np.float64); tgt = np.array(target, dtype=np.float64)
    fwd = tgt - cam; fwd /= np.linalg.norm(fwd)
    right = np.cross(fwd, [0, 1, 0]); right /= np.linalg.norm(right)
    up = np.cross(right, fwd)
    focal = (H / 2) / np.tan(np.radians(fov_deg / 2))
    img = Image.new('RGB', (W, H), (38, 40, 48))
    draw = ImageDraw.Draw(img)
    tris_all = []
    light = np.array([0.4, 0.6, 0.75]); light /= np.linalg.norm(light)
    for wp, tris, col in parts:
        if len(tris) > 60000:
            tris = tris[::8]
        rel = wp - cam
        cx = rel @ right; cy = rel @ up; cz = rel @ fwd
        with np.errstate(divide='ignore', invalid='ignore'):
            sx = W/2 + focal * cx / cz
            sy = H/2 - focal * cy / cz
        # face normals (world)
        a, b, c = wp[tris[:, 0]], wp[tris[:, 1]], wp[tris[:, 2]]
        nrm = np.cross(b - a, c - a)
        ln = np.linalg.norm(nrm, axis=1); ln[ln == 0] = 1
        nrm = nrm / ln[:, None]
        shade = 0.35 + 0.65 * np.abs(nrm @ light)
        tcol = (col[tris[:, 0]] + col[tris[:, 1]] + col[tris[:, 2]]) / 3.0
        tcol = np.clip(tcol * shade[:, None], 0, 1)
        depth = (cz[tris[:, 0]] + cz[tris[:, 1]] + cz[tris[:, 2]]) / 3.0
        ok = (cz[tris[:, 0]] > 0.05) & (cz[tris[:, 1]] > 0.05) & (cz[tris[:, 2]] > 0.05)
        for i in np.nonzero(ok)[0]:
            tris_all.append((depth[i], sx[tris[i]], sy[tris[i]], tuple((tcol[i] * 255).astype(int))))
    tris_all.sort(key=lambda t: -t[0])
    for _, xs, ys, colr in tris_all:
        draw.polygon(list(zip(xs.tolist(), ys.tolist())), fill=colr)
    return img

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1]))
    wanted = set()
    for shot in cfg['shots']:
        wanted.update(shot.get('keys', {}).keys())
    model = Model(cfg['glb'], skip=set(cfg.get('skip_meshes', [])), wanted=wanted)
    H = cfg.get('height_m', 1.8)
    front = cfg.get('front_sign', 1)  # DAZ/glTF: character faces +Z
    CAMS = {
        'full': ((0, H*0.52, front*3.4), (0, H*0.50, 0), 540, 720, 42),
        'face': ((0.10, H*0.94, front*0.80), (0, H*0.92, 0), 512, 512, 38),
        'torso': ((0.45, H*0.70, front*1.6), (0, H*0.62, 0), 540, 640, 42),
    }
    os.makedirs(cfg['outdir'], exist_ok=True)
    for shot in cfg['shots']:
        cam, tgt, W, Hh, fov = CAMS[shot.get('cam', 'full')]
        img = render(model, shot.get('keys', {}), cam, tgt, W, Hh, fov)
        img.save(os.path.join(cfg['outdir'], shot['name'] + '.png'))
        print('SHOT', shot['name'])
    print('DONE')
