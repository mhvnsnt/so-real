# Leonida env v32 anti-flat/procedural (Dec 25)
Owner: keep upgrading, some stuff still flat/procedural hand-built.
Newest main checked f41170f (Fringe v31 character end, untouched,
no duplication). Env lane continues v24 (fff9d09) — numbered v32
to avoid Fringe v25-v31 character versions.
— Muse Cape (v32-env lane)

## Fixed (v24 named defects + flat audit, FLAT-AUDIT.md)
- Signs: 338 letter-bar/backing objects deleted; 19 real extruded
  bevel neon text signs (CAFE SOL, HOTEL MAR, ...).
- Storefront backs: 228 parts (service doors/steps, vent pipes,
  dumpsters+lids+casters, AC units+fan grilles, back panels).
- Towers: 81 crowns in 4 forms (stepped tiers, hip roofs, barrel
  vaults, fin crowns+beacons) + 122 corner fins.
- Green cast: warm grade green 0.94/red 1.04/blue 0.98, sat 1.22.
- Cars/peds in proof: 25 clearcoat cars (sloped glass, wheels/
  hubs, lights, grille, mirrors), 16 articulated pedestrians.
- Shrubs: ico blobs replaced with scaled island_tree real foliage.
- Proof cameras reframed into street (v24 proof-a faced horizon).

## Proof
proof-a/b/c 1280x720 Cycles s32 OIDN, eye-checked.
Counts: towers 81, trees 21, props 82, storefronts 19,
real_pbr_facades 10, procedural_fallback 0, neon signs 19,
back parts 228, crowns 81/4 forms, fins 122, cars 25, peds 16.
Gates 10/10 PASS (gates.py, no-flat metrics).

## Remaining flat (honest)
Tower footprints planner rectangles (not real GTA footprints);
car bodies beveled boxes (not real car meshes); ped capsules
(not Fringe rigged peds); distant ground plane flat.
Unlocks: GTA V own-copy CodeWalker/Sollumz meshes, CC0 car/ped
meshes into planner slots. Community inventory held 8/11 (v24).
— Muse Cape (v32-env lane)
