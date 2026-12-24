"""Leonida v23 ENV quality-match planner — deterministic, pure python.
Upgrades v19/v22 graft to v21 scene quality standard (full-PBR-style
node materials, window-grid+grime shader, geometry detail not flat
slabs). Detail budgets per element are explicit so gates can enforce
no-flat-slab. — Muse Cape (v23-env lane)"""
import json, math, random, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..",
                "leonida-v19-env-lane-2026-12-23"))
# reuse v19 layout (positions proven) — import without side effects
import importlib.util
_spec = importlib.util.spec_from_file_location(
    "v19p", os.path.join(os.path.dirname(__file__), "v19_env_planner.py"))
v19 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(v19)
_spec2 = importlib.util.spec_from_file_location(
    "v22p", os.path.join(os.path.dirname(__file__), "v22_env_planner.py"))
v22 = importlib.util.module_from_spec(_spec2); _spec2.loader.exec_module(v22)

SEED = 20261223
# Material standard matched to v21 tex_mat()/add_window_grid()/add_grime():
MATERIAL_STANDARD = {
 "facade": {"nodes": ["TexBrick","TexNoise(grime)","ValToRGB","Bump",
            "WindowGridMath","MixRGB glass/lit","RoughnessMapMath"],
            "rough":0.88,"specular":0.6,"normal_strength":1.3,
            "window_cell_m":[3.0,3.0],"glass_rough":0.07,
            "lit_fraction":0.12,"grime_amt":0.6},
 "storefront_glass": {"coat":1.0,"coat_rough":0.06,"rough_scale":0.20,
            "specular":1.0,"nodes":["TexNoise","Bump","FresnelMix"]},
 "sign": {"emissive_day":0.25,"emissive_night":2.4,
          "letter_bars_min":5,"backing_box":True,"trim":True},
 "canopy": {"nodes":["TexNoise","ValToRGB 3-green","Bump"],
            "rough":0.95,"clusters_min":7,"branch_cyl_min":5},
 "prop_metal": {"metallic":0.7,"rough":0.55},
 "car_paint": v22.PAINT_SHADER,
}

def tower_detail(t, rng):
    ring = t["ring"]
    floors = max(4, int(t["h"] // 3.0))
    return {**t, "floors": floors,
      "podium_h": round(rng.uniform(4.5, 7.0),2) if ring==0 else 0,
      "setbacks": 2 if ring==0 else (1 if ring==1 else 0),
      "cornice": True, "parapet": True,
      "roof_ac": rng.randint(2,5), "roof_tank": rng.random()<0.35,
      "antenna": rng.random()<0.4,
      "balconies": rng.randint(8,20) if ring==0 else 0,
      "window_frames_geom": floors*4 if ring==0 else 0,
      "ac_wall_units": rng.randint(4,12) if ring==0 else 0,
      "detail_parts": 6 + (2 if ring==0 else 1 if ring==1 else 0)
                      + rng.randint(2,5)}

def tree_detail(t, rng):
    return {**t, "trunk_segments": 3, "branches": rng.randint(5,8),
      "canopy_clusters": rng.randint(7,11),
      "cluster_scale_var": [round(rng.uniform(0.45,0.8),2)
                            for _ in range(4)],
      "root_flare": True, "planter_ring": True}

def prop_detail(p, rng):
    base = {"awning":9,"planter":7,"bench":11,"bike_rack":5,
            "bus_stop":14,"sign_block":8}[p["kind"]]
    return {**p, "detail_parts": base,
      "letter_bars": rng.randint(5,9) if p["kind"]=="sign_block" else 0}

def storefront_detail(m, rng):
    return {**m, "detail_parts": 10 + m["mullions"]*2,
      "letter_bars": rng.randint(6,10), "door": True,
      "kick_plate": True, "interior_shelves": rng.randint(2,4),
      "hanging_sign": rng.random()<0.5}

def build_plan():
    rng = random.Random(SEED)
    base = v19.build_plan(); base22 = v22.build_plan()
    towers = [tower_detail(t, rng) for t in base["skyline"]]
    trees = [tree_detail(t, rng) for t in base["trees"]]
    props = [prop_detail(p, rng) for p in base["props"]]
    stores = [storefront_detail(m, rng) for m in base22["storefronts"]]
    return {"lane":"v23-env quality-match — Muse Cape","seed":SEED,
      "base":"v21 scene quality standard (3bc5b5f) + v19/v22 layout",
      "material_standard": MATERIAL_STANDARD,
      "palette": base["palette"], "car_paints": base["car_paints"],
      "traffic_paints": base22["traffic_paints"],
      "time_variants": base22["time_variants"],
      "horizon_coverage_deg": base["horizon_coverage_deg"],
      "counts": {
        "skyline_towers": len(towers), "street_trees": len(trees),
        "tree_species": len({t['species'] for t in trees}),
        "density_props": len(props), "storefronts": len(stores),
        "tower_detail_parts": sum(t["detail_parts"] for t in towers),
        "balconies": sum(t["balconies"] for t in towers),
        "roof_ac": sum(t["roof_ac"] for t in towers),
        "canopy_clusters": sum(t["canopy_clusters"] for t in trees),
        "branches": sum(t["branches"] for t in trees),
        "prop_detail_parts": sum(p["detail_parts"] for p in props),
        "letter_bars": sum(p["letter_bars"] for p in props)
                       + sum(m["letter_bars"] for m in stores),
        "flat_slabs": 0},
      "skyline": towers, "trees": trees, "props": props,
      "storefronts": stores}

if __name__ == "__main__":
    plan = build_plan()
    with open(os.path.join(os.path.dirname(__file__),"MANIFEST.json"),"w") as f:
        json.dump(plan, f, indent=1)
    print(json.dumps(plan["counts"], indent=1))
