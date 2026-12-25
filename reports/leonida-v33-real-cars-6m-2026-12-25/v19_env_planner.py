"""Leonida v19 ENV lane planner — our end of meet-in-the-middle.

Pure-python, deterministic layout planner (no bpy, no assets) for the
color/texture/density treatment grafted onto the other agent's v18 scene:
horizon skyline, trees beyond palms, saturated Miami color palette,
street-density props, car-paint palette. The bpy builder
(v19_env_graft.py) consumes this plan inside their scene.py frame
(s = along-street metres, perp = across-street metres, matching their
v16 _street_box convention). Character/rig/camera/real-asset end is
theirs — nothing here touches it.

Run: python3 v19_env_planner.py  -> writes MANIFEST.json, prints counts.
— Muse Cape (v19-env lane)
"""
import colorsys
import json
import math
import random

SEED = 20261223

# Our v14 strength: textured/colored city. Saturated Leonida/Miami palette,
# every entry checked for saturation by gates.py (no washed-out slabs).
PALETTE = {
    "flamingo_pink": (0.96, 0.45, 0.62),
    "coral": (0.98, 0.52, 0.38),
    "turquoise": (0.16, 0.78, 0.75),
    "seafoam": (0.45, 0.90, 0.72),
    "sunny_yellow": (0.99, 0.83, 0.25),
    "mango": (0.99, 0.65, 0.20),
    "lilac": (0.72, 0.58, 0.92),
    "sky_blue": (0.35, 0.65, 0.98),
    "palm_green": (0.20, 0.62, 0.30),
    "poinciana_red": (0.92, 0.22, 0.16),
    "stucco_white": (0.96, 0.93, 0.87),
    "terracotta": (0.80, 0.42, 0.28),
}
FACADE_COLORS = ["flamingo_pink", "coral", "turquoise", "seafoam",
                 "sunny_yellow", "mango", "lilac", "sky_blue",
                 "stucco_white", "terracotta"]
CAR_PAINTS = ["flamingo_pink", "turquoise", "sunny_yellow", "coral",
              "lilac", "sky_blue", "poinciana_red", "seafoam"]

# Trees beyond palms: species, canopy radius m, trunk height m, canopy color.
TREE_SPECIES = {
    "banyan":         {"canopy_r": 4.2, "trunk_h": 3.4, "color": "palm_green"},
    "live_oak":       {"canopy_r": 3.6, "trunk_h": 3.0, "color": "palm_green"},
    "sea_grape":      {"canopy_r": 2.2, "trunk_h": 1.8, "color": "seafoam"},
    "royal_poinciana": {"canopy_r": 3.4, "trunk_h": 3.2, "color": "poinciana_red"},
    "mango":          {"canopy_r": 2.8, "trunk_h": 2.6, "color": "palm_green"},
    "gumbo_limbo":    {"canopy_r": 3.0, "trunk_h": 3.6, "color": "terracotta"},
}

CROSSWALK_S = -13.5          # their v16/v17 crosswalk position, keep clear
CROSSWALK_CLEAR = 3.5


def saturation(rgb):
    return colorsys.rgb_to_hsv(*rgb)[1]


def horizon_skyline(rng):
    """Three depth rings of skyline towers closing the flat horizon
    (v17/v18 named defect: background slab buildings, flat horizon).
    Rings sit beyond the footprint buildings on both sides + far end."""
    towers = []
    rings = [  # (perp distance range, height range, count per side)
        ((48, 62), (22, 42), 14),
        ((70, 92), (35, 68), 12),
        ((100, 135), (55, 105), 10),
    ]
    for depth, ((plo, phi), (hlo, hhi), per_side) in enumerate(rings):
        for side in (-1, 1):
            for i in range(per_side):
                s = -95 + (190.0 * i / max(per_side - 1, 1)) + rng.uniform(-4, 4)
                towers.append({
                    "kind": "skyline_tower", "ring": depth, "side": side,
                    "s": round(s, 2),
                    "perp": round(side * rng.uniform(plo, phi), 2),
                    "w": round(rng.uniform(12, 24), 2),
                    "d": round(rng.uniform(12, 22), 2),
                    "h": round(rng.uniform(hlo, hhi), 2),
                    "color": FACADE_COLORS[rng.randrange(len(FACADE_COLORS))],
                    "window_emissive": round(rng.uniform(0.15, 0.45), 3),
                })
    # Far-end closure across the street axis (camera looks down-street).
    for i in range(9):
        towers.append({
            "kind": "skyline_tower", "ring": 1, "side": 0,
            "s": round(rng.uniform(105, 140), 2),
            "perp": round(-70 + 17.5 * i + rng.uniform(-4, 4), 2),
            "w": round(rng.uniform(14, 26), 2),
            "d": round(rng.uniform(12, 22), 2),
            "h": round(rng.uniform(38, 88), 2),
            "color": FACADE_COLORS[rng.randrange(len(FACADE_COLORS))],
            "window_emissive": round(rng.uniform(0.15, 0.45), 3),
        })
    return towers


