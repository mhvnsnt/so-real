# Universal walk Leonida v3 — hair gate + floor collider + individual walks (2026-12-20)

Owner verdict on v2: Adri hair floating again (regression after ~20 turns),
cars/buildings flat procedural, ankles phasing through floor, no floor
colliders/foot IK. Follow-up: upgraded Adri hair physics/collision gated
standard, no bald/floating regression, individual walks.

## Root causes found in v2 code
1. Hair: bake mode keyframed HAIR_RIG pose bones but NOT the hair rig object
   transform. pose_all sets HAIR_RIG.matrix_world per frame (source-exact
   head delta); unkeyframed, baked render held final frame's hair transform
   while body walked. Also decimate 0.14 on all >60k meshes (approved v5:
   0.30 hair only) destroyed scalp cards.
2. Ankles: sole lift measured once at rest, walk dip -40mm + gait pitch,
   no per-frame floor check (v2 sole -19.5mm frame 25).
3. World: authored box cars/pastel facade on real Leonida footprints.
   Plain limit: no GTA VI meshes/textures/engine held in Save Garage (layout,
   ground grid, road graph, land colours, catalogues only). Nothing claimed
   as GTA assets; cars bevel-rounded, stand-ins labelled.

## Fixes + gates (asserted every frame, 32/32)
- HAIRGATE: source hierarchy untouched, no offset/shell, exact head-delta
  follow, root offset error 0.0mm all frames (<5mm assert), hair decimate
  0.30 hair-only, bake keyframes hair rig location+rotation. Lag/wind
  physics composed on source chain pose, roots pinned (v5-v7 standard).
- FLOORGATE: evaluated body+outfit lowest vertex vs real surface_z each
  frame, roots lifted by penetration only (foot-IK ground clamp up to
  28.5mm), sole clearance min +4.0mm, never below floor.
- Individual walks: phase Kiriko 0 / Adri 2.4 rad, stride/knee 0.26/0.30
  vs 0.35/0.40, arm swing 0.09 vs 0.16, per-girl sway/bounce/talk/blink.
- Facing==velocity, front camera (v2 standard retained).

## Video
universal-walk-leonida-v3.mp4 4.0s 512x288 native 8fps 32 real frames,
sha256 88676e78... Eye-checked frames 4/16 + contact sheet: Adri hair
seated on scalp following head, no bald dome/floating; feet planted on
sidewalk; girls in different stride phase.

## Defects plain
- Cycles 4 samples no denoise (OIDN absent headless, shared-VM OOM x3):
  heavy grain, 8fps choppy, textures capped 256px for RAM.
- Buildings pastel facade texture, cars bevelled authored stand-ins (pink
  car), palms sparse — not GTA VI assets, none held/claimed.
- Hair collision in this scene = root-seat gate + lag/wind; full
  face/shoulder/body collider solve is the v7 scene standard, not re-run here.
- Hands not self-collision solved in this scene. No voice.
- XXXSL not landed (repo over quota, previously verified).

Next ranked: 1) higher-sample denoised render when memory free;
2) facade/car upgrade from real held assets; 3) v7 hair colliders in walk
scene; 4) solver in Pond/Megami/Eirie scenes.
