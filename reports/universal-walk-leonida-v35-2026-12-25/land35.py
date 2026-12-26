import subprocess,json,base64,os,urllib.request,urllib.error,hashlib,gzip
tok=subprocess.run(["gh","auth","token"],capture_output=True,text=True).stdout.strip()
BASE=os.path.expanduser('~/workspace/universal-walk-leonida-v35'); DEST='reports/universal-walk-leonida-v35-2026-12-25'
os.makedirs(os.path.join(BASE,'landing'),exist_ok=True)
files=[]
# video + contact sheet b64 chunks <20MB
for name in ['universal-walk-leonida-v35-cape-graft-bake-full60.mp4','contact-sheet.jpg']:
 raw=open(os.path.join(BASE,name),'rb').read(); b64=base64.b64encode(raw)
 for i in range(0,len(b64),15000000):
  part=f"{name}.b64.{i//15000000:03d}"; p=os.path.join(BASE,'landing',part); open(p,'wb').write(b64[i:i+15000000]); files.append((f'{DEST}/{part}',p))
# baked action gzip b64 (9.4MB json)
raw=gzip.compress(open(os.path.join(BASE,'work/trio_baked_action.json'),'rb').read(),9)
p=os.path.join(BASE,'landing','trio_baked_action.json.gz'); open(p,'wb').write(raw); files.append((f'{DEST}/trio_baked_action.json.gz',p))
for dest,local in [('REPORT.md','REPORT.md'),('BAKE_AUDIT.md','BAKE_AUDIT.md'),('cape_OPTIONS.json','work/cape_OPTIONS.json'),('trio_walk_templates.json','trio_walk_templates.json'),('scene.py','work/scene.py'),('render35.sh','work/render35.sh'),('bake_driver.sh','work/bake_driver.sh'),('land35.py','work/land35.py')]:
 files.append((f'{DEST}/{dest}',os.path.join(BASE,local)))
manifest={os.path.basename(p):hashlib.sha256(open(p,'rb').read()).hexdigest() for _,p in files}
mp=os.path.join(BASE,'landing','MANIFEST.json'); json.dump(manifest,open(mp,'w'),indent=1); files.append((f'{DEST}/MANIFEST.json',mp))
API="https://api.github.com/repos/mhvnsnt/so-real"
def req(m,path,data=None):
 r=urllib.request.Request(API+path,method=m,data=json.dumps(data).encode() if data else None,headers={"Authorization":f"Bearer {tok}","Accept":"application/vnd.github+json","Content-Type":"application/json"})
 with urllib.request.urlopen(r,timeout=300) as x: return json.loads(x.read() or b"{}")
for attempt in range(6):
 head=req("GET","/git/ref/heads/main")["object"]["sha"]; bt=req("GET",f"/git/commits/{head}")["tree"]["sha"]; tree=[]
 for rp,local in files:
  raw=open(local,'rb').read(); blob=req("POST","/git/blobs",{"content":base64.b64encode(raw).decode(),"encoding":"base64"})
  tree.append({"path":rp,"mode":"100644","type":"blob","sha":blob["sha"]}); print(rp,len(raw),flush=True)
 nt=req("POST","/git/trees",{"base_tree":bt,"tree":tree})["sha"]
 commit=req("POST","/git/commits",{"message":"Leonida v35 FULL60 Cape graft OPTIONS default-best + shot-bake fixed multi-start exact solver, bake needed only - Muse Fringe","tree":nt,"parents":[head]})["sha"]
 try: req("PATCH","/git/refs/heads/main",{"sha":commit,"force":False})
 except urllib.error.HTTPError as e: print("ref fail",e.code); continue
 got=req("GET",f"/contents/{DEST}/MANIFEST.json?ref=main"); assert json.loads(base64.b64decode(got["content"]))==manifest
 print("LANDED+VERIFIED so-real main",commit); break
else: raise SystemExit("LAND FAILED")
