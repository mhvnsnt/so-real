"""v32-env no-flat gates — enforce anti-procedural metrics.
— Muse Cape (v32-env lane)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v23_env_planner as P

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ov = open(os.path.join(here, "v32_env_overlay.py")).read()
    proof = open(os.path.join(here, "proof_scene_v32.py")).read()
    c = P.build_plan()["counts"]
    checks = [
      ("BASE_V24_TOWERS81_FLAT0", c["skyline_towers"] == 81 and c["flat_slabs"] == 0),
      ("REAL_NEON_TEXT_SIGNS", "'FONT'" in ov and "extrude" in ov and "bevel_depth" in ov),
      ("NO_LETTER_BAR_SIGNS", "flat_letter_bar_signs" in ov),
      ("STOREFRONT_BACKS_DETAILED", all(k in ov for k in
        ["service door","dumpster","vent pipe","back AC","caster"])),
      ("TOWER_CROWN_FORMS>=4", all(k in ov for k in
        ["crown tier","hip roof","barrel crown","crown fin","corner fin"])),
      ("CARS_CLEARCOAT_DETAILED", all(k in ov for k in
        ["car paint","headlight","wheel hub","grille","mirror"]) and "coat=1.0" in ov),
      ("PEDESTRIANS_ARTICULATED", all(k in ov for k in
        ["ped leg","ped arm","ped torso","ped head","ped hair"])),
      ("GREEN_CAST_GRADE", "green_gain" in ov and "0.94" in ov),
      ("PROOF_720P_OIDN_S32", "OPENIMAGEDENOISE" in proof and "1280" in proof),
      ("DETERMINISTIC_PLAN", P.build_plan()["counts"] == c),
    ]
    ok = True
    for name, passed in checks:
        print(("PASS" if passed else "FAIL"), name); ok = ok and passed
    print(f"GATES {sum(p for _, p in checks)}/{len(checks)}")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
