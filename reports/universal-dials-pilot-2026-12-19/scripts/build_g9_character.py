#!/usr/bin/env python3
"""G9 character body (pack62 Spirited Girl) + pack81 206 dials.
Body = Genesis9.dsf geometry with Spirited Girl morph baked; eyes/eyelashes
geometries from their DSFs with character eye morph baked if present.
Pack81 targets injected sparse (direct topology, vc match).
Skin: DSF UV set + material groups, basecolor textures downscaled to 1024 jpg.
"""
import zipfile, json, gzip, os, struct, hashlib, io
import numpy as np

ROOT = '/home/hatch/workspace/universal-dials-dec19-pilot'
SRC = os.path.join(ROOT, 'src'); OUT = os.path.join(ROOT, 'out')
G9BASE = '/home/hatch/workspace/xxxsl-g9build/daz-lib/data/Daz 3D/Genesis 9'

def load_dsf_bytes(raw):
    if raw[:2] == b'\x1f\x8b': raw = gzip.decompress(raw)
    return json.loads(raw)

def load_dsf(path):
    return load_dsf_bytes(open(path, 'rb').read())

def pack_dials(fn):
    z = zipfile.ZipFile(os.path.join(SRC, fn)); out = []
    for n in sorted(z.namelist()):
        if not n.lower().endswith('.dsf'): continue
        d = load_dsf_bytes(z.read(n))
        for mod in d.get('modifier_library', []):
            morph = mod.get('morph') or {}; ch = mod.get('channel', {})
            vals = morph.get('deltas', {}).get('values', []) if morph else []
            if vals:
                out.append(dict(id=mod.get('id'), label=ch.get('label'), min=ch.get('min'),
                                max=ch.get('max'), vertex_count=morph.get('vertex_count'),
                                vals=vals, dsf_path=n))
    return out

buf = bytearray()
j = dict(asset=dict(version='2.0', generator='universal-dials-dec19-pilot'), scene=0,
         scenes=[dict(nodes=[])], nodes=[], meshes=[], accessors=[], bufferViews=[],
         buffers=[dict(byteLength=0)], materials=[], textures=[], images=[], samplers=[dict()])

def add_bv(data, target=None):
    while len(buf) % 4: buf.append(0)
    s = len(buf); buf.extend(data)
    bv = dict(buffer=0, byteOffset=s, byteLength=len(data))
    if target: bv['target'] = target
    j['bufferViews'].append(bv)
    return len(j['bufferViews']) - 1

def add_acc(arr, typ='VEC3', ct=5126):
    dt = '<f4' if ct == 5126 else '<I'
    bv = add_bv(np.asarray(arr).astype(dt).tobytes())
    a = dict(bufferView=bv, componentType=ct, count=len(arr), type=typ)
    if typ == 'VEC3' and ct == 5126:
        a['min'] = np.asarray(arr).min(axis=0).tolist(); a['max'] = np.asarray(arr).max(axis=0).tolist()
    j['accessors'].append(a); return len(j['accessors']) - 1

def add_sparse(disp):
    idx = np.nonzero(np.abs(disp).sum(axis=1) > 1e-7)[0]
    ibv = add_bv(idx.astype('<I').tobytes()); vbv = add_bv(disp[idx].astype('<f4').tobytes())
    j['accessors'].append(dict(componentType=5126, count=len(disp), type='VEC3',
        min=disp.min(axis=0).tolist(), max=disp.max(axis=0).tolist(),
        sparse=dict(count=len(idx), indices=dict(bufferView=ibv, componentType=5125),
                    values=dict(bufferView=vbv))))
    return len(j['accessors']) - 1

def add_image_texture(png_bytes, name):
    from PIL import Image
    im = Image.open(io.BytesIO(png_bytes)).convert('RGB')
    im.thumbnail((1024, 1024))
    out = io.BytesIO(); im.save(out, 'JPEG', quality=85)
    bv = add_bv(out.getvalue())
    j['images'].append(dict(bufferView=bv, mimeType='image/jpeg', name=name))
    j['textures'].append(dict(source=len(j['images'])-1, sampler=0))
    return len(j['textures']) - 1

def normals(verts, tris):
    nrm = np.zeros_like(verts)
    e1 = verts[tris[:, 1]] - verts[tris[:, 0]]; e2 = verts[tris[:, 2]] - verts[tris[:, 0]]
    fn = np.cross(e1, e2)
    for c in range(3): np.add.at(nrm, tris[:, c], fn)
    ln = np.linalg.norm(nrm, axis=1); ln[ln == 0] = 1
    return nrm / ln[:, None]

dials81 = pack_dials('pack81.zip')
print('pack81 delta dials', len(dials81))
z62 = zipfile.ZipFile(os.path.join(SRC, 'pack62.zip'))

# character morphs
char_body = load_dsf_bytes(z62.read(
    'My Library/data/Daz 3D/Genesis 9/Base/Morphs/KuraiKya/Spirited Girl/Spirited Girl.dsf'))
