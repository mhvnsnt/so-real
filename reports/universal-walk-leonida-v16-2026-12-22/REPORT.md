# Universal walk Leonida v16 — city/roads not procedural (2026-12-22)

Owner Dec 22 14:29 CST: keep upgrading everything, city/roads still
procedural, pull from GTA 6 / OpenVI. v16 on locked v15 standard
(shipped KirikoWalk/AdriWalk exact, idle->blend->walk->blend->idle,
hair/floor/self-collision gates, car clearcoat/reflection/brake physics).

## GTA/OpenVI plain state
No readable GTA VI own-copy install folder (.rpf archives) is held on
this VM; Xbox package is encrypted, saves/Save Garage hold layout/
catalogue/schema only. SixNG/OpenVI/vicerpf/gta6-explorer/openRAGE
pipeline remains wired ready (export_gta6.sh, RESEARCH.md in
gta6-source-pull-dec20). No pirated/leaked archives pulled, no GTA
material claimed. Reachable real material pulled instead, labelled
temporary, replaced piece by piece on own-copy export, never removed
first.

## Pulled fresh this lane (Poly Haven CC0 1k glTF, API)
fire_hydrant, water_manhole_cover, metal_trash_can, utility_box_02,
exterior_aircon_unit, rollershutter_door, island_tree_01,
modular_fire_escape (92MB total, local work/assets_local, swept after
landing). Placed: hydrant + trash cans + utility boxes on sidewalks,
manholes x3 in carriageway, rollershutter storefronts across street,
AC units mounted on across-street facade. Duplicate aged/rusted/
graffiti variant meshes in the kits removed (10, z-fighting doubles).

## Road/city construction geometry (was flat ribbons)
- Segmented curb stones (2m blocks, alternating concrete/gutter tint)
  both kerbs, replacing single 120m curb box read.
- Wet gutter channels both kerbs: dark asphalt PBR, coat 0.6,
  sky-reflective, plus gutter puddle reflection strips.
- Sidewalk expansion joints every 4m across walking band.
- Worn zebra crosswalk raised paint slabs behind girls.
- Asphalt patch repairs (dark tar seams) in carriageway.
- Asphalt PBR: tile 2.2m->1.5m (more aggregate detail), tint darker,
  coat/specular down (wet grey sheen defect v15), normal 1.6.

## Gates (still t2.5 + anim log)
FLOORGATE sole +4.0mm both, HAIRGATE 0.0mm, SELFCOLL Kiriko +3.7mm /
Adri +7.8mm at t2.5, facing==velocity, camera front, feet planted
contact shadows, Adri hair seated, Kiriko source outfit/tattoos.
Eye-checked still: hydrant/trash/utility/lamp/tree foreground,
segmented curb + gutter + lane paint read, cars reflective.

## Defects plain
Temporary CC0/CC-BY city never claimed GTA/Steam; footprint buildings
right background still flat slabs with window-grid shader (facade-kit
spans real geometry); AC/shutter placement partly hidden by footprint
buildings in some frames; road still smoother than real GTA asphalt;
12fps; no voice; texture cap 768 below 2K source (render memory).

## Landed cut
33-frame native HD chunk, 1280x720, 12fps, 2.75s, sha256 c8ba4d96...,
eye-checked f1/f12/f24/f33 contact sheet + f19 full frame: idle->
blend->walk, hydrant/trash/utility/tree/lamp foreground, segmented
curb/gutter/lane paint, reflective cars, feet planted, hair seated.
Service restart killed render at frame 33; frames 34-60 full cut owed,
resumable work/render_driver.sh (frames kept in work/frames).
