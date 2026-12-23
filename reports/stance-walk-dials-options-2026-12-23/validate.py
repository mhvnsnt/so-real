import json, hashlib, pathlib
root = pathlib.Path.home() / "workspace/so-real-stance-walk-dials-dec23"
d = json.load(open(root / "stance_walk_dials.json"))
# v17 defaults must equal scene.py values (read from scene, not memory)
scene = (pathlib.Path.home() / "workspace/universal-walk-leonida-v17/work/scene.py").read_text()
checks = {
    "kiriko sway_amp 0.045": "sway_amp, hip_shift, bounce = 0.045, 0.018" in scene,
    "adri sway_amp 0.075": "sway_amp, hip_shift, bounce = 0.075, 0.028" in scene,
    "kiriko hip cock 0.055": "0.055 if girl=='kiriko'" in scene,
    "kiriko contrapposto": "contrapposto: weight on left leg" in scene,
    "adri toe tap 0.28": "_toeL,_toeR = 0.0,0.28*_tap" in scene,
    "hands clasped": "hands clasped front, bright idle" in scene,
}
for k, v in checks.items():
    print(("PASS " if v else "FAIL ") + k)
    assert v, k
# ranges contain v17 values
for sec in ("stance_dials", "walk_dials"):
    for dial in d[sec]:
        r = dial["range"]
        if isinstance(r, list):
            for girl, val in dial["v17"].items():
                vals = val if isinstance(val, list) else [val]
                for x in vals:
                    assert r[0] <= x <= r[1], (dial["id"], girl, x, r)
print(f"PASS ranges contain v17 defaults ({len(d['stance_dials'])} stance + {len(d['walk_dials'])} walk dials)")
# v17 video unchanged
h = hashlib.sha256((pathlib.Path.home() / "workspace/universal-walk-leonida-v17/universal-walk-leonida-v17.mp4").read_bytes()).hexdigest()
print("v17 video sha256", h)
assert h == d["v17_locked"]["video_sha256"], "v17 changed!"
print("PASS v17 unchanged, nothing applied")
print(f"variants NOT APPROVED: {[v['name'] for v in d['variant_presets_NOT_APPROVED']]}")
