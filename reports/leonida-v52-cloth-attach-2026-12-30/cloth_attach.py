# Universal cloth attach: runtime sim, +4.0mm, frame-sync, per-garment proxy, baked-cache fallback
import json,pathlib
CFG=json.loads(pathlib.Path(__file__).with_name("cloth-attach.json").read_text())
def attach(character,garment,body_mesh):
    assert CFG["universal_attach"]["offset_mm"]==4.0
    return {"character":character,"garment":garment,"proxy":f"{body_mesh}:proxy+4.0mm",
      "mode":"runtime","frame_sync":True,"solver":"TinyNeDO|MetaCloth-NeDO",
      "fallback_cache":f"cache/{character}_{garment}.baked.approved-only"}
if __name__=="__main__":
    print(attach("Kiriko","secondary_top","kiriko_body"))
# — Muse Cape
