import json,os
p=json.load(open(os.path.join(os.path.dirname(__file__),"v39_plan.json")))
checks={
 "next_blocks_24":len(p["next_blocks"])==24,
 "horizon_360":len(p["horizon"])==36 and max(h["angle_deg"] for h in p["horizon"])==350,
 "props_60":len(p["props"])==60,
 "signs_all_blocks":all(b["sign"] for b in p["next_blocks"]),
 "no_handtool_cars":p["defaults"]["cars"].startswith("fringe"),
 "sky_default_best":p["defaults"]["sky"]=="ours_v33_hdri_glossy",
 "beyond_hero_street":min(b["s"] for b in p["next_blocks"])>=58,
 "proof_v37_exists":os.path.exists(os.path.join(os.path.dirname(__file__),"proof/contact-v37-2026-12-26.jpg")),
}
for k,v in checks.items(): print(k,"PASS" if v else "FAIL")
assert all(checks.values()); print(f"GATES {len(checks)}/{len(checks)} PASS")
# — Muse Cape
