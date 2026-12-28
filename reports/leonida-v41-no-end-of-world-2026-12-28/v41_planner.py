"""v41 no-end-of-world planner — deterministic. Road continues both ends,
curving away, cross streets, horizon ring, facade-relief buildings.
— Muse Cape (v41 lane)"""
import json, math, os, random
rng = random.Random(20261228)
plan = {"seed": 20261228, "hero_s": [-85, 85], "road_segments": [],
        "cross_streets": [], "horizon": [], "buildings": [],
        "defaults": {"road": "v41_continuation_both_ends",
                     "horizon": "v41_skyline_ring_fog",
                     "facade": "v41_relief_2k_pbr",
                     "cars": "fringe_carconcept_clearcoat",
                     "sky": "ours_v33_hdri_glossy"}}
# road: hero straight, then segments curving (perp grows quadratically)
for sign in (-1, 1):
    for i in range(14):
        s0 = sign * (85 + i * 14); s1 = sign * (85 + (i + 1) * 14)
        def perp(s): return sign * 0.0016 * max(0, abs(s) - 85) ** 2
        plan["road_segments"].append({
            "id": f"v41 road {'E' if sign>0 else 'W'}{i}", "s0": s0, "s1": s1,
            "p0": round(perp(s0), 2), "p1": round(perp(s1), 2), "w": 10.4})
    for cs in (105, 150, 205):
        plan["cross_streets"].append({"id": f"v41 cross {sign*cs}",
            "s": sign * cs, "perp": round(sign * 0.0016 * (cs - 85) ** 2, 2),
            "len": 460, "w": 9.0})
# horizon ring 360, two depths, aerial-perspective fade baked per ring
for ring, (rad, n, hmin, hmax, fade) in enumerate(
        [(380, 40, 22, 70, 0.62), (560, 44, 35, 115, 0.82)]):
    for i in range(n):
        plan["horizon"].append({"id": f"v41 horizon r{ring}-{i}",
            "angle_deg": round(i * 360 / n + ring * 4, 1), "radius": rad,
            "h": round(rng.uniform(hmin, hmax), 1),
            "w": round(rng.uniform(22, 44), 1), "fade": fade})
# facade-relief buildings lining continuation both sides/ends
signs = ["CAFE SOL", "HOTEL MAR", "BAR AZUL", "TACOS", "CLUB NEON",
         "PIZZA", "GYM", "SALON", "MARKET", "BARBER"]
for sign in (-1, 1):
    for i in range(12):
        s = sign * (95 + i * 15)
        base_perp = sign * 0.0016 * max(0, abs(s) - 85) ** 2
        for side in (-1, 1):
            plan["buildings"].append({
                "id": f"v41 bld {s:+d}{'N' if side>0 else 'S'}",
                "s": s, "perp": round(base_perp + side * 16, 2),
                "w": 13, "d": 12, "h": round(rng.uniform(12, 34), 1),
                "floors": rng.randint(3, 9), "side": side,
                "sign": signs[(i + (side > 0)) % len(signs)],
                "tint": [round(rng.uniform(0.55, 1.0), 2) for _ in range(3)]})
plan["ground"] = {"disc_radius": 680, "blend_rings": [180, 320, 480, 680]}
plan["fog"] = {"density": 0.0016, "color": [0.72, 0.80, 0.88]}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v41_plan.json")
json.dump(plan, open(out, "w"), indent=1)
print("plan road", len(plan["road_segments"]), "cross",
      len(plan["cross_streets"]), "horizon", len(plan["horizon"]),
      "buildings", len(plan["buildings"]))
# — Muse Cape (v41 lane)
