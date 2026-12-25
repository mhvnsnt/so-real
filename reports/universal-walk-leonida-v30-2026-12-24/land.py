import subprocess, json, base64, os, urllib.request, urllib.error, hashlib, glob
tok = subprocess.run(["gh","auth","token"],capture_output=True,text=True).stdout.strip()
BASE=os.path.expanduser('~/workspace/universal-walk-leonida-v30')
DEST='reports/universal-walk-leonida-v30-2026-12-24'
vids=sorted(glob.glob(os.path.join(BASE,'universal-walk-leonida-v30*.mp4')),key=os.path.getmtime)
assert vids, 'no v22 video'
video=os.path.basename(vids[-1]); print('landing video',video)
files=[]
for name in [video,'contact-sheet.jpg','contact-sheet-flora.jpg','megami-flora-closeup.jpg','megami-closeup.jpg','afro-candidates/contact-sheet.jpg']:
    raw=open(os.path.join(BASE,name),'rb').read(); b64=base64.b64encode(raw)
    os.makedirs(os.path.join(BASE,'landing'),exist_ok=True); n=0
    for i in range(0,len(b64),20_000_000):
        part=f"{name.replace('/','_')}.b64.{n:03d}"; p=os.path.join(BASE,'landing',part)
        open(p,'wb').write(b64[i:i+20_000_000]); files.append((f'{DEST}/{part}',p)); n+=1
    print(name,len(raw),'bytes',n,'chunks')
for dest,local in [
 ('REPORT.md','REPORT.md'),('PED_AVOIDANCE_SOURCES.md','PED_AVOIDANCE_SOURCES.md'),('GTA6_QUALITY_TARGET.md','GTA6_QUALITY_TARGET.md'),('FOOT_IK_SOURCES.md','FOOT_IK_SOURCES.md'),
 ('land.py','work/land.py'),('scene.py','work/scene.py'),
 ('render_driver.sh','work/render_driver.sh'),('EXPORTER_AUDIT.md','EXPORTER_AUDIT.md'),('afro-candidates/REPORT.md','afro-candidates/REPORT.md'),('render_driver.sh','work/render_driver.sh'),('megami_hair.json','megami_hair.json'),('strip_megami_morphs.py','work/strip_megami_morphs.py'),
 ('feminine_arm_dials.json','feminine_arm_dials.json'),
 ('megami_personality.json','megami_personality.json'),
 ('default-draft-walks/README.md','default-draft-walks/README.md'),
 ('default-draft-walks/kiriko_default_draft_walk.json','default-draft-walks/kiriko_default_draft_walk.json'),
 ('default-draft-walks/adri_default_draft_walk.json','default-draft-walks/adri_default_draft_walk.json')]:
    files.append((f'{DEST}/{dest}',os.path.join(BASE,local)))
manifest={os.path.basename(p):hashlib.sha256(open(p,'rb').read()).hexdigest() for _,p in files}
mpath=os.path.join(BASE,'landing','MANIFEST.json')
json.dump(manifest,open(mpath,'w'),indent=1); files.append((f'{DEST}/MANIFEST.json',mpath))
API="https://api.github.com/repos/mhvnsnt/so-real"
def req(method,path,data=None):
    r=urllib.request.Request(API+path,method=method,
        data=json.dumps(data).encode() if data is not None else None,
        headers={"Authorization":f"Bearer {tok}","Accept":"application/vnd.github+json","Content-Type":"application/json"})
    with urllib.request.urlopen(r,timeout=300) as resp: return json.loads(resp.read() or b"{}")
for attempt in range(6):
    head=req("GET","/git/ref/heads/main")["object"]["sha"]
    base_tree=req("GET",f"/git/commits/{head}")["tree"]["sha"]; tree=[]
    for repo_path,local in files:
        raw=open(local,"rb").read()
        blob=req("POST","/git/blobs",{"content":base64.b64encode(raw).decode(),"encoding":"base64"})
        tree.append({"path":repo_path,"mode":"100644","type":"blob","sha":blob["sha"]})
        print("blob",repo_path,len(raw),blob["sha"][:8],flush=True)
    new_tree=req("POST","/git/trees",{"base_tree":base_tree,"tree":tree})["sha"]
    commit=req("POST","/git/commits",{"message":f"Leonida v30 Megami A2 Flora repo parts rerun walk arms personality hair wind collision physics trio proof {video}, TRIO+PEDAVOID gates, above v20 floor 2026-12-24 - Muse Fringe","tree":new_tree,"parents":[head]})["sha"]
    try: req("PATCH","/git/refs/heads/main",{"sha":commit,"force":False})
    except urllib.error.HTTPError as e: print("ref update failed",e.code,"retrying"); continue
    got=req("GET",f"/contents/{DEST}/MANIFEST.json?ref=main")
    back=json.loads(base64.b64decode(got["content"])); assert back==manifest,"manifest mismatch"
    print("LANDED+VERIFIED so-real main",commit,flush=True); break
else: raise SystemExit("LANDING FAILED")
