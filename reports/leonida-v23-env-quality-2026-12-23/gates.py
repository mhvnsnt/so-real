"""v23 quality gates — enforce detail/material budgets, no flat slabs.
— Muse Cape (v23-env lane)"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v23_env_planner as P

def main():
    plan = P.build_plan(); c = plan["counts"]; ms = plan["material_standard"]
    checks = [
      ("TOWERS_81", c["skyline_towers"] == 81),
      ("HORIZON_COVERAGE>=300", plan["horizon_coverage_deg"] >= 300),
      ("NO_FLAT_SLABS", c["flat_slabs"] == 0 and
        all(t["cornice"] and t["parapet"] and t["roof_ac"] >= 2
            for t in plan["skyline"])),
      ("TOWER_DETAIL>=700", c["tower_detail_parts"] >= 700),
      ("BALCONIES>=250", c["balconies"] >= 250),
      ("ROOF_AC>=200", c["roof_ac"] >= 200),
      ("NEAR_RING_PODIUM_SETBACK", all(t["podium_h"] > 0 and
        t["setbacks"] == 2 for t in plan["skyline"] if t["ring"] == 0)),
      ("TREES_21_6SPECIES", c["street_trees"] == 21 and c["tree_species"] == 6),
      ("CANOPY_CLUSTERS>=7_PER_TREE", all(t["canopy_clusters"] >= 7
        for t in plan["trees"]) and c["canopy_clusters"] >= 147),
      ("BRANCHES>=5_PER_TREE", all(t["branches"] >= 5 for t in plan["trees"])),
      ("PROPS_82_DETAIL>=600", c["density_props"] == 82 and
        c["prop_detail_parts"] >= 600),
      ("STOREFRONTS>=18", c["storefronts"] >= 18),
      ("LETTER_BARS>=200", c["letter_bars"] >= 200),
      ("FACADE_SHADER_STANDARD", ms["facade"]["glass_rough"] == 0.07 and
        len(ms["facade"]["nodes"]) >= 7),
      ("STOREFRONT_COAT_GLASS", ms["storefront_glass"]["coat"] == 1.0),
      ("CAR_PAINT_THEIRS_KEPT", ms["car_paint"]["coat_weight"] == 1.0 and
        ms["car_paint"]["metallic"] == 0.85),
      ("DETERMINISTIC", P.build_plan()["counts"] == c),
    ]
    ok = True
    for name, passed in checks:
        print(("PASS" if passed else "FAIL"), name)
        ok = ok and passed
    print(f"GATES {sum(p for _,p in checks)}/{len(checks)}")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
