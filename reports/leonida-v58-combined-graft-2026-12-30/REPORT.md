# So Real v58 combined graft, no halfway — Muse Fringe
Date: 2026-12-30. Owner: converge quality everywhere, graft v48 buildings +
v47 ground + v41 road + v47 neon into combined v35 sky/reflections/textures,
fresh render, eye zoom, land main, deletions 0.

## What was halfway before
Cape v41 (79341b5c road/horizon), v47 (c8130d35 ground/blade neon),
v48 (de52ac96 actual buildings) were standalone env proofs; v49 (68c8c3c)
restored combined base as code/gates only; v50 (0a9c4b19) rendered combined
stills without the v41/v47/v48 grafts executed. v58 executes all of them
inside the combined v35/v37 hero scene (trio, clearcoat cars, HDRI sky).

## Graft (graft_v58.py, additive, deletions 0)
Standalone s/perp coords transformed into hero street frame DIR/PERP.
- v48 buildings: 20 buildings, 2,388 actual Poly Haven modular facade
  modules (CC0, local 2k kit), 12m deep, side walls full depth, solid core,
  roof + base slabs, crowns. Procedural buildings 0.
- v47 ground: PBR asphalt/concrete/grass (diffuse/rough/normal), raised
  sidewalks + curbs both sides beyond hero spans, zebra crosswalks at
  s=+-38, 20 street lamps with emissive heads.
- v41 road: continuation segments both ends curving (plan v41_plan.json),
  link strips hero-to-continuation, 6 cross streets with sidewalks,
  lane dashes, ground blend rings 180/320/480/680, 84-tower horizon ring
  aerial-fade. Road no longer ends in frame.
- v47 neon: perpendicular blade signs HOTEL MAR / CLUB VIXEN / CAFE SOL /
  BAR AZUL, double-sided + bracket + backing, readable along street.
  Eye-caught mirror defect (basis determinant -1) fixed: Z = X cross Y.
- v35 sky/reflections/textures kept + v39 audit fixes applied: HDRI 1.05
  exempt from texcap (was squashed 512), v15 wet asphalt restored
  (tint .24 rough_scale .52 specular .85 coat .40/.22), comment-swallowed
  transparent bounces / caustics / persistent data actually set,
  texcap aspect-preserving, TEXCAP 1024.

## Proof (fresh render, eye-zoomed)
Native 1280x720 Cycles SAMPLES4 ATHR0.08 BOUNCES6 glossy6 OIDN
texcap1024/girl768/prop512 QUALITYGATE pass (above v20 floor, no grain).
still-trio.png t=2.5 cruise front camera; still-wide.png CAMDIST16 street.
Graft gate log: buildings 20 modules 2388 road 30 cross 6 horizon 84
ground 48 neon 4 lamps 20 procedural_buildings=0 deletions=0.
Eye: trio grounded, faces readable, cars clearcoat reflections + HDRI sky,
actual-module buildings both sides with depth/roofs, lamps row, road +
sidewalks continue past frame, blade neon readable (after mirror fix).

## Defects plain
- Pale footprint towers centre-background are pre-existing scene buildings,
  still flat-lit vs graft buildings; upgrade owed.
- Megami face partly shadowed under Flora, gauntlets chunky (v37 owed).
- Dark seam lines across hero sidewalk (pre-existing drawn-surface joins).
- Dani/Lilith peds still missing (guarded skip, v37 gap), barrel/cone
  props missing guarded. 12fps scene, stills proof not full60 this lane;
  full60 at this graft = next render (Kaggle GPU route v36/v37).
- Temporary CC0 city, never claimed GTA/Steam. No voice.

Files: REPORT.md, graft_v58.py, scene_v58.py, v41_plan.json,
still-trio.png, still-wide.png, MANIFEST.json.
Restore: WORKDIR=<v37 work + graft files> blender -b --python scene_v58.py -- still
— Muse Fringe
