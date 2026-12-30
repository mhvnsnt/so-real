import json,pathlib,subprocess,sys
here=pathlib.Path(__file__).parent
out=subprocess.check_output([sys.executable,str(here/"graft_v49.py")],text=True); g=json.loads(out)
checks=[("base is v35 combined scene","v35" in g["base_scene"]),("v38 registry kept","v38" in g["v38_registry"]),
("deletions zero",g["deletions"]==0),("cars default fringe clearcoat",g["defaults"]["cars"]=="fringe_carconcept_clearcoat"),
("characters default fringe",g["defaults"]["characters"]=="fringe_v31"),("car fix grafted","parent-holder" in g["car_fix"]),
("building depth grafted","12m" in g["building_fix"]),("neon kept",any("HOTEL MAR" in k for k in g["kept"]))]
for n,ok in checks: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(o for _,o in checks)}/{len(checks)}")
sys.exit(0 if all(o for _,o in checks) else 1)
