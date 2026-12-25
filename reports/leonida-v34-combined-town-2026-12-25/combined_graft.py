"""v34 combined graft: OPTIONS default-best applied additively into
Fringe v32 scene. Nothing deleted either side; alternatives selectable
via SO_REAL_OPT_<CATEGORY> env vars. Called from integrated scene.py
after parked-car anchor with Fringe street frame (origin/heading).
Env modules live in reports/leonida-v33-real-cars-6m-2026-12-25/.
— Muse Cape (v34-combined lane)"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENV_DIR = os.path.join(HERE, "..", "leonida-v33-real-cars-6m-2026-12-25")

def load_options():
    with open(os.path.join(HERE, "OPTIONS.json")) as f:
        cats = json.load(f)["categories"]
    chosen = {}
    for name, spec in cats.items():
        pick = os.environ.get("SO_REAL_OPT_" + name.upper(), spec["default"])
        assert pick in spec["options"], (name, pick, spec["options"])
        chosen[name] = pick
    return chosen

def build(origin=(0, 0), heading_deg=0, ground_z=2.53):
    chosen = load_options()
    print("v34 combined options:", chosen)
    if ENV_DIR not in sys.path:
        sys.path.insert(0, ENV_DIR)
    import math
    import v24_env_graft, v33_env_overlay  # additive layers, real APIs
    th = math.radians(heading_deg)
    DIR, PERP = (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))
    stats = {}
    if chosen["buildings"] != "fringe_facade_only":
        stats["env_v24"] = v24_env_graft.build(DIR, PERP, ground_z)
    if chosen["streets"] == "ours_v32_v24_pbr":
        stats["overlay_v33"] = v33_env_overlay.build(DIR, PERP, ground_z)
    print("v34 combined graft stats:", stats)
    return {"options": chosen, "stats": stats}

if __name__ == "__main__":
    print(load_options())
