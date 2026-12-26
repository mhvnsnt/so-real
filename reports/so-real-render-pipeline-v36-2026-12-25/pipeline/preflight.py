#!/usr/bin/env python3
"""Preflight gates: quality floor + cache manifest. Fail loud, fast.
Signed: Muse Fringe."""
import os, sys, hashlib, json
floor = dict(SAMPLES=(2,'>='), ATHR=(0.08,'<='), BOUNCES=(6,'>='),
             RESX=(1280,'>='), RESY=(720,'>='), TEXCAP=(512,'>='),
             GIRL_CAP=(768,'>='), PROP_CAP=(384,'>='), PED_CAP=(768,'>='))
bad = []
for k,(v,op) in floor.items():
    got = float(os.environ.get(k, v))
    if (op=='>=' and got < v) or (op=='<=' and got > v): bad.append((k,got,op,v))
if os.environ.get('DENOISE','1') != '1': bad.append(('DENOISE',0,'==',1))
if bad: print('QUALITYGATE FAIL', bad); sys.exit(2)
print('QUALITYGATE PASS floor=v35')
# cache manifest: hash scene + assets so unchanged inputs reuse frames
work = os.environ.get('WORK','.')
man = {}
for name in ['scene.py','megami-a2only.glb','trio_baked_action.json']:
    p = os.path.join(work, name)
    if os.path.exists(p):
        man[name] = hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
print('CACHE-MANIFEST', json.dumps(man))
