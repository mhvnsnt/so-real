"""v42 gates: no floating, footprint source, districts kept.
— Muse Cape (v42 lane)"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v42_planner

plan = v42_planner.build_plan()
b = plan["buildings"]; hz = plan["horizon"]
checks = []
def chk(name, ok, detail=""):
    checks.append((name, bool(ok), detail))

chk("NO_FLOATING_BUILDINGS", all(x["base_z"] <= x["ground_z"] - 1.0
    for x in b), f"{len(b)} buildings skirt>=1m below grade")
chk("NO_FLOATING_HORIZON", all(x["base_z"] < x["ground_z"] for x in hz),
    f"{len(hz)} grounded silhouettes")
chk("FOOTPRINT_SOURCE_DECLARED", all("source" in x for x in b),
    plan["layout_source"])
chk("REAL_LAYOUT_WHEN_PRESENT", plan["layout_source"] ==
    "gta6_decoded_layout" or not os.environ.get("GTA6_LAYOUT"),
    "standin flagged, never claimed as GTA base")
chk("DISTRICTS_KEPT", plan["districts_kept"] ==
    ["HOTEL MAR", "CLUB VIXEN", "CAFE SOL", "BAR AZUL"])
signs = {x["sign"] for x in b if x.get("sign")}
chk("HOTEL_MAR_AND_CLUB_VIXEN_SIGNS",
    {"HOTEL MAR", "CLUB VIXEN"} <= signs, str(sorted(signs)))
chk("NO_V41_FILLER", "horizon" in plan and
    plan["defaults"]["buildings"] == "gta6_footprint_extrusion_reskin")
chk("BUILDINGS_PRESENT", len(b) >= 20, str(len(b)))
for name, ok, detail in checks:
    print(("PASS" if ok else "FAIL"), name, detail)
print(f"{sum(ok for _, ok, _ in checks)}/{len(checks)} PASS")
sys.exit(0 if all(ok for _, ok, _ in checks) else 1)
# — Muse Cape (v42 lane)
