import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from anim_system import *
fr=simulate()
checks={"frames_60":len(fr)==60,"clips_6":len(CLIPS)==6,"shots_4":len(TIMELINE)==4,
 "upper_flag_49":flag("loop","upper_body","secondary")==49,
 "slerp_hemisphere":abs(slerp([0,0,0,1],[0,0,0,-1],0.5)[3]-1)<1e-6,
 "smootherstep_ends":smootherstep(0)==0 and smootherstep(1)==1,
 "bone_map_17":len(BONE_MAP)==17,"timeline_covers_5s":TIMELINE[-1]["t1"]==5.0,
 "no_leaked_source":all("leak" not in c["source"] and "pirat" not in c["source"] for c in CLIPS)}
for k,v in checks.items(): print(k,"PASS" if v else "FAIL")
assert all(checks.values()); print(f"GATES {len(checks)}/{len(checks)} PASS")
# — Muse Cape
