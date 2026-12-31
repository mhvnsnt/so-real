#!/usr/bin/env python3
"""So Real v66 lane B: parse DurtyFree GTA VI data dumps already held,
build So Real wiring registry. Own parser only; cloned code never executed.
Reference/catalog counts + mapped values only; bulk raw dumps NOT copied.
Signed: Muse Fringe
"""
import json, collections, pathlib, hashlib, statistics

BASE = pathlib.Path.home() / "workspace/so-real-v65-gta6-mods/repos/gta-vi-data-dumps"
OUT = pathlib.Path(__file__).resolve().parent / "wiring.json"

def load(name):
    with open(BASE / name) as f:
        return json.load(f)

def counter(rows, field, top=None):
    c = collections.Counter(str(r.get(field)) for r in rows if isinstance(r, dict))
    items = c.most_common(top)
    return dict(items)

def stats(rows, field):
    vals = [r[field] for r in rows if isinstance(r, dict) and isinstance(r.get(field), (int, float))]
    if not vals:
        return None
    return {"n": len(vals), "min": min(vals), "max": max(vals),
            "median": statistics.median(vals)}

def srgb_to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def parse_colour(hexargb):
    # README: colours are #AARRGGBB
    h = hexargb.lstrip("#")
    a, r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4, 6))
    srgb = [r / 255, g / 255, b / 255]
    return {"argb": hexargb, "alpha": a, "rgb_hex": f"#{r:02X}{g:02X}{b:02X}",
            "srgb": [round(v, 6) for v in srgb],
            "linear": [round(srgb_to_linear(v), 6) for v in srgb]}

peds = load("peds.json"); vehicles = load("vehicles.json"); weapons = load("weapons.json")
pickups = load("pickups.json"); capsules = load("pedCapsules.json")
nav = load("pedNavCapabilities.json"); colours = load("vehicleColors.json")
anim = load("animDicts.json"); ammo = load("ammo.json")

# --- anim dict action map: strict token membership, exact names only ---
token_sets = [set(x.replace("@", "_").split("_")) for x in anim]
def action_map(keywords, prefix=None, reps=5):
    kw = set(keywords)
    hits = [anim[i] for i, t in enumerate(token_sets)
            if (t & kw) and (prefix is None or anim[i].startswith(prefix))]
    female = [x for x in hits if "female" in x and "creatures" not in x]
    # representatives: prefer female, shortest (most generic) first, deterministic
    pool = sorted(female or hits, key=lambda x: (len(x), x))
    return {"definition": f"token in {sorted(kw)}" + (f" and prefix {prefix}" if prefix else ""),
            "total": len(hits), "female_named": len(female),
            "representative_exact_dicts": pool[:reps],
            "status": "NAME-SUPPORTED ONLY: dict names held, no GTA clip data held; "
                      "target spec for own-rig authoring/retarget search, not playable GTA animation"}

