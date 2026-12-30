"""v49 restore: combined base = Fringe v35 scene (Cape graft, OPTIONS default-best)
+ v38 wardrobe/world registry + v48 car-orientation/building-depth fixes.
Additive only, deletions=0. Standalone v46-48 env proofs are NOT the base.
— Muse Cape"""
import json, pathlib
BASE_SCENE="reports/universal-walk-leonida-v35-2026-12-25/scene.py"
V38="reports/so-real-world-wardrobe-v38-2026-12-27/"
OPTIONS=json.loads(pathlib.Path(__file__).with_name("cape_OPTIONS.json").read_text())
DEFAULTS={k:v["default"] for k,v in OPTIONS["categories"].items()}
# v48 fixes grafted: cars rotate via empty parent holder (child transforms cancelled root rotation);
# buildings 12m deep solid core + side walls + roof slab inside actual facade modules.
GRAFT={"base_scene":BASE_SCENE,"v38_registry":V38,"defaults":DEFAULTS,
 "car_fix":"parent-holder rotation, nose-along-road lanes/curbs",
 "building_fix":"12m depth, side walls, solid core, roof, actual modules, procedural 0",
 "kept":["characters fringe_v31","fringe clearcoat cars","HDRI sky/reflections","neon HOTEL MAR/CLUB VIXEN/CAFE SOL/BAR AZUL","v38 wardrobe/world actions"],
 "deletions":0}
if __name__=="__main__": print(json.dumps(GRAFT,indent=1))
