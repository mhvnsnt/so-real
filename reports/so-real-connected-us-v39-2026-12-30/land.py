import subprocess,json,base64,os,urllib.request,urllib.error,hashlib
tok=subprocess.run(["gh","auth","token"],capture_output=True,text=True).stdout.strip()
BASE=os.path.expanduser('~/workspace/so-real-connected-us-v39'); DEST='reports/so-real-connected-us-v39-2026-12-30'
names=['REPORT.md','board.jpg','mesh_audit.py','mesh_audit.json','twoway_cloth_softbody.py','twoway_result.json','connected_us_scale.py','scale_result.json','quality_convergence.json','audit-cape-quality.md','research-topology-gta.md','land.py']
# NeDO pulled source (Apache-2.0) key files, no .git
for root,dirs,files in os.walk(os.path.join(BASE,'nedo-src')):
    dirs[:]=[d for d in dirs if d!='.git']
    for f in files:
        p=os.path.relpath(os.path.join(root,f),BASE)
        if os.path.getsize(os.path.join(BASE,p))<2_000_000: names.append(p)
manifest={n:hashlib.sha256(open(os.path.join(BASE,n),'rb').read()).hexdigest() for n in names}
json.dump(manifest,open(os.path.join(BASE,'MANIFEST.json'),'w'),indent=1); names.append('MANIFEST.json')
API="https://api.github.com/repos/mhvnsnt/so-real"
def req(m,path,data=None):
 r=urllib.request.Request(API+path,method=m,data=json.dumps(data).encode() if data else None,headers={"Authorization":f"Bearer {tok}","Accept":"application/vnd.github+json","Content-Type":"application/json"})
 with urllib.request.urlopen(r,timeout=300) as x: return json.loads(x.read() or b"{}")
for attempt in range(6):
 head=req("GET","/git/ref/heads/main")["object"]["sha"]; bt=req("GET",f"/git/commits/{head}")["tree"]["sha"]; tree=[]
 for n in names:
  raw=open(os.path.join(BASE,n),'rb').read(); blob=req("POST","/git/blobs",{"content":base64.b64encode(raw).decode(),"encoding":"base64"})
  tree.append({"path":f"{DEST}/{n}","mode":"100644","type":"blob","sha":blob["sha"]}); print(n,len(raw),flush=True)
 nt=req("POST","/git/trees",{"base_tree":bt,"tree":tree})["sha"]
 commit=req("POST","/git/commits",{"message":"So Real v39 TopologyAI NeDO MetaCloth two-way cloth soft-body pulled+proven, connected US CA-FL scale, Cape quality convergence audit - Muse Fringe","tree":nt,"parents":[head]})["sha"]
 try: req("PATCH","/git/refs/heads/main",{"sha":commit,"force":False})
 except urllib.error.HTTPError as e: print("ref fail",e.code); continue
 got=req("GET",f"/contents/{DEST}/MANIFEST.json?ref=main"); assert json.loads(base64.b64decode(got["content"]))==manifest
 print("LANDED+VERIFIED so-real main",commit); break
else: raise SystemExit("LAND FAILED")
