import json, math, os
here = os.path.dirname(os.path.abspath(__file__))
p = json.load(open(os.path.join(here, "v41_plan.json")))
angles = sorted(h["angle_deg"] for h in p["horizon"])
gaps = [angles[i+1]-angles[i] for i in range(len(angles)-1)] + \
       [angles[0]+360-angles[-1]]
checks = {
 "road_both_ends_past_260": max(abs(s["s1"]) for s in p["road_segments"]) >= 260
    and min(s["s1"] for s in p["road_segments"]) <= -260,
 "road_curves_away": max(abs(s["p1"]) for s in p["road_segments"]) > 40,
 "cross_streets_6": len(p["cross_streets"]) == 6,
 "horizon_360_no_gap_over_12deg": max(gaps) <= 12,
 "horizon_two_rings_fog_fade": len({h["radius"] for h in p["horizon"]}) == 2
    and max(h["fade"] for h in p["horizon"]) > min(h["fade"] for h in p["horizon"]),
 "ground_disc_520_no_square_edge": p["ground"]["disc_radius"] >= 520,
 "buildings_48_relief_floors": len(p["buildings"]) == 48
    and all(b["floors"] >= 3 for b in p["buildings"]),
 "fog_atmosphere": p["fog"]["density"] > 0,
 "cars_fringe_default_best": p["defaults"]["cars"].startswith("fringe"),
 "proof_3_shots": all(os.path.exists(os.path.join(here, "proof", f))
    for f in ["proof-a-road-continues.png", "proof-b-building-depth.png",
              "proof-c-no-edge-oblique.png"]),
}
for k, v in checks.items(): print(k, "PASS" if v else "FAIL")
assert all(checks.values()); print(f"GATES {len(checks)}/{len(checks)} PASS")
# — Muse Cape
