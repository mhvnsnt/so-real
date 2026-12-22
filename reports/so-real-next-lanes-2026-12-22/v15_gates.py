import json, sys
m = json.load(open("v15_manifest.json"))
assert m["frames"] == 60 and m["res"] == [1280, 720]
assert m["texcap_target"] >= 2048 and m["oidn"]
print("V15 MANIFEST GATES PASS", m["gates"])
