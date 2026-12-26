#!/usr/bin/env python3
"""Gate: casting work-history archive manifest exact counts. Muse Fringe.
Usage: gate.py [--online]  (--online also verifies release asset digests via gh)"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(os.path.join(HERE, "MANIFEST.json")))
r = json.load(open(os.path.join(HERE, "REGISTRY.json")))
checks = []
def chk(name, ok): checks.append((name, bool(ok)))
chk("files_exact_1650", len(m["files"]) == 1650 == m["counts"]["files"] == r["files"])
chk("bytes_exact", sum(f["bytes"] for f in m["files"]) == 2113038557 == m["counts"]["bytes"] == r["bytes"])
chk("held_zero", m["counts"]["held"] == 0 and not m["held"])
chk("symlink_1", len(m["symlinks"]) == 1)
chk("parts_6", len(m["release"]["parts"]) == 6)
chk("parts_files_sum", sum(p["files"] for p in m["release"]["parts"]) == 1650)
chk("parts_payload_sum", sum(p["payload_bytes"] for p in m["release"]["parts"]) == 2113038557)
chk("sha256_all", all(len(f["sha256"]) == 64 for f in m["files"]))
chk("paths_unique", len({f["path"] for f in m["files"]}) == 1650)
chk("registry_tag", r["release_tag"] == m["release"]["tag"] == "casting-history-2026-12-26")
if "--online" in sys.argv:
    out = subprocess.check_output(["gh", "release", "view", r["release_tag"], "--repo", "mhvnsnt/so-real",
                                   "--json", "assets"], text=True)
    assets = {a["name"]: a for a in json.loads(out)["assets"]}
    bad = [p["asset"] for p in m["release"]["parts"]
           if assets.get(p["asset"], {}).get("digest") != "sha256:" + p["sha256"]
           or assets.get(p["asset"], {}).get("size") != p["bytes"]]
    chk("release_digests_bad_empty", not bad)
    if bad: print("bad=", bad)
for n, ok in checks: print(("PASS" if ok else "FAIL"), n)
print(f"GATE {'PASS' if all(o for _, o in checks) else 'FAIL'} {sum(o for _, o in checks)}/{len(checks)}")
sys.exit(0 if all(o for _, o in checks) else 1)
