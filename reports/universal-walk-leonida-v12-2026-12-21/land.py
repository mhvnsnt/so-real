import subprocess, json, base64, os, urllib.request, urllib.error, hashlib
tok = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True).stdout.strip()
BASE = os.path.expanduser('~/workspace/universal-walk-leonida-v12')
DEST = 'reports/universal-walk-leonida-v12-2026-12-21'
files = []
# video + contact sheet as base64 chunks under GitHub per-file limits
for name in ['universal-walk-leonida-v12.mp4', 'contact-sheet.jpg']:
    raw = open(os.path.join(BASE, name), 'rb').read()
    b64 = base64.b64encode(raw)
    os.makedirs(os.path.join(BASE, 'landing'), exist_ok=True)
    n = 0
    for i in range(0, len(b64), 20_000_000):
        part = f'{name}.b64.{n:03d}'
        p = os.path.join(BASE, 'landing', part)
        open(p, 'wb').write(b64[i:i + 20_000_000])
        files.append((f'{DEST}/{part}', p))
        n += 1
    print(name, len(raw), 'bytes', n, 'chunks')
for name, src in [('REPORT.md', 'REPORT.md'),
                  ('ANIMATION_BLENDING_STANDARD.md', 'ANIMATION_BLENDING_STANDARD.md'), ('scene.py', 'work/scene.py'),
                  ('WALK_FACING_CAMERA_STANDARD.md', 'WALK_FACING_CAMERA_STANDARD.md'),
                  ('HAIR_FLOOR_GATE_STANDARD.md', 'HAIR_FLOOR_GATE_STANDARD.md'),
                  ('land.py', 'work/land.py'), ('XBOX_STEAM_INVENTORY_WIRING.md','XBOX_STEAM_INVENTORY_WIRING.md')]:
    files.append((f'{DEST}/{name}', os.path.join(BASE, src)))
files.append(('docs/WALK_FACING_CAMERA_STANDARD.md', os.path.join(BASE,'WALK_FACING_CAMERA_STANDARD.md')))
files.append(('docs/HAIR_FLOOR_GATE_STANDARD.md', os.path.join(BASE,'HAIR_FLOOR_GATE_STANDARD.md')))
files.append(('docs/SELF_COLLISION_STANDARD.md', os.path.join(BASE,'SELF_COLLISION_STANDARD.md')))
files.append(('docs/ANIMATION_BLENDING_STANDARD.md', os.path.join(BASE,'ANIMATION_BLENDING_STANDARD.md')))
manifest = {os.path.basename(p): hashlib.sha256(open(p, 'rb').read()).hexdigest()
            for _, p in files}
mpath = os.path.join(BASE, 'landing', 'MANIFEST.json')
json.dump(manifest, open(mpath, 'w'), indent=1)
files.append((f'{DEST}/MANIFEST.json', mpath))

API = "https://api.github.com/repos/mhvnsnt/so-real"
def req(method, path, data=None):
    r = urllib.request.Request(API + path, method=method,
        data=json.dumps(data).encode() if data is not None else None,
        headers={"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=300) as resp:
        return json.loads(resp.read() or b"{}")

for attempt in range(6):
    head = req("GET", "/git/ref/heads/main")["object"]["sha"]
    base_tree = req("GET", f"/git/commits/{head}")["tree"]["sha"]
    tree = []
    for repo_path, local in files:
        raw = open(local, "rb").read()
        blob = req("POST", "/git/blobs",
                   {"content": base64.b64encode(raw).decode(), "encoding": "base64"})
        tree.append({"path": repo_path, "mode": "100644", "type": "blob", "sha": blob["sha"]})
        print("blob", repo_path, len(raw), blob["sha"][:8], flush=True)
    new_tree = req("POST", "/git/trees", {"base_tree": base_tree, "tree": tree})["sha"]
    commit = req("POST", "/git/commits",
                 {"message": "Leonida v12: native HD 1280x720 OIDN, finger hemisphere smoothing, fuller environment, verified Xbox/Steam inventory wiring 2026-12-21",
                  "tree": new_tree, "parents": [head]})["sha"]
    try:
        req("PATCH", "/git/refs/heads/main", {"sha": commit, "force": False})
    except urllib.error.HTTPError as e:
        print("ref update failed", e.code, "retrying on new head"); continue
    got = req("GET", f"/contents/{DEST}/MANIFEST.json?ref=main")
    back = json.loads(base64.b64decode(got["content"]))
    assert back == manifest, "manifest mismatch"
    print("LANDED+VERIFIED so-real main", commit, flush=True)
    break
else:
    raise SystemExit("LANDING FAILED")
