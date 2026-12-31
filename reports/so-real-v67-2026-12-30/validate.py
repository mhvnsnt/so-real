#!/usr/bin/env python3
"""So Real v67 validate - Muse Fringe"""
import json, os, subprocess
B=os.path.expanduser('~/workspace/so-real-v67')
d=json.load(open(f'{B}/interiors_living_clothing.json'))
print('json keys',sorted(d)[:20])
s=json.dumps(d)
for k in ['1745','737','7406','6311','3017']:
    print(k, k in s.replace(',',''))
for f in ['scene_v67.py','render67.sh','INTERIORS_LIVING_CLOTHING.md']:
    assert os.path.isfile(f'{B}/{f}'), f
print('VALIDATE PASS')
