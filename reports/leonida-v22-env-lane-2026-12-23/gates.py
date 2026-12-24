"""v22 env gates — run: python3 gates.py (exit 0 = PASS)
— Muse Cape (v22-env lane)"""
import colorsys, sys
from v22_env_planner import build_plan, PALETTE, CAR_PAINTS

plan=build_plan(); fails=[]
def check(name,cond):
    print(("PASS" if cond else "FAIL"),name)
    if not cond: fails.append(name)

tp=plan["traffic_paints"]
check("TRAFFIC_SLOTS_5",len(tp)==5)
check("PAINTS_8_PALETTE",len(CAR_PAINTS)==8)
check("PAINTS_SATURATED",all(colorsys.rgb_to_hsv(*PALETTE[p])[1]>0.35 for p in CAR_PAINTS))
check("PAINTS_DISTINCT_SLOTS",len({t["paint"] for t in tp})==5)
check("PAINT_SHADER_KEPT",all(t["shader"]["coat_weight"]==1.0 and t["shader"]["metallic"]==0.85 for t in tp))
sf=plan["storefronts"]
check("STOREFRONTS_>=16",len(sf)>=16)
check("STOREFRONT_BOTH_SIDES",{s["side"] for s in sf}=={-1,1})
check("STOREFRONT_DEPTH",all(0.8<=s["recess_m"]<=1.6 and s["mullions"]>=2 for s in sf))
check("CROSSWALK_CLEAR",all(abs(s["s"]-(-13.5))>3.5 for s in sf))
tv=plan["time_variants"]
check("TIME_3_VARIANTS",set(tv)=={"day","dusk","night"})
check("NIGHT_EMISSIVE_UP",tv["night"]["sign_emissive"]>tv["day"]["sign_emissive"]
      and tv["night"]["sun_energy"]<tv["day"]["sun_energy"])
check("RENDER_2K_OIDN",plan["render"]["texcap_city"]==2048
      and plan["render"]["samples_min"]>=16 and plan["render"]["denoise"]=="OIDN")
check("DETERMINISTIC",build_plan()==plan)
print("GATES",13-len(fails),"/13", "PASS" if not fails else f"FAIL {fails}")
sys.exit(1 if fails else 0)
