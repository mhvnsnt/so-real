"""Drop SixNG-extracted GTA6 GLBs into gta6_slots/buildings/ -> they replace Poly Haven."""
import pathlib
SLOTS=pathlib.Path(__file__).parent/"gta6_slots"
def gta6_buildings(): return sorted((SLOTS/"buildings").glob("*.glb"))
def source(): return "GTA6" if gta6_buildings() else "PolyHaven-fallback"
if __name__=="__main__": print(source(), len(gta6_buildings()))
