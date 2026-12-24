# Universal Walk Leonida v25 - Dani hydrant prop collision / avoidance

Date: 2026-12-24. Owner order 00:16 CST: Dani clipping through a fire
hydrant with no AI logic or collision; use GTA code and files and
stuff from other games to fix that.

## Root cause plain
Pedestrians walked a fixed straight lane (perp 9.6) with no prop
collision and no steering. Dani's lane passed 0.15m from the hydrant
centre (s -3.2, perp 9.75): capsule clearance -320mm, i.e. straight
through it. Same lane also clipped the street lamp at s -6.0
(-400mm) and the potted plant at s -6.5 (-100mm).

## Fix: GTA ped navigation + other-games local avoidance
Full sources in PED_AVOIDANCE_SOURCES.md. Plain held state: no
readable GTA own-copy install folder held (Xbox encrypted, saves =
layout/catalogue), so no GTA files used or claimed; the documented
GTA system design is implemented: navmesh-following peds
(TASK_FOLLOW_NAV_MESH_TO_COORD), props as navmesh blocking objects
(ADD_NAVMESH_BLOCKING_OBJECT / BLOCKING_OBJECT_WANDERPATH), keep to
pavements, object+ped avoidance on. Other games: Unity cylinder
agent + RVO, Unreal Detour crowd/RVO, Godot NavigationAgent
avoidance, ORCA preferred-velocity steering.

Implemented in scene.py, deterministic at 60Hz for render:
- 20 placed sidewalk props registered as blocking circle colliders
  (hydrant, lamps, planters, trash, utility, potted, crates, barrel,
  cardboard, trees), radius from measured glTF footprint.
- Ped capsule radius 0.30m. Desired velocity = lane + return-to-lane.
  RVO-style predictive steering: time-to-collision urgency steers
  around the blocking object (road side when dead ahead), slight
  slow-down passing, separation push in comfort radius.
- Other peds are moving RVO circles, half responsibility each.
- Acceleration/turn limit, lateral cap 0.55 m/s, facing == actual
  velocity, gait phase from travelled distance (no foot skate).
- Hard capsule-vs-prop resolve backstop: never ends a step in a prop.
- PEDAVOID-GATE asserts whole-clip minimum capsule clearance > 30mm.
  Measured: min_clear 82.3mm (Lilith vs street lamp t0.87); Dani
  steers perp 9.6 -> 8.75 around lamp/potted plant, back toward lane,
  then 8.84 passing the hydrant, clearance at pass ~430mm capsule to
  hydrant surface. PED_AVOID=0 reproduces old straight-line clip.
- Applies to both pedestrians (Dani + Lilith), all props, not a
  one-off hydrant nudge. Foreground Kiriko/Adri unchanged: v24 merged
  scene (feminine arms, foot IK/planting, relaxed idle, Dani
  full-mesh fix) untouched.

## Proof cut plain
universal-walk-leonida-v25-dani-avoid12.mp4: frames 40-51 contiguous,
native 1280x720, 12fps, 1.0s, CRF16, sha256 3f52b92b...935b.
Eye-checked contact sheet + closeup: Dani background steers road-side,
passes the red hydrant with clear separation, no clipping, returns
toward lane; Kiriko/Adri foreground feet planted, hair seated, cars/
tree/cloudy sky kept, no grain. PEDGATE Dani prop_clear 703mm at
approach -> 435mm at hydrant pass (t4.08, s -3.24, perp 8.85) ->
416mm leaving; old straight lane was -320mm (through it).

## Quality
Above v20 floor, QUALITYGATE pass: native 1280x720, SAMPLES 2
(f40 SAMPLES 4), ATHR 0.08, BOUNCES 4, OIDN denoise on, tex512 /
girl768 / prop384 / ped768, CRF16. v20 floor: SAMPLES>=1 ATHR<=0.18
BOUNCES>=2 tex>=384 girl>=512 prop/ped>=256. No grain eye-checked.
Cut chunk size under parallel-lane OOM, never quality. Obsolete
v23/v24 tail-render drivers (old clipping scene) stopped, frames
kept resumable, to render the corrected scene.

## Defects plain
Chunk not full 60f; 12fps; no voice; Dani small/shadow-faced at
background distance; steering weave is authored RVO on a straight
sidewalk corridor, not a full navmesh with corners/doors; temporary
CC0/CC-BY city never claimed GTA/Steam; no readable GTA own-copy
folder held, SixNG/OpenVI pipeline wired ready.

## Ranked next
1. Finish full 60f at/above floor, re-land; owner verdict.
2. Navmesh corridor with corners/crosswalks + ped-ped crowd density.
3. Cars as moving blocking objects for peds (SET_VEHICLE_ACTIVE_FOR_PED_NAVIGATION analog).
4. Steam approve / GTA own-copy replacement piece by piece.
5. Pond/Megami/Eirie same standard; voice layer.

- Muse Fringe
