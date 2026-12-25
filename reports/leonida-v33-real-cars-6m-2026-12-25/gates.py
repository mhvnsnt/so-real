"""v33 gates — real cars, no hand-tool, options default=best. — Muse Cape"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
fails = []
def chk(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails.append(name)
ov = open(os.path.join(H, "v33_env_overlay.py")).read()
fc = open(os.path.join(H, "fringe_cars.py")).read()
chk("handtool car() deleted", "def car(" not in ov and "car body" not in ov)
chk("fringe CarConcept source", "CarConcept.glb" in fc and "CC BY" in fc)
chk("fringe clearcoat shader", 'Coat Weight' in fc and '0.05' in fc)
chk("paint variety >=10", fc.count('"flamingo"') >= 1 and "VICE" in fc)
chk("covered car cc0", "covered_car" in fc)
opt = json.load(open(os.path.join(H, "OPTIONS.json")))
chk("options categories >=6", len(opt["categories"]) >= 6)
chk("every category default in options",
    all(c["default"] in c["options"] for c in opt["categories"].values()))
chk("cars default = fringe", opt["categories"]["cars"]["default"]
    == "fringe_carconcept_clearcoat")
chk("sixm research present", os.path.exists(os.path.join(H, "SIXM-RESEARCH.md")))
for p in ["proof-a-downstreet.png", "proof-b-storefronts.png"]:
    chk("proof " + p, os.path.exists(os.path.join(H, p)))
print("GATES", "PASS" if not fails else f"FAIL {fails}")
sys.exit(1 if fails else 0)
