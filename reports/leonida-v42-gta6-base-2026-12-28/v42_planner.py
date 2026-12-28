"""v42 GTA6-base planner. Buildings come from the real decoded Leonida
layout (leonida.npz: bx,by,bw,bd,bh,bgz footprints+roof heights, the
same data Fringe scene.py extrudes) when GTA6_LAYOUT points at it.
Without it, records are flagged source=standin_footprint so nobody
mistakes proof filler for GTA base. Every building is ground-anchored:
base_z = ground_z - 1.5 (skirt below grade), never floating.
Owner districts kept/reskinned: HOTEL MAR, CLUB VIXEN (Cape Jones),
CAFE SOL, BAR AZUL. — Muse Cape (v42 lane)"""
import json, math, os, random

CX, CY = -1042.0, -890.0  # Fringe hero crop centre, real layout coords
DISTRICT_SIGNS = ["HOTEL MAR", "CLUB VIXEN", "CAFE SOL", "BAR AZUL",
                  "TACOS", "PIZZA", "GYM", "SALON"]

def load_real_layout(path):
    import numpy as np
    d = np.load(path)
    mask = (abs(d["bx"] - CX) < 300) & (abs(d["by"] - CY) < 300)
    out = []
    for x, y, w, dep, h, g in zip(*[d[k][mask] for k in
                                   ("bx", "by", "bw", "bd", "bh", "bgz")]):
        if g + h < 3: continue
        out.append({"id": f"gta6 footprint {int(x)},{int(y)}",
                    "x": float(x - CX), "y": float(y - CY),
                    "w": float(w), "d": float(dep), "h": float(h),
                    "ground_z": float(g), "source": "gta6_decoded_layout"})
    return out

def standin_footprints():
    """Proof-only footprints at hero-street scale, flagged standin.
    Replaced 1:1 by real layout records when GTA6_LAYOUT is set."""
    rng = random.Random(20261228); out = []
    for side in (-1, 1):
        s = -78
        while s < 260:
            w = rng.uniform(11, 20); h = rng.uniform(10, 38)
            out.append({"id": f"standin footprint {s:+.0f}{'N' if side>0 else 'S'}",
                        "x": s + w / 2, "y": side * rng.uniform(15, 19),
                        "w": w, "d": rng.uniform(11, 16), "h": h,
                        "ground_z": 0.0, "source": "standin_footprint"})
            s += w + rng.uniform(2, 6)
    return out

def build_plan():
    path = os.environ.get("GTA6_LAYOUT", "")
    buildings = load_real_layout(path) if path and os.path.exists(path) \
        else standin_footprints()
    for i, b in enumerate(buildings):
        b["base_z"] = round(b["ground_z"] - 1.5, 2)  # skirt below grade
        b["roof_z"] = round(b["ground_z"] + b["h"], 2)
        b["sign"] = DISTRICT_SIGNS[i % len(DISTRICT_SIGNS)] \
            if abs(b["y"]) < 30 and b["h"] > 9 else None
        b["tint"] = [round(0.55 + 0.45 * abs(math.sin(i * 2.7 + k)), 2)
                     for k in range(3)]
    # distant ring: ground-anchored silhouettes only, base below grade
    horizon = [{"angle_deg": round(i * 360 / 56, 1), "radius": 460,
                "w": 30, "d": 24, "h": 34 + (i * 37 % 70),
                "ground_z": 0.0, "base_z": -1.5,
                "source": "distance_silhouette"} for i in range(56)]
    plan = {"seed": 20261228, "layout_source":
            "gta6_decoded_layout" if buildings and
            buildings[0]["source"] == "gta6_decoded_layout"
            else "standin_footprint_proof_only",
            "buildings": buildings, "horizon": horizon,
            "districts_kept": DISTRICT_SIGNS[:4],
            "defaults": {"buildings": "gta6_footprint_extrusion_reskin",
                         "signs": "owner_districts_neon",
                         "cars": "fringe_carconcept_clearcoat",
                         "sky": "ours_v33_hdri_glossy"}}
    return plan

if __name__ == "__main__":
    plan = build_plan()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "v42_plan.json")
    json.dump(plan, open(out, "w"), indent=1)
    print("plan", plan["layout_source"], len(plan["buildings"]),
          "buildings", len(plan["horizon"]), "horizon")
# — Muse Cape (v42 lane)
