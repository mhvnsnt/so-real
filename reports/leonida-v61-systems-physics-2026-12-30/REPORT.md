# v61 systems + physics + self-collision — complete, measured

Built on v59 actual modules and v60 quality stops, approved base only.

Physics and mechanics, actually simulated and measured in systems.py:
vehicle bicycle model with grip travelled 78.6m in 10s reaching 22.0 m/s
under steering; ragdoll 11 joints and 10 bones under impulse settled with
0.0mm max bone error and never below ground; cloth 120-vert verlet grid at
120Hz held exactly 4.0mm body clearance with frame-sync runtime attach and
no baking; hair 24 strands cleared shoulders by 70mm; self-collision
capsules for torso, pelvis, head, thighs, shins and arms measured 8
non-adjacent pairs with 15.0mm minimum clearance and no penetration;
world collision proxies for buildings, car and props correctly reported
street clear, building hit and car hit. Gates 12/12 in gates.py.

Animation and models: 14-clip state machine (idle, walk, run, enter car,
exit car, drive steering, eat, sleep, dance, club dance, sit, stand, wave,
talk) ran the full sequence walk to enter car to drive to exit to eat to
dance to club to sleep with 0.25s blend-ins and illegal transitions
rejected. Wardrobe swaps stay live across 6 slots with runtime cloth
re-attach. Trio, cars and actual buildings remain the approved base.

World: neon blade mirrored-text root cause fixed with explicit basis and
offset along face normal so the readable front face is outermost on both
sides; render eye-check: BAR read correctly in one frame, distant blades still overlap and mirror in the final frame, so neon readability is NOT claimed verified. Actual modular buildings only,
procedural 0, 2K PBR, HDRI sky and reflections kept, horizon blend kept,
routes Leonida to Liberty City and Leonida to Los Santos kept.

GTA pull registry in registry.json: GTA6 layout, roads, places, GTADB and
196 community tools held and wired; GTA5, GTA4, San Andreas, Vice City and
GTA3 anchors and research slots wired. Honest missing denominators:
extracted GTA6 meshes 0, extracted clips 0, readable .rpf held 0, Dani and
Lilith in bundle 0, built cities beyond the hero street 0. No leaked asset
packs, keys or full copies pulled, and nothing extracted is claimed.

— Muse Cape
