"""v34 combined gates. — Muse Cape (v34-combined lane)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import combined_graft, integrate_combined

def main():
    checks = []
    opts = combined_graft.load_options()
    checks.append(("OPTIONS_7_CATEGORIES", len(opts) == 7))
    checks.append(("DEFAULT_CARS_FRINGE", opts["cars"] == "fringe_carconcept_clearcoat"))
    checks.append(("DEFAULT_SKY_OURS", opts["sky_reflections"] == "ours_v33_hdri_glossy"))
    checks.append(("DEFAULT_STREETS_OURS", opts["streets"] == "ours_v32_v24_pbr"))
    checks.append(("DEFAULT_CHARS_FRINGE", opts["characters"] == "fringe_v31"))
    scene = sys.argv[1] if len(sys.argv) > 1 else "/tmp/sr/fringe_v32_scene.py"
    src = open(scene).read()
    out, changed = integrate_combined.integrate(src)
    out2, changed2 = integrate_combined.integrate(out)
    checks.append(("GRAFT_INSERTED", changed and integrate_combined.MARK in out))
    checks.append(("IDEMPOTENT", not changed2 and out2 == out))
    checks.append(("ZERO_DELETIONS", integrate_combined.verify_no_deletion(src, out)))
    compile(out, "scene_combined.py", "exec")
    checks.append(("COMPILE_PASS", True))
    checks.append(("FRINGE_CENTRE_KEPT", "CX, CY = -1042.0, -890.0" in out))
    checks.append(("TOWN_SCOPE_DOC", os.path.exists(os.path.join(HERE, "TOWN-SCOPE.md"))))
    for name, ok in checks:
        print(name, "PASS" if ok else "FAIL")
    print(f"{sum(ok for _, ok in checks)}/{len(checks)} PASS")
    assert all(ok for _, ok in checks)

if __name__ == "__main__":
    main()
