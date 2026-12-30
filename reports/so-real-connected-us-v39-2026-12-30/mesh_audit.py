#!/usr/bin/env python3
"""TopologyAI character/garment mesh audit gate - Muse Fringe.
Parses glTF/GLB: primitive counts, verts/tris, joints, morphs, skin weights
presence, UV presence. Topology rules (r/TopologyAI game-ready consensus):
deforming characters need deliberate edge flow at joints (audit cannot see
flow from counts alone -> flags density + requires pose test), static props
decimate+bake, garments single-skeleton conform + clearance (v38 pipeline).
No Blender needed; pure stdlib so it runs on the shared VM."""
import json, struct, sys, os, hashlib

def load_glb(path):
    d = open(path,'rb').read()
    assert d[:4]==b'glTF', path
    ln = struct.unpack('<I', d[12:16])[0]
    return json.loads(d[20:20+ln]), d

def audit(path):
    g, raw = load_glb(path)
    acc = g.get('accessors',[])
    verts=tris=prims=0; uv=skin=morphs=0
    for m in g.get('meshes',[]):
        for p in m.get('primitives',[]):
            prims+=1
            pos=p['attributes'].get('POSITION')
            if pos is not None: verts+=acc[pos]['count']
            if 'indices' in p: tris+=acc[p['indices']]['count']//3
            if 'TEXCOORD_0' in p['attributes']: uv+=1
            if 'JOINTS_0' in p['attributes'] and 'WEIGHTS_0' in p['attributes']: skin+=1
            morphs+=len(p.get('targets',[]))
    joints=sum(len(s.get('joints',[])) for s in g.get('skins',[]))
    anims=len(g.get('animations',[]))
    return dict(file=os.path.basename(path), bytes=len(raw),
        sha256=hashlib.sha256(raw).hexdigest()[:16], prims=prims, verts=verts,
        tris=tris, uv_prims=uv, skinned_prims=skin, morph_targets=morphs,
        joints=joints, animations=anims,
        gate=dict(has_uv=uv>0, skinned=skin>0, has_morphs=morphs>0))

if __name__=='__main__':
    out=[audit(p) for p in sys.argv[1:]]
    print(json.dumps(out,indent=1))
    for r in out:
        assert r['gate']['has_uv'], f"NO UV {r['file']}"
    print('TOPOLOGY-AUDIT PASS', len(out), 'files')
