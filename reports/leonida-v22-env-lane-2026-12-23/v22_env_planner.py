"""Leonida v22 ENV lane planner — our end, continuing v19 env lane.

Deterministic, pure-python plan grafted onto other agent's v21 scene
(character/rig/camera end untouched):
1. Traffic color graft: v21 traffic = CarConcept near car + dup_car
   ('Pearl') far + dup_car('Graphite') third + 2 parked Pearl/Graphite
   (scene.py ~1299-1330). Our 8-paint Leonida palette replaces the
   Pearl/Graphite-only assignment per slot, clearcoat shader values
   kept from their v15 CARSHADER (metallic .85 rough .34 coat 1/.05).
2. Storefront depth: recessed entries, mullion grids, interior glow
   boxes, awnings, sign bands, thresholds along both street sides —
   v21 STORE material is a flat reflective band, no depth.
3. Day/night variants: sun/HDRI/emissive/lamp/headlight parameter sets
   for same scene, env TIME=day|dusk|night.
Run: python3 v22_env_planner.py -> MANIFEST.json
— Muse Cape (v22-env lane)
"""
import colorsys, json, math, random

SEED = 20261223
PALETTE = {
    "flamingo_pink": (0.96,0.45,0.62), "coral": (0.98,0.52,0.38),
    "turquoise": (0.16,0.78,0.75), "seafoam": (0.45,0.90,0.72),
    "sunny_yellow": (0.99,0.83,0.25), "mango": (0.99,0.65,0.20),
    "lilac": (0.72,0.58,0.92), "sky_blue": (0.35,0.65,0.98),
    "poinciana_red": (0.92,0.22,0.16), "stucco_white": (0.96,0.93,0.87),
}
CAR_PAINTS = ["flamingo_pink","turquoise","sunny_yellow","coral",
              "lilac","sky_blue","poinciana_red","seafoam"]
# Their v21 slots (scene.py): near s0=-19 lane+1, far s0=13 lane-1,
# third s0=-36 lane+1, parked s=-11 perp+5.2, parked2 s=-24 perp-5.2.
TRAFFIC_SLOTS = [
    {"slot":"near",   "s0":-19, "lane":1,  "speed":4.1, "was":"CarConcept stock paint"},
    {"slot":"far",    "s0":13,  "lane":-1, "speed":4.4, "was":"Pearl"},
    {"slot":"third",  "s0":-36, "lane":1,  "speed":5.9, "was":"Graphite"},
    {"slot":"parked", "s":-11,  "perp":5.2,  "was":"Graphite"},
    {"slot":"parked2","s":-24,  "perp":-5.2, "was":"Pearl"},
]
PAINT_SHADER = {"metallic":0.85,"roughness":0.34,"coat_weight":1.0,
                "coat_roughness":0.05,"specular_ior":0.7}  # their v15 CARSHADER, kept

def traffic_paints():
    out=[]
    for i,slot in enumerate(TRAFFIC_SLOTS):
        paint = CAR_PAINTS[(i*3) % len(CAR_PAINTS)]  # stride 3: no adjacent repeats
        out.append({**slot, "paint":paint, "rgb":PALETTE[paint],
                    "shader":PAINT_SHADER,
                    "material_name":f"Paint Leonida {paint}"})
    return out

def storefronts(rng):
    """Depth modules both sides, clear of crosswalk s=-13.5+-3.5 and
    parked cars s=-11/-24 perp+-5.2 (frontage perp +-8.5, behind cars)."""
    mods=[]
    for side in (-1,1):
        s=-46.0
        while s < 46:
            w=rng.uniform(6,10)
            if abs(s+w/2 - (-13.5)) > 3.5+w/2:
                mods.append({
                    "kind":"storefront","side":side,"s":round(s+w/2,2),
                    "perp":round(side*8.5,2),"w":round(w,2),
                    "recess_m":round(rng.uniform(0.8,1.6),2),
                    "glass_h":round(rng.uniform(2.6,3.4),2),
                    "mullions":max(2,int(w//1.4)),
                    "awning":rng.random()<0.7,
                    "awning_color":rng.choice(list(PALETTE)),
                    "sign_color":rng.choice(list(PALETTE)),
                    "sign_emissive_day":0.25,"sign_emissive_night":2.4,
                    "interior_glow_day":0.35,"interior_glow_night":1.8,
                    "threshold_m":0.45,
                })
            s += w + rng.uniform(0.4,1.2)
    return mods

TIME_VARIANTS = {
  "day":   {"sun_energy":5.4,"sun_color":[1.0,0.92,0.82],"sun_elev_deg":52,
            "hdri_strength":1.0,"exposure":0.0,"sign_emissive":0.25,
            "interior_glow":0.35,"lamp_emissive":0.0,"headlight_emissive":6.0,
            "window_emissive":0.3},
  "dusk":  {"sun_energy":2.2,"sun_color":[1.0,0.55,0.30],"sun_elev_deg":9,
            "hdri_strength":0.45,"exposure":0.15,"sign_emissive":1.6,
            "interior_glow":1.4,"lamp_emissive":3.0,"headlight_emissive":10.0,
            "window_emissive":1.2},
  "night": {"sun_energy":0.12,"sun_color":[0.55,0.65,0.95],"sun_elev_deg":-6,
            "hdri_strength":0.08,"exposure":0.35,"sign_emissive":2.4,
            "interior_glow":1.8,"lamp_emissive":5.0,"headlight_emissive":14.0,
            "window_emissive":1.8},
}

def build_plan():
    rng=random.Random(SEED)
    return {"seed":SEED,"palette":PALETTE,"car_paints":CAR_PAINTS,
            "traffic_paints":traffic_paints(),
            "storefronts":storefronts(rng),
            "time_variants":TIME_VARIANTS,
            "render":{"texcap_city":2048,"texcap_girls":2048,
                      "samples_min":16,"denoise":"OIDN","res":[1280,720],
                      "route":"Colab T4 / Oracle free GPU $0, in-engine Blender Cycles"}}

if __name__=="__main__":
    plan=build_plan()
    with open("MANIFEST.json","w") as f: json.dump(plan,f,indent=1)
    print("traffic",[(t["slot"],t["paint"]) for t in plan["traffic_paints"]])
    print("storefronts",len(plan["storefronts"]),"variants",list(plan["time_variants"]))
