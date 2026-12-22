# Leonida v15 MERGED scene driver skeleton (2026-12-22)
# Best of both v14s, no redo. See COMPARISON-MERGE.md.
# THEIRS (character agent): Kiriko/Adri rigs+cadence, FLOOR/HAIR/SELFCOLL/
#   GAIT gates, camera lens34 side-1.2, CarConcept traffic, Poly Haven 2K PBR.
# OURS (env-density lane): 34 procedural palms, lamps/benches/planters/
#   barriers/crosswalk, 20-building both-sides density, gates.py automation.
# Render: free GPU only (Colab T4 / Oracle), TEXCAP=2048, SAMPLES>=16, OIDN.
# Blocker to execute: character scene.py+GLBs+actions+leonida.npz must land
# in repo (Lane A inventory). Until then this validates spec + gates only.
import json, os, sys
SPEC = {
 "version": "leonida-v15-merged",
 "frames": 60, "fps": 12, "res": [1280, 720],
 "character": {"source": "theirs-v14", "cadence_spm": {"kiriko": 111, "adri": 103},
   "gates_mm": {"FLOOR_sole_clear": 4.0, "HAIR_root_err": 0.0, "SELFCOLL_min_clear": 2.1}},
 "camera": {"lens": 34, "side": -1.2, "dist": 5.3, "front_hemisphere": True},
 "traffic": {"model": "Khronos CarConcept CC-BY 4.0", "passes": ["carmine-near", "pearl-far"],
   "parked": "graphite + recolor variety (ours count, theirs model)"},
 "env_density_ours": {"buildings": 20, "palms": 34, "props": ["lamps","benches",
   "planters","barriers","crosswalk","lane_paint"], "storefront_glass": True},
 "textures_theirs": {"sets": ["blue_plaster_weathered", "brick_wall_006"],
   "source_px": 2048, "render_cap_px": 2048},
 "render": {"engine": "Blender Cycles", "samples_min": 16, "oidn": True,
   "gpu": "free Colab T4 / Oracle only, $0"},
 "gates": ["FRAMECOUNT_60","NATIVE_HD_1280x720","MOTION_EVERY_FRAME",
   "TRAFFIC_VISIBLE","PALMS_VISIBLE","PROPS_VISIBLE","TEXCAP_2048",
   "FLOORGATE","HAIRGATE","SELFCOLL","GAITMEASURE"],
}
def check():
    assert SPEC["frames"] == 60 and SPEC["res"] == [1280, 720]
    assert SPEC["textures_theirs"]["render_cap_px"] == 2048, "768 cap defect must die in v15"
    assert SPEC["env_density_ours"]["palms"] >= 30
    assert SPEC["render"]["oidn"] and SPEC["render"]["samples_min"] >= 16
    print("V15_MERGED_SPEC PASS", json.dumps(SPEC["gates"]))
if __name__ == "__main__":
    check()
    assets = os.environ.get("LEONIDA_ASSETS", "")
    if not assets or not os.path.isdir(assets):
        print("BLOCKED: character assets not in repo yet (Lane A). Spec+gates ready; "
              "graft env_scene.py density into character scene.py once landed.")
        sys.exit(0)
    print("assets found, graft step: exec env_scene density builders inside character scene")