char_eye = None
try:
    char_eye = load_dsf_bytes(z62.read(
        'My Library/data/Daz 3D/Genesis 9/Genesis 9 Eyes/Morphs/KuraiKya/Spirited Girl Eyes/Spirited Girl.dsf'))
except KeyError:
    pass

def bake(verts_cm, dsf, vc):
    v = verts_cm.copy()
    applied = []
    if dsf:
        for mod in dsf.get('modifier_library', []):
            morph = mod.get('morph') or {}
            if morph.get('vertex_count') == vc:
                for r in morph.get('deltas', {}).get('values', []):
                    if int(r[0]) < vc: v[int(r[0])] += r[1:4]
                applied.append(mod.get('id'))
    return v, applied

GEOMS = [
    ('Genesis9_SpiritedGirl', os.path.join(G9BASE, 'Base/Genesis9.dsf'), char_body,
     os.path.join(G9BASE, 'Base/UV Sets/Daz 3D/Base/Base Multi UDIM.dsf')),
    ('Genesis9Eyes', os.path.join(G9BASE, 'Genesis 9 Eyes/Genesis9Eyes.dsf'), char_eye, None),
    ('Genesis9Eyelashes', os.path.join(G9BASE, 'Genesis 9 Eyelashes/Genesis9Eyelashes.dsf'), None, None),
]

# skin textures by zone keyword
TEX = {
    'head': 'My Library/Runtime/Textures/KuraiKya/Spirited Girl/Spirited Girl G9/Skin/Spirited Girl_Head_BaseColor.png',
    'body': 'My Library/Runtime/Textures/KuraiKya/Spirited Girl/Spirited Girl G9/Skin/Spirited Girl_Body_BaseColor.png',
    'arms': 'My Library/Runtime/Textures/KuraiKya/Spirited Girl/Spirited Girl G9/Skin/Spirited Girl_Arms_BaseColor.png',
    'legs': 'My Library/Runtime/Textures/KuraiKya/Spirited Girl/Spirited Girl G9/Skin/Spirited Girl_Legs_BaseColor.png',
}
tex_idx = {}
for k, p in TEX.items():
    try:
        tex_idx[k] = add_image_texture(z62.read(p), 'spirited_' + k)
        print('texture', k, 'ok')
    except Exception as e:
        print('texture', k, 'FAIL', e)

def zone_for(mat_name):
    n = mat_name.lower()
    if any(s in n for s in ['head', 'face', 'ear', 'nose', 'lip', 'mouth', 'teeth', 'tongue', 'eye']):
        return 'head'
    if 'arm' in n or 'hand' in n or 'finger' in n or 'shoulder' in n:
        return 'arms'
    if 'leg' in n or 'foot' in n or 'toe' in n or 'thigh' in n or 'shin' in n:
        return 'legs'
    return 'body'

manifest = {'character': 'Spirited Girl (pack62, KuraiKya)', 'meshes': {}, 'dials': []}
mat_cache = {}
def material_for(mat_name, textured):
    key = (mat_name, textured)
    if key in mat_cache: return mat_cache[key]
    m = dict(name=mat_name, doubleSided=True,
             pbrMetallicRoughness=dict(baseColorFactor=[0.85, 0.72, 0.64, 1.0], roughnessFactor=0.75))
    if textured:
        z = zone_for(mat_name)
        if z in tex_idx:
            m['pbrMetallicRoughness']['baseColorTexture'] = dict(index=tex_idx[z])
            m['pbrMetallicRoughness']['baseColorFactor'] = [1, 1, 1, 1]
    j['materials'].append(m); mat_cache[key] = len(j['materials']) - 1
    return mat_cache[key]

