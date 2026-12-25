"""Insert v34 combined graft call into a copy of Fringe v32 scene.py.
Additive only: verifies every original line survives in order.
Idempotent. Usage: integrate_combined.py in_scene.py out_scene.py
— Muse Cape (v34-combined lane)"""
import sys

MARK = "# v34 COMBINED GRAFT (additive, OPTIONS default-best) — Muse Cape"
CALL = MARK + """
try:
    import os as _os, sys as _sys
    _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)),
                                      "..", "leonida-v34-combined-town-2026-12-25"))
    import combined_graft as _cg
    _cg.build(origin=(0, 0), heading_deg=0, ground_z=2.53)
except Exception as _e:
    print("v34 combined graft skipped:", _e)
"""

def integrate(src):
    if MARK in src:
        return src, False
    anchor = "_parked.rotation_euler=(0,0,math.atan2(DIR[1],DIR[0])+math.pi/2)"
    assert anchor in src, "parked-car anchor not found in Fringe scene"
    return src.replace(anchor, anchor + "\n" + CALL, 1), True

def verify_no_deletion(orig, new):
    it = iter(new.splitlines())
    return all(any(line == cand for cand in it) for line in orig.splitlines())

if __name__ == "__main__":
    src = open(sys.argv[1]).read()
    out, changed = integrate(src)
    assert verify_no_deletion(src, out), "DELETION DETECTED"
    compile(out, sys.argv[2], "exec")
    open(sys.argv[2], "w").write(out)
    print(f"integrated changed={changed} lines {len(src.splitlines())}->"
          f"{len(out.splitlines())} deletions=0 compile=PASS")
