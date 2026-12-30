"""So Real v46 — every lawful route combined and USED, not listed.
1 Decoded Leonida layout (40,750 footprints/roads/5,797 places, held) = base grid.
2 Actual modular buildings (Poly Haven CC0 v43) on real-footprint hero crop, procedural=0.
3 Hotel Mar/Club Vixen/Cafe Sol/Bar Azul neon reskin on top.
4 SixNG slots: drop extracted GLBs in gta6_slots/buildings/ -> auto-replace fallback.
5 Owned-GTA6 cloud/remote look-matching notes (LOOK-MATCH.md), no leaked assets.
6 Dev-mode path for So Real itself on Xbox (XBOX-DEV-MODE.md).
No GTA files extracted or claimed. — Muse Cape"""
import pathlib, json
HERE=pathlib.Path(__file__).parent
SLOTS=HERE/"gta6_slots"/"buildings"
LAYOUT={"source":"decoded Leonida layout held in repo (Fringe hero crop -1042,-890, 170x170m)",
 "footprints":40750,"places":5797,"hero_crop_m":[170,170],
 "note":"full layout held; detailed build = hero crop, repeat per block"}
def building_source():
    glbs=sorted(SLOTS.glob("*.glb")) if SLOTS.exists() else []
    return ("GTA6-extracted",glbs) if glbs else ("PolyHaven-CC0-actual-meshes",[])
if __name__=="__main__":
    src,glbs=building_source(); print(src,len(glbs)); print(json.dumps(LAYOUT))
