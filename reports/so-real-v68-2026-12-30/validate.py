#!/usr/bin/env python3
"""So Real v68 validate - Muse Fringe"""
import json, os, struct
B = os.path.expanduser('~/workspace/so-real-v68')
for f in ['scene_v68.py', 'render68.sh', 'patch68.py', 'REPORT.md',
          'still-v68-interior.png', 'still-v68-drive.png', 'still-v68-front.png',
          'interiors_living_clothing.json']:
    assert os.path.isfile(f'{B}/{f}'), f
    print('file', f, os.path.getsize(f'{B}/{f}'))
for f in ['still-v68-interior.png', 'still-v68-drive.png', 'still-v68-front.png']:
    d = open(f'{B}/{f}', 'rb').read(24)
    w, h = struct.unpack('>II', d[16:24])
    print(f, w, h); assert (w, h) == (1280, 720), f
src = open(f'{B}/scene_v68.py').read()
for k in ['CAFE v68 enterable interior', 'apply_drive_pose',
          'authored door-open seated-entry pose', 'no GTA clip claimed',
          "CAMMODE=drive", "'cafe'"]:
    assert k in src, k
for log in ['render68-cafe.log', 'render68-drive.log', 'render68-front.log']:
    t = open(f'{B}/{log}').read()
    assert 'QUALITYGATE' in t and 'STILL DONE' in t, log
    assert 'SOLE-LOCK-GATE' in t and 'EXACTSELFCOLL' in t, log
    print(log, 'gates ok')
d = json.load(open(f'{B}/interiors_living_clothing.json'))
print('interiors json keys', len(d))
print('VALIDATE PASS')
