"""v62 gates — Muse Cape. Run: python3 gates.py render.log"""
import json, re, sys
log=open(sys.argv[1]).read() if len(sys.argv)>1 else ''
reg=json.load(open('registry.json')) if False else None
checks=[]
def ck(name,ok): checks.append((name,bool(ok))); print(('PASS' if ok else 'FAIL'),name)
m=re.search(r'ACTUAL_BUILDINGS=(\d+) ACTUAL_MODULES=(\d+) PROCEDURAL_BUILDINGS=(\d+)',log)
ck('actual buildings >=28', m and int(m.group(1))>=28)
ck('actual modules >5000', m and int(m.group(2))>5000)
ck('procedural buildings 0', m and m.group(3)=='0')
ck('old facade trees hidden', 'hidden old extrusion/facade trees 7' in log)
ck('kit meshes 147', 'kit meshes 147' in log)
ck('neon blades 4', log.count('V62 blade')>=8)
ck('still rendered', 'STILL DONE' in log)
print(f"{sum(v for _,v in checks)}/{len(checks)} gates pass")
sys.exit(0 if all(v for _,v in checks) else 1)