def street_trees(rng):
    """Trees beyond palms along both sidewalks (v17: 3 linked duplicates
    of one island tree). Species cycle, crosswalk kept clear."""
    species = list(TREE_SPECIES)
    trees = []
    for side in (-1, 1):
        s = -52.0
        k = 0
        while s <= 52.0:
            if abs(s - CROSSWALK_S) > CROSSWALK_CLEAR:
                sp = species[(k + (0 if side < 0 else 3)) % len(species)]
                spec = TREE_SPECIES[sp]
                trees.append({
                    "kind": "street_tree", "species": sp, "side": side,
                    "s": round(s + rng.uniform(-1.2, 1.2), 2),
                    "perp": round(side * rng.uniform(6.3, 7.1), 2),
                    "canopy_r": spec["canopy_r"],
                    "trunk_h": spec["trunk_h"],
                    "color": spec["color"],
                    "scale": round(rng.uniform(0.85, 1.2), 3),
                })
                k += 1
            s += rng.uniform(8.5, 11.5)
    return trees


def density_props(rng):
    """Color/density graft: awnings, planters, benches, bike racks,
    bus stop, signage color blocks — our v14 density, on their street."""
    props = []
    for side in (-1, 1):
        for i, s in enumerate(range(-48, 52, 8)):
            if abs(s - CROSSWALK_S) <= CROSSWALK_CLEAR:
                continue
            props.append({
                "kind": "awning", "side": side, "s": float(s),
                "perp": round(side * 8.6, 2), "w": 5.6, "d": 1.7,
                "h": 3.1,
                "color": FACADE_COLORS[(i + (0 if side < 0 else 5))
                                       % len(FACADE_COLORS)],
            })
            props.append({
                "kind": "planter", "side": side,
                "s": round(s + 3.4, 2), "perp": round(side * 5.9, 2),
                "color": "terracotta", "plant_color": "palm_green",
            })
        for s in (-38, -6, 22, 44):
            props.append({"kind": "bench", "side": side, "s": float(s),
                          "perp": round(side * 6.0, 2), "color": "turquoise"})
            props.append({"kind": "bike_rack", "side": side,
                          "s": float(s + 2), "perp": round(side * 5.8, 2),
                          "color": "sky_blue"})
        props.append({"kind": "bus_stop", "side": side,
                      "s": 12.0 if side > 0 else -30.0,
                      "perp": round(side * 6.4, 2), "color": "seafoam"})
        for i, s in enumerate(range(-44, 48, 12)):
            props.append({
                "kind": "sign_block", "side": side, "s": float(s + 1),
                "perp": round(side * 8.9, 2), "h": round(4.2 + (i % 3), 2),
                "color": FACADE_COLORS[(i * 3 + (0 if side < 0 else 2))
                                       % len(FACADE_COLORS)],
                "emissive": 0.55,
            })
    return props


def build_plan():
    rng = random.Random(SEED)
    towers = horizon_skyline(rng)
    trees = street_trees(rng)
    props = density_props(rng)
    # Angular horizon coverage from street centre (degrees of azimuth
    # with a tower within +-6 deg), gate checks closure.
    covered = set()
    for t in towers:
        az = math.degrees(math.atan2(t["perp"], t["s"])) % 360
        for d in range(-6, 7):
            covered.add(int(az + d) % 360)
    return {
        "lane": "v19-env (color/texture/density/horizon/trees) — Muse Cape",
        "base": "other agent v18 1e75506 scene (character/rig/camera theirs)",
        "seed": SEED,
        "palette": {k: list(v) for k, v in PALETTE.items()},
        "car_paints": CAR_PAINTS,
        "texcap_uniform": 2048,
        "render": {"samples_min": 16, "denoiser": "OIDN",
                   "route": "Colab T4 / Oracle free GPU, $0, in-engine Blender"},
        "horizon_coverage_deg": len(covered),
        "counts": {
            "skyline_towers": len(towers),
            "street_trees": len(trees),
            "tree_species": len({t["species"] for t in trees}),
            "density_props": len(props),
            "awnings": sum(1 for p in props if p["kind"] == "awning"),
            "sign_blocks": sum(1 for p in props if p["kind"] == "sign_block"),
        },
        "skyline": towers,
        "trees": trees,
        "props": props,
    }


if __name__ == "__main__":
    plan = build_plan()
    with open("MANIFEST.json", "w") as f:
        json.dump(plan, f, indent=1)
    print(json.dumps(plan["counts"], indent=1))
    print("horizon_coverage_deg", plan["horizon_coverage_deg"])