anim_actions = {
    "eat": action_map(["eat", "eating"]),
    "drink": action_map(["drink", "drinking"]),
    "sleep": action_map(["sleep", "sleeping", "asleep"]),
    "bed_lying": action_map(["bed"]),
    "dance": action_map(["dance", "dancing"]),
    "talk_conversation": action_map(["talk", "talking", "chat", "chatting", "conversation"]),
    "phone": action_map(["phone", "mobile", "cellphone"]),
    "gesture": action_map(["gesture", "gestures"]),
    "walk": action_map(["walk", "walking"]),
    "jog_run_sprint": action_map(["jog", "jogging", "run", "running", "sprint", "sprinting"]),
    "sit": action_map(["sit", "sitting"]),
    "idle": action_map(["idle", "idles"]),
    "swim": action_map(["swim", "swimming"]),
    # drive: strict 'driving' token is only 13 and mostly construction; the real
    # car-driving family is the gameplay@vehicles@car prefix (enter/seat/steer).
    "drive_car_family": action_map(["car"], prefix="gameplay@vehicles@car"),
    "drive_steer": action_map(["steer", "steering"], prefix="gameplay@vehicles@"),
    "vehicle_all": action_map(["vehicles"], prefix="gameplay@vehicles@"),
}
# curated representatives: exact dict names, verified present below (fail loud)
CURATED = {
    "eat": ["ambient@iteminteraction@eat@multibite@bag@lefthand@female@1h"],
    "drink": ["ambient@iteminteraction@drink@bottle@lefthand@female@mid"],
    "sleep": ["ambient@scenarios@characters@lucia@buddy@lying@bed@sleep@female_a@base",
              "ambient@scenarios@lying@bench@sleep@female_a@average@base"],
    "dance": ["mega_female_character@lucia@special@dance@solo",
              "ambient@scenarios@lean@bar@front@dance@rock@med@female_a@average@base"],
    "talk_conversation": ["gameplay@locomotion@female_character@lucia@normal@standing@conversation@var_01@idle"],
    "phone": ["ambient@scenarios@characters@lucia@buddy@lying@sofa@ch1@rside@armrest@phone@female_a@base"],
    "gesture": ["gameplay@gestures@amb@female@common@silent@standing"],
    "walk": ["gameplay@locomotion@female_character@lucia@sexy@walk",
             "mega_female_generic@normal@standing@pa@walk@neutral"],
    "jog_run_sprint": ["gameplay@locomotion@female_character@lucia@jog@run"],
    "sit": ["ambient@scenarios@sit@bench@he_female_a@base"],
    "idle": ["mega_female_generic@normal@standing@idle"],
    "swim": ["ambient@scenarios@swim@atedgeofpool@deepend@faceup@female_a@average@base"],
    "drive_car_family": ["gameplay@vehicles@car@enter@suv@default@front_left@buddy@female_01",
                         "gameplay@vehicles@car@in_seat@suv@default@front_left@normal@steer@l_hand"],
    "drive_steer": ["gameplay@vehicles@car@in_seat@suv@default@front_left@normal@steer@l_hand",
                    "gameplay@vehicles@car@in_seat@suv@default@front_left@normal@steer@r_hand"],
}
_anim_set = set(anim)
for _act, _names in CURATED.items():
    for _n in _names:
        assert _n in _anim_set, f"curated dict not in dump: {_n}"
    anim_actions[_act]["representative_exact_dicts"] = _names

# fix definitions for prefix families (token test is redundant there)
anim_actions["drive_car_family"]["definition"] = "prefix gameplay@vehicles@car@"
anim_actions["vehicle_all"]["definition"] = "prefix gameplay@vehicles@"
anim_actions["drive_steer"]["definition"] = "prefix gameplay@vehicles@ and token in {steer, steering}"

# --- capsules / nav human values ---
cap_by_name = {r["Name"]: r for r in capsules if r.get("Name")}
nav_by_name = {r["Name"]: r for r in nav if r.get("Name")}
def cap_summary(name):
    r = cap_by_name[name]
    keys = ["Radius", "RadiusRunning", "RadiusCrouched", "RadiusInCover",
            "RadiusCrouchedinCover", "RadiusMobilePhone", "RadiusFPSHeadBlocker",
            "RadiusWeaponBlocked", "RadiusSwimming", "RadiusSliding",
            "RadiusSlidingInto", "HeadHeight", "KneeHeight", "CapsuleZOffset",
            "Mass", "ProbeRadius", "GroundToRootOffset", "GroundOffsetExtend",
            "ForwardBlockerMaxExtension", "MinHeightForFlatten",
            "FlattenCollisionNormals", "UsesRagdollReactionIfShoved",
            "UsePropBlockerBound", "UseCargoBound", "UseSoftBound", "HexHash"]
    return {k: r.get(k) for k in keys}

# --- vehicle colours mapped to scene cars (exact records by HexHash) ---
colour_by_hex = {r["HexHash"]: r for r in colours}
scene_cars = [
    # role, old paint in scene_v65, GTA colour HexHash
    ("traffic_near_lane_s-19_speed4.1", "Paint Carmine (shipped)", "0x12FDE855"),
    ("traffic_far_lane_s13_speed4.4", "Paint Pearl (dup)", "0xA7729F46"),
    ("traffic_near_lane2_s-36_speed5.9", "Paint Graphite (dup)", "0x00167241"),
    ("parked_s-11_perp5.2", "Paint Graphite (dup)", "0x49F6E197"),
    ("parked2_s-24_perp-5.2", "Paint Pearl (dup)", "0x5C82F7FD"),
]
car_map = []
for role, old, hexhash in scene_cars:
    rec = colour_by_hex[hexhash]
    car_map.append({"scene_car": role, "replaces": old, "gta_colour_hexhash": hexhash,
                    "audio_colour": rec.get("AudioColourHash"),
                    "audio_prefix": rec.get("AudioPrefixHash"),
                    **parse_colour(rec["Colour"])})

named_pickups = [r["Name"] for r in pickups if r.get("Name")]
weapon_prefix = collections.Counter(
    "_".join((r.get("Name") or "").split("_")[:2]) for r in weapons)

