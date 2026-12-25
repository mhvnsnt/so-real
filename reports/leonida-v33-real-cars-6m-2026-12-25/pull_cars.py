"""Pull real cars legitimately: Khronos CarConcept CC BY 4.0 (Eric
Chadwick/Darmstadt Graphics Group) + Poly Haven covered_car CC0.
GTA6 cars: own-copy RPF9 via SixNG/OpenVI into same assets dir.
— Muse Cape"""
import hashlib, json, os, urllib.request
A = os.environ.get("V33_ASSETS", os.path.expanduser(
    "~/workspace/so-real/work-v33/assets"))
def fetch(u):
    return urllib.request.urlopen(urllib.request.Request(
        u, headers={'User-Agent': 'Mozilla/5.0 SoReal/1.0'})).read()
os.makedirs(A, exist_ok=True)
data = fetch("https://raw.githubusercontent.com/KhronosGroup/"
             "glTF-Sample-Assets/main/Models/CarConcept/"
             "glTF-Binary/CarConcept.glb")
open(os.path.join(A, "CarConcept.glb"), "wb").write(data)
print("CarConcept", len(data), hashlib.sha256(data).hexdigest())
d = json.loads(fetch("https://api.polyhaven.com/files/covered_car"))
g = d["gltf"]["2k"]["gltf"]
os.makedirs(os.path.join(A, "covered_car"), exist_ok=True)
open(os.path.join(A, "covered_car/covered_car_2k.gltf"), "wb").write(
    fetch(g["url"]))
for rel, info in g.get("include", {}).items():
    p = os.path.join(A, "covered_car", rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(fetch(info["url"]))
print("covered_car CC0 pulled")
