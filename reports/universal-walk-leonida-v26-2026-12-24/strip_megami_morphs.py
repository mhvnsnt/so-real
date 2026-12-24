#!/usr/bin/env python3
"""Strip morph targets from Megami served GLB for render RAM (base shape
unchanged: AngelFace/AngelBody already baked into base in served build;
scene strips shape keys at 0 anyway). Buffer bytes untouched, JSON only.
Usage: strip_megami_morphs.py in.glb out.glb - Muse Fringe"""
import struct, json, sys
raw = open(sys.argv[1], 'rb').read()
ln = struct.unpack('<I', raw[12:16])[0]
j = json.loads(raw[20:20+ln]); rest = raw[20+ln:]
n = 0
for m in j.get('meshes', []):
    for pr in m['primitives']:
        n += len(pr.pop('targets', []))
    m.pop('weights', None)
    if 'extras' in m: m['extras'].pop('targetNames', None)
js = json.dumps(j).encode(); js += b' ' * ((4 - len(js) % 4) % 4)
out = b'glTF' + struct.pack('<II', 2, 12 + 8 + len(js) + len(rest)) + struct.pack('<I', len(js)) + b'JSON' + js + rest
open(sys.argv[2], 'wb').write(out)
print('stripped morph targets', n, 'bytes', len(out))
