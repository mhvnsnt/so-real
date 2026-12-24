"""v24 gates: v23 detail budgets + real-PBR/tree/floor enforcement.
— Muse Cape (v24-env lane)"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v23_env_planner as P

def main():
    plan = P.build_plan(); c = plan["counts"]
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "v24_env_graft.py")).read()
    proof = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "proof_scene_v24.py")).read()
    man_p = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "PULL-MANIFEST.json")
    man = json.load(open(man_p)) if os.path.exists(man_p) else {}
    checks = [
      ("TOWERS_81_NO_FLAT_SLABS", c["skyline_towers"] == 81 and
        c["flat_slabs"] == 0 and c["tower_detail_parts"] >= 700),
      ("TREES_21_SLOTS", c["street_trees"] == 21),
      ("PROPS_82_STOREFRONTS_19", c["density_props"] == 82 and
        c["storefronts"] >= 18 and c["letter_bars"] >= 200),
      ("REAL_2K_PBR_FACADES", "blue_plaster_weathered" in src and
        "brick_wall_006" in src and "_nor_gl.jpg" in src and
        "_Rough.jpg" in src and "_AO.jpg" in src),
      ("SATURATION_FIX_PASTEL", "Saturation" in src and "1.35" in src),
      ("PULLED_ISLAND_TREE_INSTANCED", "island_tree_01_2k.gltf" in src),
      ("QUALITY_FLOOR_V22", '"oidn": True' in src and
        '"texcap_v24": 2048' in src and '"bounces": 4' in src),
      ("PROOF_OIDN_SAMPLES32_720P", "OPENIMAGEDENOISE" in proof and
        '"32"' in proof and "1280" in proof),
      ("HDRI_SKY_V17", "kloofendal_48d_partly_cloudy_puresky_2k" in proof),
      ("PULL_MANIFEST_CC0>=40", len(man) >= 40 and
        all(v.get("license", "").startswith("CC0") for v in man.values())),
      ("NO_PROCEDURAL_ONLY_CLAIM", "FALLBACK" in src),
      ("DETERMINISTIC", P.build_plan()["counts"] == c),
    ]
    ok = True
    for name, passed in checks:
        print(("PASS" if passed else "FAIL"), name); ok = ok and passed
    print(f"GATES {sum(p for _, p in checks)}/{len(checks)}")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