for name, path, char_dsf, uv_path in GEOMS:
    d = load_dsf(path); g = d['geometry_library'][0]
    verts_cm = np.array(g['vertices']['values'], dtype=np.float64)
    baked_cm, applied = bake(verts_cm, char_dsf, len(verts_cm))
    print(name, len(verts_cm), 'verts, baked morphs', applied,
          'height cm %.1f' % (baked_cm[:, 1].max() - baked_cm[:, 1].min()))
    # UVs
    uv_vals = None; uv_index = None
    # uv_library may be in same dsf
    uv_src = load_dsf(uv_path) if uv_path else d
    uvlib = uv_src.get('uv_set_library') or uv_src.get('uv_library')
    if uvlib:
        uv = uvlib[0]
        uv_vals = np.array(uv['uvs']['values'], dtype=np.float64)
        # overrides: [vertex, polygon, uv_index]; default uv index = vertex index
        uv_override = {(e[1], e[0]): e[2] for e in uv.get('polygon_vertex_indices', [])}
        uv_index = uv_override
    print('  uv in dsf:', uv_vals.shape if uv_vals is not None else None,
          'poly_uv_overrides:', len(uv_index) if uv_index else None)
    polys = g['polylist']['values']
    mat_names = g.get('polygon_material_groups', {}).get('values', [])
    print('  material groups:', mat_names)
    # group polys by material; expand verts per prim if UVs present (seam-safe)
    from collections import defaultdict
    by_mat = defaultdict(list)
    for pi, poly in enumerate(polys):
        by_mat[poly[1]].append(pi)
    mine = [x for x in dials81 if x['vertex_count'] == len(verts_cm)]
    disp = []
    for e in mine:
        dd = np.zeros((len(verts_cm), 3))
        for r in e['vals']:
            if int(r[0]) < len(verts_cm): dd[int(r[0])] = np.array(r[1:4]) / 100.0
        disp.append(dd)
    prims = []; names = [f"pack81_{e['id']}" for e in mine]
    verts_m = baked_cm / 100.0
    # glTF: DAZ +Z front -> keep as-is (morphlib precedent); flip winding if needed handled by doubleSided
    for mat_i, plist in sorted(by_mat.items()):
        mat_name = mat_names[mat_i] if mat_i < len(mat_names) else f'mat{mat_i}'
        tris_v, tris_uv = [], []
        for pi in plist:
            vs = polys[pi][2:]
            uvs = [uv_index.get((pi, v), v) for v in vs] if uv_index is not None else vs
            for k in range(1, len(vs) - 1):
                tris_v.append([vs[0], vs[k], vs[k+1]])
                tris_uv.append([uvs[0], uvs[k], uvs[k+1]])
        tris_v = np.array(tris_v); tris_uv = np.array(tris_uv)
        if uv_vals is not None:
            # weld by (vert, uv) pair
            pairs = np.stack([tris_v.reshape(-1), tris_uv.reshape(-1)], axis=1)
            uniq, inv = np.unique(pairs, axis=0, return_inverse=True)
            pv = verts_m[uniq[:, 0]]
            puv = uv_vals[uniq[:, 1]].copy(); puv[:, 0] -= np.floor(np.median(puv[:, 0])); puv[:, 1] = 1.0 - (puv[:, 1] - np.floor(np.median(puv[:, 1])))
            pidx = inv.reshape(-1, 3)
            src_vert = uniq[:, 0]
        else:
            pv = verts_m; puv = None; pidx = tris_v; src_vert = np.arange(len(verts_m))
        nrm = normals(pv, pidx)
        attrs = dict(POSITION=add_acc(pv), NORMAL=add_acc(nrm))
        if puv is not None:
            attrs['TEXCOORD_0'] = add_acc(puv.astype(np.float32), typ='VEC2')
        prim = dict(attributes=attrs, indices=add_acc(pidx.reshape(-1), typ='SCALAR', ct=5125),
                    material=material_for(mat_name, puv is not None and name.startswith('Genesis9_S')), targets=[])
        for dd in disp:
            prim['targets'].append(dict(POSITION=add_sparse(dd[src_vert])))
        prims.append(prim)
    j['meshes'].append(dict(name=name, primitives=prims, weights=[0.0]*len(names),
                            extras=dict(targetNames=names)))
    j['nodes'].append(dict(name=name, mesh=len(j['meshes'])-1))
    j['scenes'][0]['nodes'].append(len(j['nodes'])-1)
    manifest['meshes'][name] = dict(verts=int(len(verts_cm)), prims=len(prims),
        targets=len(names), baked_character_morphs=applied,
        height_cm=float(baked_cm[:, 1].max() - baked_cm[:, 1].min()))
    for e in mine:
        manifest['dials'].append(dict(target_name=f"pack81_{e['id']}", mesh=name, id=e['id'],
            label=e['label'], min=e['min'], max=e['max'], delta_count=len(e['vals'])))
    print(' ', name, 'prims', len(prims), 'targets', len(names))

assert len(manifest['dials']) == 206, len(manifest['dials'])
os.makedirs(OUT, exist_ok=True)
j['buffers'][0]['byteLength'] = len(buf)
js = json.dumps(j, separators=(',', ':')).encode()
while len(js) % 4: js += b' '
while len(buf) % 4: buf.append(0)
out = struct.pack('<III', 0x46546C67, 2, 12+8+len(js)+8+len(buf))
out += struct.pack('<II', len(js), 0x4E4F534A) + js
out += struct.pack('<II', len(buf), 0x004E4942) + bytes(buf)
dst = os.path.join(OUT, 'SpiritedGirl-G9-universal-dials.glb')
open(dst, 'wb').write(out)
manifest['output'] = dict(glb=os.path.basename(dst), bytes=len(out),
                          sha256=hashlib.sha256(out).hexdigest())
json.dump(manifest, open(os.path.join(OUT, 'g9_character_manifest.json'), 'w'), indent=1)
print('WROTE', dst, len(out), manifest['output']['sha256'])
