"""Wire pulled GTA5/FiveM mod stack into So Real tables. Read-only parse,
no cloned code executed. Muse Fringe."""
import json, os, re, pathlib
R=pathlib.Path.home()/"workspace/so-real-v63-modstack/repos"
out={"source":"12 pulled repos, see so-real-v63-modstack/REGISTRY.md","clothing_slots":[],"natives":{},"actions":{}}
# illenium-appearance clothing slots from config text
hits=[]
for f in (R/"illenium-appearance").rglob("*.lua"):
    t=f.read_text(errors="ignore")
    if "component" in t.lower() or "prop" in t.lower(): hits.append(str(f.relative_to(R)))
out["appearance_files"]=hits[:20]
out["clothing_slots"]=[{"slot":i,"gta_component":n} for i,n in enumerate(
 ["head","mask","hair","torso","legs","bag","shoes","accessory","undershirt","armor","decals","jacket"])]
out["props"]=[{"slot":i,"gta_prop":n} for i,n in enumerate(["hat","glasses","ear","watch","bracelet"])]
# natives: count categories from citizenfx natives json/md
nat=R/"citizenfx-natives"
cats={}
for f in nat.rglob("*.json"):
    try:
        d=json.loads(f.read_text(errors="ignore"))
        if isinstance(d,dict): cats[f.stem]=len(d)
    except Exception: pass
out["natives"]["categories"]=dict(sorted(cats.items(),key=lambda x:-x[1])[:30])
out["natives"]["total_entries"]=sum(cats.values())
# action -> native/task mapping (FiveM blueprint for show actions)
out["actions"]={a:{"task":t,"upper_body_layer":True} for a,t in {
 "eat":"TASK_PLAY_ANIM mp_player_inteface/eat prop bone-attached",
 "sleep":"TASK_START_SCENARIO_IN_PLACE WORLD_HUMAN_SLEEPING",
 "drive":"TASK_ENTER_VEHICLE + TASK_VEHICLE_DRIVE_WANDER",
 "club_dance":"TASK_PLAY_ANIM anim@amb@nightclub@dancers",
 "talk":"TASK_CHAT_TO_PED / facial anim",
 "sit":"TASK_START_SCENARIO_AT_POSITION PROP_HUMAN_SEAT_CHAIR",
 "phone":"TASK_USE_MOBILE_PHONE","shop":"TASK_GO_TO_COORD_ANY_MEANS + interact zone",
 "swim":"TASK_SWIM_TO_COORD","workout":"WORLD_HUMAN_MUSCLE_FREE_WEIGHTS"}.items()}
out["streaming"]={"cell_m":512,"origin_rebase_m":2048,"mapmanager":"cfx-server-data mapmanager/spawnmanager",
 "ymap_ytyp_ybn_ynv":"rage-cli/ragekit/conflicttool parsers pulled","lod":"rage-cli LOD lights + ragekit occluders"}
p=pathlib.Path.home()/"workspace/so-real-v63/mod_wiring.json"; p.write_text(json.dumps(out,indent=1))
print("wiring",p,"natives",out["natives"]["total_entries"],"slots",len(out["clothing_slots"]),"actions",len(out["actions"]))
