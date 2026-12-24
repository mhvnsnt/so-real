import subprocess, json, base64, os, urllib.request, urllib.error, hashlib
tok = subprocess.run(["gh","auth","token"],capture_output=True,text=True).stdout.strip()
BASE=os.path.expanduser('~/workspace/universal-walk-leonida-v23')
DEST='reports/universal-walk-leonida-v23-2026-12-23'
files=[]
for name in ['universal-walk-leonida-v23-dani-fix12.mp4','contact-sheet.jpg','dani-closeup-f48.jpg']:
    raw=open(os.path.join(BASE,name),'rb').read(); b64=base64.b64encode(raw)
    os.makedirs(os.path.join(BASE,'landing'),exist_ok=True); n=0
    for i in range(0,len(b64),20_000_000):
        part=f'{name}.b64.{n:03d}'; p=os.path.join(BASE,'landing',part)
        open(p,'wb').write(b64[i:i+20_000_000]); files.append((f'{DEST}/{part}',p)); n+=1
    print(name,len(raw),'bytes',n,'chunks')
files.append((f'{DEST}/REPORT.md',os.path.join(BASE,'REPORT.md')))
files.append((f'{DEST}/land.py',os.path.join(BASE,'work/land.py')))
files.append((f'{DEST}/scene.py',os.path.join(BASE,'work/scene.py')))
files.append((f'{DEST}/render_driver.sh',os.path.join(BASE,'work/render_driver.sh')))
files.append((f'{DEST}/finish.sh',os.path.join(BASE,'work/finish.sh')))
files.append((f'{DEST}/feminine_arm_dials.json',os.path.join(BASE,'feminine_arm_dials.json')))
files.append((f'{DEST}/default-draft-walks/README.md',os.path.join(BASE,'default-draft-walks/README.md')))
files.append((f'{DEST}/default-draft-walks/kiriko_default_draft_walk.json',os.path.join(BASE,'default-draft-walks/kiriko_default_draft_walk.json')))
files.append((f'{DEST}/default-draft-walks/adri_default_draft_walk.json',os.path.join(BASE,'default-draft-walks/adri_default_draft_walk.json')))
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
    commit=req("POST","/git/commits",{"message":"Leonida v23 Dani background fix full mesh no decimate pads dropped sidewalk lane, HD proof 12f f37-48 (full 24 OOM/restart-blocked, named in REPORT) quality above v20 floor, approved relaxed idle kept 2026-12-23","tree":new_tree,"parents":[head]})["sha"]
    try: req("PATCH","/git/refs/heads/main",{"sha":commit,"force":False})
    except urllib.error.HTTPError as e: print("ref update failed",e.code,"retrying"); continue
    got=req("GET",f"/contents/{DEST}/MANIFEST.json?ref=main")
    back=json.loads(base64.b64decode(got["content"])); assert back==manifest,"manifest mismatch"
    print("LANDED+VERIFIED so-real main",commit,flush=True); break
else: raise SystemExit("LANDING FAILED")
