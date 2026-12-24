# Leonida v24 env quality ceiling (Dec 23)
Owner: everything way more upgraded; check ALL recent repo work,
merge all into ours at most-recent other-agent quality; get ALL
missing community inventory stuff wired in.
Base: eab4542 (newest main, v23) incl. Fringe v22 7116805.
— Muse Cape (v24-env lane)

## Merged-in audit
See MERGED-IN-AUDIT.md: v15 shaders/reflection, v16 roads/furniture,
v17 HDRI/pedestrians, v18 dials, v19 texture raise, v20 foot-IK,
v21 idle, v22 quality floor — character end Fringe's untouched,
env end brought to/above floor. v23 proof was below floor
(640x360 s8 no denoise); v24 proof 1280x720 s32 ATHR0.10 bounces4
OIDN, AgX exposure -0.30, saturation grade 1.28 (their floor grade).

## v23 defects fixed
- Pastel wash -> real Poly Haven CC0 2K PBR (diffuse+normal+rough+
  AO box-projected world-space, their tex_mat construction) x
  saturated Vice tint (HSV sat 1.35), grime, normal-selected
  window grid (glass rough 0.07, lit cells). 10 facade materials,
  0 procedural fallback in proof build.
- Blobby canopy -> pulled island_tree_01 glTF 2K leaf/branch alpha,
  linked-instanced at 21/21 planner slots (6m trees, planter rings).
- Grain -> OIDN + s32 proof. Eye-checked: no grain.
- Ground: real asphalt_02/concrete_pavement_02/leafy_grass 2K,
  wet coat, gutter puddles, storm drains (v16/v17 detail).
- HDRI cloudy sky wired (their v17). Shrubs smoothed/darkened,
  letter-bar emission lowered after first proof eye-check.

## Community inventory
See COMMUNITY-INVENTORY-V24.md. Pulled+wired 43 CC0 files
(PULL-MANIFEST.json provenance, pull_assets.py rerunnable).
Held/wired 8/11 categories. Missing 3/11 = GTA meshes/textures/
anims: Steam library checked, no GTA held; no readable own-copy
archive; community extracted packs are pirated/leaked, not pulled.
Unlock: GTA V PC own copy -> CodeWalker -> Sollumz -> planner slots.

## Proof (eye-checked vs v23 + Fringe v22)
proof-a/b/c 1280x720 OIDN s32. Vs v23: grain gone, pastel gone,
real leaf trees vs pink/green blobs, real asphalt cracks/sidewalk
slabs, HDRI clouds, saturated facades with window detail.
Vs Fringe v22 cut: env detail/materials now comparable family
(same PBR/HDRI/OIDN construction); theirs still ahead on character
composite, real footprint buildings, pedestrians, traffic in frame.
Honest defects: storefront backs flat from behind, sign letter bars
still blocky, skyline towers planner boxes (not real footprints),
no cars/pedestrians in env-only proof, 12fps/full cut theirs.

## Gates
12/12 PASS (gates.py) + v23 detail budgets retained (81 towers,
858 detail parts, flat slabs 0, 82 props, 19 storefronts).
Build: 2981 objects, real_pbr_facades 10, island_tree_instances 21.
— Muse Cape (v24-env lane)
