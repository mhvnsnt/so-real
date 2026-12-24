# Ped prop collision / path avoidance sources (v25)

Owner order 2026-12-24 00:16 CST: Dani clipping through a fire hydrant,
no AI logic or collision; use GTA code and files and stuff from other
games to fix it.

Plain held-material state: no readable GTA VI/GTA V own-copy install
folder is held on this machine (Xbox package encrypted, saves hold
layout/catalogue only), so no GTA game files are used or claimed here.
What is used is the documented GTA ped-navigation system design plus
the same local-avoidance stack other games ship, implemented in
scene.py (`PROP_COLLIDERS`, `_ped_avoidance_paths`, `PEDAVOID-GATE`).

## GTA V / FiveM (documented natives)
- Peds walk on a navmesh, not straight lines:
  `TASK_FOLLOW_NAV_MESH_TO_COORD` (hash 0x15D3A79D4E44B913).
- Props/buildings block ped paths as navmesh blocking objects:
  `ADD_NAVMESH_BLOCKING_OBJECT`, flag `BLOCKING_OBJECT_WANDERPATH`
  blocks ambient wandering paths; peds route around the box.
- Navigation flags (`eNavScriptFlags`): `ENAV_KEEP_TO_PAVEMENTS` (16)
  keeps peds on sidewalks; object avoidance and ped avoidance are on
  by default and only disabled by `ENAV_DONT_AVOID_OBJECTS` (64) /
  `ENAV_DONT_AVOID_PEDS` (2048), which we do not set.
- Path permissions: `SET_PED_PATH_CAN_USE_CLIMBOVERS`
  (0x8E06A6FE76C9EFF4) and friends; hydrant is not a climb-over, so
  the ped steers around it.
- Sources: FiveM/Cfx.re native docs via natives.borderlinerp.com
  (TASK_FOLLOW_NAV_MESH_TO_COORD, SET_PED_PATH_CAN_USE_CLIMBOVERS),
  fivemad.com navmesh docs (blocking objects, .ynv navmesh),
  deepwiki citizenfx/natives ped scenario and navmesh management.

## Other games
- Unity AI Navigation: agents are cylinders (capsule radius/height),
  navmesh is inset by agent radius, local obstacle avoidance uses
  reciprocal velocity obstacles (RVO) to predict and prevent
  collisions, final velocity goes through an acceleration model for
  natural movement; stationary obstacles carve the navmesh.
  (docs.unity3d.com AI Navigation, Inner Workings.)
- Unreal: Detour crowd manager + RVO avoidance, same two-layer split:
  global path corridor, per-frame local steering/avoidance.
- Godot: NavigationAgent3D avoidance (velocity_computed safe velocity).
- ORCA/RVO2 (van den Berg et al.): preferred velocity plus per-neighbor
  velocity-obstacle constraints, each agent takes half the avoidance.

## What v25 implements (same stack, deterministic for render)
1. Blocking-object registry: all 20 placed sidewalk props (hydrant,
   lamps, planters, trash cans, utility boxes, potted plants, crates,
   barrel, cardboard box, trees) as circle colliders in street
   (s, perp) coords; radius from measured glTF footprint
   (hydrant 0.275x0.318m -> r0.17, trash 0.613x0.556 -> r0.30,
   potted 0.587x0.634 -> r0.30, utility 0.92x0.432 -> r0.40).
2. Ped capsule radius 0.30m (Unity cylinder-agent analog).
3. Desired velocity: lane direction + return-to-lane (keep to
   pavement). RVO-style predictive steering: time-to-collision
   urgency steers tangentially around the blocking object, road side
   when dead ahead, slight slow-down while passing, separation push
   inside the comfort radius.
4. Other peds are moving RVO circles at half responsibility each.
5. Acceleration/turn-rate limit 1.7 m/s^2, lateral cap 0.55 m/s:
   steering eases in, no snap; facing == actual velocity; walk-cycle
   phase from travelled distance so feet do not skate while steering.
6. Hard capsule-vs-prop resolve backstop: overlap is pushed out,
   a ped can never end a step inside a prop.
7. Gate: PEDAVOID-GATE asserts minimum capsule clearance over the
   whole clip > 30mm; per-frame PEDGATE prints nearest-prop clearance.
   PED_AVOID=0 reproduces the old straight-line clip for A/B.

- Muse Fringe
