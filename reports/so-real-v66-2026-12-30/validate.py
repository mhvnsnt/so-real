#!/usr/bin/env python3
"""Validate wiring.json against the held dumps + scene_v66 patch. Muse Fringe."""
import json, pathlib, hashlib, sys

HERE = pathlib.Path(__file__).resolve().parent
BASE = pathlib.Path.home() / "workspace/so-real-v65-gta6-mods/repos/gta-vi-data-dumps"
w = json.load(open(HERE / "wiring.json"))
fails = []
def check(name, cond, detail=""):
    print(("PASS" if cond else "FAIL"), name, detail)
    if not cond:
        fails.append(name)

def load(n):
    return json.load(open(BASE / n))

peds, veh, wep, pick = load("peds.json"), load("vehicles.json"), load("weapons.json"), load("pickups.json")
caps, nav, cols, anim = load("pedCapsules.json"), load("pedNavCapabilities.json"), load("vehicleColors.json"), load("animDicts.json")
c = w["catalogs"]
check("peds total", c["peds"]["total"] == len(peds) == 2714, str(len(peds)))
check("vehicles total", c["vehicles"]["total"] == len(veh) == 327, str(len(veh)))
check("weapons total", c["weapons"]["total"] == len(wep) == 112, str(len(wep)))
check("pickups total/named", c["pickups"]["total"] == len(pick) == 768 and c["pickups"]["named"] == 14)
check("animDicts total/unique", c["anim_dicts"]["total"] == len(anim) == 70119
      and c["anim_dicts"]["unique"] == len(set(anim)))
check("capsules/nav/colours", c["ped_capsules"]["total"] == len(caps) == 108
      and c["ped_nav_capabilities"]["total"] == len(nav) == 22
      and c["vehicle_colours"]["total"] == len(cols) == 151)
check("vehicle type sums", sum(c["vehicles"]["type"].values()) == 327)
check("vehicle class sums", sum(c["vehicles"]["class"].values()) == 327)
check("weapon type sums", sum(c["weapons"]["weapon_type"].values()) == 112)

cap = {r["Name"]: r for r in caps if r.get("Name")}["standard_female"]
check("standard_female radius/head", cap["Radius"] == 0.25 and cap["HeadHeight"] == 0.74
      and w["trio_mapping"]["values"]["Radius"] == 0.25)
navp = {r["Name"]: r for r in nav if r.get("Name")}["standard_ped"]
check("standard_ped nav", navp["PathFindRadius"] == 0.25 and navp["MaxClimbHeight"] == 4
      and navp["MaxDropHeight"] == 100)
check("trio capsule gap", abs(w["trio_mapping"]["capsule_gap_between_neighbours_m"] - 0.35) < 1e-9,
      "0.85 spacing - 2x0.25 radius = 0.35m gap")
check("capsule/nav/gesture usage", w["trio_mapping"]["capsule_used_by_peds"] == 924
      and w["trio_mapping"]["nav_used_by_peds"] == 2453
      and w["trio_mapping"]["gesture_used_by_peds"] == 451)

col_by_hex = {r["HexHash"]: r for r in cols}
for car in w["vehicle_colour_mapping"]:
    rec = col_by_hex[car["gta_colour_hexhash"]]
    check(f"colour {car['scene_car']}", rec["Colour"] == car["argb"]
          and car["rgb_hex"] == "#" + rec["Colour"][3:]
          and car["alpha"] == 255, f"{car['gta_colour_hexhash']} {car['rgb_hex']}")

anim_set = set(anim)
for act, m in w["anim_action_map"].items():
    check(f"anim {act} reps exist", all(n in anim_set for n in m["representative_exact_dicts"]),
          f"total={m['total']} female={m['female_named']}")
check("anim eat/dance/drive counts", w["anim_action_map"]["eat"]["total"] == 1068
      and w["anim_action_map"]["dance"]["total"] == 1311
      and w["anim_action_map"]["drive_car_family"]["total"] == 3982
      and w["anim_action_map"]["sleep"]["total"] == 268
      and w["anim_action_map"]["talk_conversation"]["total"] == 231)

for name, h in w["source_file_hashes"].items():
    check(f"hash {name}", hashlib.sha256((BASE / name).read_bytes()).hexdigest() == h)

scene = (HERE / "scene_v66.py").read_text()
check("scene capsule wired", "PED_CAPSULE_R=0.25" in scene and "PED_CAPSULE_R=0.30" not in scene)
check("scene wired camera", "_cm=='wired'" in scene)
for car in w["vehicle_colour_mapping"]:
    check(f"scene colour {car['rgb_hex']}", car["rgb_hex"] in scene and car["gta_colour_hexhash"] in scene)
check("scene panels still removed", "_fobjs=[]  # v65 PANELFIX REMOVE" in scene)
check("no bulk dump copied", (HERE / "wiring.json").stat().st_size < 100_000,
      f"wiring.json {(HERE / 'wiring.json').stat().st_size} bytes vs dumps ~17MB")

print("VALIDATE", "FAIL" if fails else "ALL PASS", f"({len(fails)} fails)")
sys.exit(1 if fails else 0)
