# Hair + floor no-regression gate standard (2026-12-20)

Owner verdict on universal-walk v2: Adri hair floating again after ~20 turns
fixing it; cars/buildings flat procedural; ankles phasing through floor, no
floor colliders/foot IK. This standard makes each a measured gate, not eyeball.

## Root causes (v2, measured in code)
1. Hair floating: bake mode keyframed HAIR_RIG pose bones but NOT the hair
   rig object transform. pose_all sets HAIR_RIG.matrix_world per frame
   (source-exact head delta); unkeyframed, the baked render held the final
   frame's hair transform for every frame while the body walked away.
   Also hair decimate ratio 0.14 on all >60k meshes (approved v5: 0.30,
   hair only) destroyed scalp cards.
2. Ankles through floor: sole lift measured once at rest, then walk dip
   (-40mm Kiriko) + gait foot pitch with no per-frame floor check
   (measured sole -19.5mm at bake frame 25).
3. Flat world: authored box cars / pastel facade texture on real Leonida
   footprints. No GTA VI meshes/textures/engine are held in Save Garage
   (save holds layout/ground/road/catalogue data only) — stand-ins must be
   labelled, never claimed as GTA assets.

## Gates (asserted in scene.py, printed every frame)
- HAIRGATE: Adri Hair 1 source hierarchy untouched, no manual offset, no
  shell. Hair follows head by exact matrix delta from rest; root offset
  error vs rest < 5mm asserted. Decimate hair only, ratio 0.30 (v5 approved).
  Bake mode keyframes hair rig location+rotation_quaternion.
- FLOORGATE: per frame, evaluated body+outfit mesh lowest vertex vs real
  surface_z (ground grid + road graph) at her position; roots lifted by
  penetration only (foot-IK ground clamp), sole clearance >= -1mm asserted.
- Individual walks: per-girl phase (Kiriko 0, Adri 2.4 rad), stride/knee
  amplitude (0.26/0.30 sultry vs 0.35/0.40 bouncy), arm swing 0.09 vs 0.16,
  sway/bounce/talk/blink already per-girl. Cadence tied to distance walked.
- Hair physics: velocity lag + wind composed on source chain pose, roots
  pinned at scalp (v5/v6/v7 standard: face/scalp/shoulder/body/object
  colliders in hair-collision scenes; this walk scene gates root seat).

## Drawn-surface contact rule (2026-12-20, v4)
FLOORGATE must measure sole clearance against the DRAWN mesh top the
viewer sees (asphalt ribbon z+0.02, sidewalk ribbon z+0.01), not only
the save ground grid. v3 gated to grid 2.35m while drawn sidewalk was
2.51m: gate passed, ankles buried 155mm. Contact surface = max of
drawn ribbon tops within road+sidewalk band; gate asserts sole
clearance >=0 against that surface every frame.
