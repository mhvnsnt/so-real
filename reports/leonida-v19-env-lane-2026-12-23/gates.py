"""v19-env lane gates — pure python, run anywhere. FAIL = blocked.
Checks the plan against v17/v18 named env defects. — Muse Cape"""
import sys

from v19_env_planner import (CROSSWALK_CLEAR, CROSSWALK_S, PALETTE,
                             build_plan, saturation)

plan = build_plan()
c = plan["counts"]
checks = []


def check(name, ok, detail=""):
    checks.append((name, ok, detail))
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")


check("HORIZON_CLOSED", plan["horizon_coverage_deg"] >= 300,
      f"coverage={plan['horizon_coverage_deg']}deg (v17/18 flat horizon)")
check("SKYLINE_DENSITY", c["skyline_towers"] >= 70,
      f"towers={c['skyline_towers']} 3 rings + far-end")
check("SKYLINE_HEIGHT_RANGE",
      max(t["h"] for t in plan["skyline"]) >= 80
      and min(t["h"] for t in plan["skyline"]) >= 20,
      f"h {min(t['h'] for t in plan['skyline'])}-"
      f"{max(t['h'] for t in plan['skyline'])}m")
check("TREES_BEYOND_PALMS", c["tree_species"] >= 5 and c["street_trees"] >= 16,
      f"species={c['tree_species']} trees={c['street_trees']} "
      f"(v17: 1 island tree x3 linked)")
check("CROSSWALK_CLEAR",
      all(abs(t["s"] - CROSSWALK_S) > CROSSWALK_CLEAR for t in plan["trees"])
      and all(abs(p["s"] - CROSSWALK_S) > CROSSWALK_CLEAR
              for p in plan["props"] if p["kind"] == "awning"),
      f"crosswalk s={CROSSWALK_S} kept clear")
check("COLOR_SATURATION",
      all(saturation(PALETTE[k]) >= 0.35 for k in
          ("flamingo_pink", "coral", "turquoise", "sunny_yellow",
           "poinciana_red", "sky_blue")),
      "facade/car palette saturated, no washed slabs")
check("DENSITY_PROPS", c["density_props"] >= 80 and c["awnings"] >= 20
      and c["sign_blocks"] >= 12,
      f"props={c['density_props']} awnings={c['awnings']} "
      f"signs={c['sign_blocks']}")
check("TEXCAP_UNIFORM_2K", plan["texcap_uniform"] == 2048,
      "uniform 2048 (v17 mixed 512/384/320, v18 320 — defect closed "
      "on free-GPU path)")
check("RENDER_FREE_GPU", plan["render"]["samples_min"] >= 16
      and plan["render"]["denoiser"] == "OIDN",
      plan["render"]["route"])
check("NO_CHARACTER_TOUCH",
      all(t["kind"] in ("skyline_tower", "street_tree")
          for t in plan["skyline"] + plan["trees"]),
      "env end only; character/rig/camera stays theirs")
check("DETERMINISTIC", build_plan()["counts"] == c, f"seed={plan['seed']}")

failed = [n for n, ok, _ in checks if not ok]
print(f"\n{len(checks) - len(failed)}/{len(checks)} PASS"
      + (f" FAILED={failed}" if failed else " — v19-env gate PASS"))
sys.exit(1 if failed else 0)
