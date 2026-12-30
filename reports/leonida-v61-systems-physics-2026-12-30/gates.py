#!/usr/bin/env python3
import json,pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from systems import run_all
r=run_all(); reg=json.loads(pathlib.Path(__file__).with_name('registry.json').read_text())
checks={
 'vehicle_travelled_gt_50m': r['vehicle']['travelled_m']>50,
 'self_collision_min_positive': r['self_collision_min_mm']>0,
 'cloth_exactly_4mm': r['cloth']['min_body_clearance_mm']==4.0,
 'hair_shoulder_clear': r['hair']['shoulder_clearance_mm']>=70,
 'ragdoll_bone_error_lt_1mm': r['ragdoll']['max_bone_error_mm']<1,
 'ragdoll_above_ground': r['ragdoll']['min_z']>=0.05,
 'world_street_clear': r['world_collision']['street_clear']==[],
 'world_building_hit': 'building' in r['world_collision']['building_hit'],
 'animation_14_clips': r['animation']['clips']==14,
 'animation_sequence_complete': len(r['animation']['sequence'])==13,
 'registry_zero_extracted_honest': reg['missing_exact']['gta6_extracted_meshes']==0,
 'wardrobe_live': r['wardrobe']['swap_live'] is True,
}
print(json.dumps(checks,indent=1))
print(f"GATES {sum(checks.values())}/{len(checks)}")
assert all(checks.values())
# — Muse Cape
