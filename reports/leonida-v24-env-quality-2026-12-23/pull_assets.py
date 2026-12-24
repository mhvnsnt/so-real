import json,urllib.request,os
A=os.path.expanduser("~/workspace/so-real/work-v24/assets")
def fetch(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 SoReal/1.0'})).read()
def get(url,path):
    if os.path.exists(path) and os.path.getsize(path)>1000: print("have",os.path.basename(path));return
    os.makedirs(os.path.dirname(path),exist_ok=True)
    open(path,'wb').write(fetch(url)); print("got",os.path.basename(path),os.path.getsize(path))
sets=["blue_plaster_weathered","brick_wall_006","asphalt_02","concrete_pavement_02","leafy_grass","plastered_wall_04","painted_plaster_wall","coral_stone_wall"]
man={}
for s in sets:
    try: d=json.loads(fetch(f"https://api.polyhaven.com/files/{s}"))
    except Exception as e: print("skip",s,e);continue
    for kind in ["Diffuse","nor_gl","Rough","AO"]:
        try:
            f=d[kind]["2k"]["jpg"]; p=f"{A}/tex2/{s}_{kind}.jpg"; get(f["url"],p)
            man[f"{s}/{kind}"]={"url":f["url"],"md5":f.get("md5"),"size":os.path.getsize(p),"license":"CC0 Poly Haven"}
        except Exception as e: print("miss",s,kind,e)
d=json.loads(fetch("https://api.polyhaven.com/files/island_tree_01"))
g=d["gltf"]["2k"]["gltf"]; get(g["url"],f"{A}/tree/island_tree_01_2k.gltf")
for rel,info in g.get("include",{}).items():
    get(info["url"],f"{A}/tree/{rel}"); man[f"island_tree_01/{rel}"]={"url":info["url"],"md5":info.get("md5"),"license":"CC0 Poly Haven"}
d=json.loads(fetch("https://api.polyhaven.com/files/kloofendal_48d_partly_cloudy_puresky"))
h=d["hdri"]["2k"]["hdr"]; get(h["url"],f"{A}/sky/kloofendal_48d_partly_cloudy_puresky_2k.hdr")
man["hdri"]={"url":h["url"],"md5":h.get("md5"),"license":"CC0 Poly Haven"}
json.dump(man,open(f"{A}/PULL-MANIFEST.json","w"),indent=1)
print("manifest entries",len(man))
