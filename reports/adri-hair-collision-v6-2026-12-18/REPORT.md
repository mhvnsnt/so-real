# Adri hair collision v6 — body/clothes/environment (2026-12-18)

Same scene/beats as v5 (owner-approved hair), plus collision system and
stronger wind/lag. 12.0s, 448x298, native 4fps, 48 real frames, no
interpolation. sha256 `519fc800ca49c243559ea62c77a99d92ef49847285857d8bbe997ef34bdd85eb`.

## Wired (retail method, see COLLISION_PHYSICS_STANDARD.md)
- Bone capsules/ellipsoids auto-fitted to each girl's skin mesh (UE
  Physics Asset method): Adri head/neck/chest/pelvis/shoulders/arms/
  thighs, Kiriko body colliders, clothes = expanded chest/pelvis/thigh
  (+10mm), environment ground/building/sidewalk/car AABBs.
- Hair guide chains (11 chains, 88 bones): roots pinned at scalp (source
  seat untouched, center_dx -3.1mm gate), lag+wind on source pose, every
  joint constraint-projected out of colliders, 12mm thickness, 3 passes.
- Measured: joint penetrations before->after per chunk 552->52 and
  503->65 (corrections 875+846); sampled BVH gate vs evaluated skin:
  hair-in-body baseline 79-440/3569 sampled verts (scalp roots inside
  head by design + cards), solved stills 73-339; clothes-in-body
  13-38/790 worst 4-11mm; feet min-z ~0. Residual named below.
- Docs landed: docs/SOURCE_EXACT_FIRST_TURN.md +
  docs/COLLISION_PHYSICS_STANDARD.md in so-real e652df0c,
  physics-playground-pwa 9e497700, blend-physics-playground 9883fcce,
  verified read-back. XXXSL not landed (repo over size quota, prior).

## Defects plain
- Residual joint penetration after solve (52-65 counts/chunk, max
  56-98mm at chest/pelvis clothes ellipsoids — ellipsoid approx vs real
  torso shape; hair cards between joints can still cut corners).
- 4fps native (shared-CPU/VM restarts; choppy vs v5 8fps), Cycles grain,
  mixed Workbench/Cycles frames, Kiriko base-body default, morph keys
  not in GLBs, street/car authored stand-ins labelled — no GTA VI
  engine/meshes held in Save Garage (plain limit).
