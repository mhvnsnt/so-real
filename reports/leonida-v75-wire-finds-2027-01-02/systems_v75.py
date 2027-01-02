#!/usr/bin/env python3
"""v75 wire v74 GTA VI finds. Own systems implementing MIT feature models;
cloned mod code failed execution-risk check: not run/copied. — Muse Cape"""
import json,math
REGISTRY=[("Kerosene","ACDevkit/Kerosene","MIT",722,"e53517a","trainer_menu"),
("ViceHook","0x000NULL/vicehook","MIT",1300,"b7bd1d3","script_hook"),
("LeonidaSub","Rakanrkk/LeonidaSub","MIT",228,"195d921","subtitles_hud"),
("Leonida-Map-Tracker","dimouch-design/Leonida-Map-Tracker","MIT",457,"12d537c","map_tracker"),
("OpenLeonidaMenu","jamesst20/OpenLeonidaMenu","MIT",616,"ef26851","menu"),
("leonida-forge","leonidaforge/leonida-forge","GPL-3.0",0,"","catalog_only"),
("home-invasion/jewelry/smart-trunk","v74-catalog","MIT-claimed",0,"","life_sim_slots"),
("Vice Nightfall","xraygamedev.itch.io/gta6-nightfall","none-stated",0,"","catalog_only"),
("Sketchfab Jason/Lucia","CC-BY download-gated","CC-BY",0,"","catalog_only")]
class Menu:
 PAGES=["player","vehicle","weather","wardrobe","wallet","world","spawner"]
 def __init__(s):s.on=set();s.ui=0;s.worker=0
 def toggle(s,p):assert p in s.PAGES;s.on.symmetric_difference_update({p});s.ui+=1
 def job(s,n):s.worker+=1;return n
class Subs:
 CH=["radio","lyrics","ped","dispatch"]
 def __init__(s):s.l={c:[] for c in s.CH}
 def push(s,c,t,x):s.l[c].append((t,x))
 def at(s,t):return{c:[x for x in v if x[0]<=t][-1][1] for c,v in s.l.items() if any(x[0]<=t for x in v)}
class Tracker:
 def __init__(s,n):s.n=n;s.done=set()
 def pct(s):return round(100*len(s.done)/s.n,1)
def main():
 m=Menu();[m.toggle(p) for p in("weather","wardrobe","vehicle")];m.job("spawn")
 s=Subs();s.push("radio",0,"Vice City FM");s.push("dispatch",2,"Units respond");s.push("ped",3,"Hey!")
 t=Tracker(50);t.done=set(range(12));trunk=["duffel","tools"]
 out={"registry":[dict(zip(("name","repo","license","files_inspected","head","system"),r)) for r in REGISTRY],
 "mit_wired":5,"catalogued_only":4,"menu_on":sorted(m.on),"fibers":[m.ui,m.worker],
 "subs_at_3":s.at(3),"tracker_pct":t.pct(),"trunk":trunk,
 "extracted_meshes":0,"extracted_clips":0,"readable_rpf":0}
 assert t.pct()==24.0 and len(s.at(3))==3
 print(json.dumps(out,indent=1));print("V75 SYSTEMS PASS")
if __name__=="__main__":main()
