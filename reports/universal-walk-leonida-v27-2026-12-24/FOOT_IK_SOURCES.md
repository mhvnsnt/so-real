# Foot planting / ground sensing / foot IK - sources pulled Dec 23 2026

Owner order Dec 23 14:37 CST: foot planting to ground, foot IK, ground
sensing perfect like GTA 6 / all GTA games, straight from code/source,
get everything from GTA 6, GTA 5, FiveM, Open GTA 6 / OpenVI, hook it
all up to the clips.

## What was actually got (plain state)

### GTA V / FiveM (public code + natives, pulled and used)
- Ground sensing native: `GET_GROUND_Z_FOR_3D_COORD(x,y,z,&groundZ,...)`
  - ground elevation from collision below the point; only where collision
    is loaded. FiveM Lua: `local found, groundZ = GetGroundZFor3dCoord(...)`.
  - https://cfxnatives.dev/natives/GET_GROUND_Z_FOR_3D_COORD
  - https://appi-rp.com/natives/0xc906a7dab05c8d2b
- Ped IK bones in the GTA V skeleton (the engine's own IK targets):
  `IK_L_Foot = 0xFEDD`, `IK_R_Foot = 0x8AAE`, `SKEL_L_Foot = 0x3779`,
  `SKEL_R_Foot = 0xCC4D`, `IK_Root = 0xDD1C`, `MH_L_Knee/MH_R_Knee`
  (knee helpers), `PH_L_Foot/PH_R_Foot`.
  - https://cfxnatives.dev/natives/GET_PED_BONE_INDEX
- Vehicle IK settings pattern (`vehiclelayouts.meta` IKSettings:
  BONETAG_L_FOOT/R_FOOT -> IK_FOOT_REST / IK_PEDAL_GAS): GTA pins feet to
  world targets with IK, same target-pinning idea as foot lock.
  - https://fivemcar.net/blog/fivem-vehiclelayouts-meta-guide
- Ped reset flag `PRF_UseProbeSlopeStairsDetection = 247` - GTA peds have
  a probe-based slope/stairs detection mode (more expensive probe).
  - https://gist.github.com/gtasnail/57e58de37a583616ca4b822e8ab49e45
- GTA V-style analytical 2-bone foot-IK + slope ankle alignment is the
  documented community replication of the GTA V system (curbs/slopes).
  - https://github.com/MarryBye/GTASAV-Mods-Bundle/
- Euphoria (NaturalMotion) in RAGE is the physics-reaction layer on top
  of locomotion animation in GTA IV/V, not the normal walk itself;
  normal walking = clips + IK ground adaptation.
  - https://gta.fandom.com/wiki/Euphoria

### GTA VI / OpenVI / SixNG (tools held, files not held)
- OpenVI: explorer/cataloger for own-install RPF9 archives, 61,500 clip
  dictionaries, ~2,900 ped models, glTF/PNG export, on-foot collision
  walking in world viewer. No game files, no decryption of TOC.
  - https://github.com/TheoBIET/OpenVI
- SixNG: extractor for own GTA VI install (Xbox Series RPF9): rigged
  characters + animation clips to GLB, map placements, collision split
  by surface type, navmesh/roads. No game data included.
  - https://github.com/holdmysocks/SixNG
  - https://gtavimods.org/en/mods/sixng-65351c
- Tool index: http://github.com:443/Ahmet-Dedeler/awesome-gta6-reverse-engineering
- Held locally already: ~/workspace/gta6-source-pull-dec20/tools/
  (SixNG, gta6-explorer, openRAGE, vicerpf), FiveM stack
  ~/workspace/fivem-pull-dec20/, GTA V pull ~/workspace/gta5-pull-dec20/.
- NOT held: readable GTA VI own-copy install folder (.rpf). Xbox package
  encrypted; saves = layout/catalogue/schema only. So GTA VI clips /
  collision / IK data cannot be exported yet; pipeline wired ready.
  No pirated/leaked archives pulled. Nothing claimed as GTA VI material.

### Industry foot-IK method (predictive, biomechanical)
- Ubisoft GDC16 "Fitting the World": predictive per-foot ground path,
  capsule-cast ground detection with normals, foot locking (position
  locked, free to rotate), hip height follows predicted slope, foot
  pitch by heading/slope, ground envelope between steps.
  - https://ia803205.us.archive.org/29/items/GDC2016Roche/GDC2016-Roche.pdf

## How it is hooked to the clips (v20 scene.py)
Shipped KirikoWalk/AdriWalk exact (default draft walks untouched) ->
feminine arm layer -> NEW foot layer per frame:
1. Sense: heel/toe/lateral BVH raycasts vs drawn sidewalk/road/curb mesh
   (GetGroundZFor3dCoord analog) + ground normal/slope pitch/roll.
2. Contact: ankle height above sensed planted height + vertical velocity
   (toe-off release), weight ramp, idle stance planted too.
3. Lock: planted foot world XY captured at contact and held (anti-slide);
   leg solved to lock target by analytic two-bone IK, forward knee pole
   (IK_L_Foot/IK_R_Foot target analog).
4. Align: ankle pitch/roll to sensed slope while planted.
5. Predict: swing-foot probe 0.28m ahead of toe; curb/step higher than
   current ground lifts swing foot before contact.
6. Safety: root penetration clamp (the old whole system) stays last.
Gate every frame: FOOTIKGATE contact weight, ankle height, IK correction,
planted slide mm/frame, sole clearance, slope pitch. FOOTIK=0 = v19 A/B.