wiring = {
    "meta": {
        "signed": "Muse Fringe",
        "lane": "So Real v66 lane B: wire ACTUAL GTA6 data already held",
        "source": "DurtyFree gta-vi-data-dumps, build 1.0.2.1 reference, already held at "
                  "~/workspace/so-real-v65-gta6-mods/repos/gta-vi-data-dumps/",
        "licence_note": "licence unclear: reference/catalog counts and mapped values only; "
                        "bulk raw dumps are NOT redistributed in this registry",
        "method": "own python json parsing (build_wiring.py); cloned code never executed",
        "scene_base": "~/workspace/so-real-v65/scene_v65.py (floating facade panels removed, "
                      "wet ground/reflections, trio Kiriko/Adri/Megami Flora+A2 locked)",
        "not_claimed": "no GTA meshes/clips/textures held or wired; CC0/CarConcept scene "
                       "assets remain temporary stand-ins, never claimed as GTA",
    },
    "catalogs": {
        "peds": {"total": len(peds),
                 "with_model_name": sum(1 for r in peds if r.get("ModelName")),
                 "capsule_refs": counter(peds, "PedCapsuleName", 10),
                 "capsule_ref_distinct": len({r.get("PedCapsuleName") for r in peds}),
                 "nav_refs": counter(peds, "NavCapabilitiesName", 10),
                 "gesture_refs": counter(peds, "GestureSettingsName", 8),
                 "affluence": counter(peds, "Affluence"),
                 "ped_size": counter(peds, "PedSize"),
                 "frag_top": counter(peds, "FragName", 6),
                 "viseme_top": counter(peds, "DefaultVisemeClipSet", 6),
                 "scale": stats(peds, "Scale")},
        "vehicles": {"total": len(vehicles),
                     "type": counter(vehicles, "Type"),
                     "class": counter(vehicles, "VehicleClass"),
                     "wheel_type": counter(vehicles, "WheelType"),
                     "plate_type": counter(vehicles, "PlateType"),
                     "layout_named": sum(1 for r in vehicles if r.get("Layout")),
                     "layout_top": counter(vehicles, "Layout", 8),
                     "year_known": sum(1 for r in vehicles if isinstance(r.get("Year"), int) and r["Year"] > 0),
                     "swankness": counter(vehicles, "Swankness"),
                     "spawn_frequency": stats(vehicles, "Frequency"),
                     "body_health": stats(vehicles, "DefaultBodyHealth"),
                     "dirt_max": stats(vehicles, "DirtLevelMax"),
                     "max_same_colour": stats(vehicles, "MaxNumOfSameColor"),
                     "allow_sunday_driving": sum(1 for r in vehicles if r.get("AllowSundayDriving")),
                     "allow_joyriding": sum(1 for r in vehicles if r.get("AllowJoyriding"))},
        "weapons": {"total": len(weapons),
                    "weapon_type": counter(weapons, "WeaponType"),
                    "name_prefix": dict(weapon_prefix.most_common()),
                    "ammo_types": len(ammo),
                    "scene_use": "catalog only: no weapon props added to So Real street scene; "
                                 "categories registered for future show beats, no fake guns"},
        "pickups": {"total": len(pickups),
                    "named": len(named_pickups), "unnamed": len(pickups) - len(named_pickups),
                    "named_list": named_pickups,
                    "collection_radius": stats(pickups, "CollectionRadius"),
                    "collection_radius_values": counter(pickups, "CollectionRadius"),
                    "regeneration_time": stats(pickups, "RegenerationTime"),
                    "generation_range": stats(pickups, "GenerationRange"),
                    "scene_use": "interaction-radius reference only (named ammo pickups collect at 1.0m, "
                                 "health/money at 1.35m, median pickup 1.5m); "
                                 "existing street props are NOT pickups and are not relabelled"},
        "anim_dicts": {"total": len(anim), "unique": len(set(anim)),
                       "top_prefix": dict(collections.Counter(
                           x.split("@")[0] for x in anim).most_common(12)),
                       "depth_distribution": dict(sorted(collections.Counter(
                           x.count("@") + 1 for x in anim).items()))},
        "ped_capsules": {"total": len(capsules),
                         "named": sum(1 for r in capsules if r.get("Name")),
                         "unnamed": sum(1 for r in capsules if not r.get("Name")),
                         "human": {n: cap_summary(n) for n in
                                   ("standard_female", "standard_player_female",
                                    "standard_male", "standard_player_male")}},
        "ped_nav_capabilities": {"total": len(nav),
                                 "named": sum(1 for r in nav if r.get("Name")),
                                 "unnamed": sum(1 for r in nav if not r.get("Name")),
                                 "named_sets": {n: {k: nav_by_name[n].get(k) for k in
                                                    ("PathFindRadius", "MaxClimbHeight",
                                                     "MaxDropHeight", "BitFlags", "HexHash")}
                                                for n in sorted(nav_by_name)}},
        "vehicle_colours": {"total": len(colours),
                            "audio_colour": counter(colours, "AudioColourHash"),
                            "audio_prefix": counter(colours, "AudioPrefixHash"),
                            "alpha_values": dict(collections.Counter(
                                parse_colour(r["Colour"])["alpha"] for r in colours).most_common()),
                            "note": "names not known yet in dump; HexHash + #AARRGGBB identify each colour"},
    },
    "trio_mapping": {
        "capsule": "standard_female",
        "capsule_used_by_peds": sum(1 for r in peds if r.get("PedCapsuleName") == "standard_female"),
        "player_variant": "standard_player_female (same Radius 0.25, HeadHeight 0.74; "
                          "UseSoftBound/UseBoatBlockerBound/UseFallthroughBound true, "
                          "RadiusFPSHeadBlocker 0.19 vs 0.125, Mass 97 vs 77.69)",
        "values": cap_summary("standard_female"),
        "nav": "standard_ped",
        "nav_used_by_peds": sum(1 for r in peds if r.get("NavCapabilitiesName") == "standard_ped"),
        "nav_values": {k: nav_by_name["standard_ped"].get(k) for k in
                       ("PathFindRadius", "MaxClimbHeight", "MaxDropHeight", "HexHash")},
        "gesture": "gen_female",
        "gesture_used_by_peds": sum(1 for r in peds if r.get("GestureSettingsName") == "gen_female"),
        "girls": ["Kiriko", "Adri", "Megami (Flora hair + A2 outfit locked)"],
        "scene_spacing_m": 0.85,
        "capsule_diameter_m": 0.5,
        "capsule_gap_between_neighbours_m": round(0.85 - 2 * 0.25, 3),
        "self_collision_note": "GTA capsule is the ped-vs-world/ped-vs-ped bound; it does NOT "
                               "replace the exact-mesh hand/forearm self-collision gates, "
                               "which stay as scene authority (v65 gates unchanged)",
    },
    "ped_avoidance_mapping": {
        "scene_before": {"PED_CAPSULE_R_m": 0.30, "source": "authored v25 estimate"},
        "scene_wired_v66": {"PED_CAPSULE_R_m": 0.25,
                            "source": "standard_female Radius = standard_ped PathFindRadius = 0.25"},
        "climb_drop_registered_not_applied_literally":
            "standard_ped MaxClimbHeight 4m / MaxDropHeight 100m registered as catalog values; "
            "sidewalk show scene keeps its ground/curb safety clamps (a 100m drop allowance "
            "would be wrong on this street)",
        "probe_radius_m": cap_by_name["standard_female"]["ProbeRadius"],
        "note": "Dani/Lilith ped GLBs are missing/swept in v65 (PED MISSING in log), so the "
                "avoidance gate currently runs with zero background peds; radius wiring is "
                "proven in code + validate, not by a ped dodging a hydrant in the still",
    },
    "vehicle_colour_mapping": car_map,
    "anim_action_map": anim_actions,
    "source_file_hashes": {},
}
for name in ("peds.json", "vehicles.json", "weapons.json", "pickups.json",
             "pedCapsules.json", "pedNavCapabilities.json", "vehicleColors.json",
             "animDicts.json", "ammo.json"):
    wiring["source_file_hashes"][name] = hashlib.sha256((BASE / name).read_bytes()).hexdigest()

OUT.write_text(json.dumps(wiring, indent=1) + "\n")
print("wrote", OUT, OUT.stat().st_size, "bytes")
print("peds", len(peds), "vehicles", len(vehicles), "weapons", len(weapons),
      "pickups", len(pickups), "animDicts", len(anim), "colours", len(colours))
for k, v in anim_actions.items():
    print(k, v["total"], "female", v["female_named"], v["representative_exact_dicts"][:1])
for c in car_map:
    print(c["scene_car"], c["gta_colour_hexhash"], c["rgb_hex"], c["audio_prefix"], c["audio_colour"])
