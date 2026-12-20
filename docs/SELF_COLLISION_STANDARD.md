# Self-collision standard — walk scenes (2026-12-20, v5)

Owner defect (Dec 19-20): hands clipping hips/thighs in walk/self-collision
video; collision only, never lift/change pose to clear it; gate on the
actual deformed mesh every frame, zero penetration before calling fixed.

## Method in scene (universal-walk-leonida-v5/work/scene.py)
- Capsule+SDF-style clearance: hand/forearm/distal-upper-arm capsule
  (r=45mm arm flesh, sample points along elbow-wrist and shoulder-elbow
  segments) vs torso/hip/thigh vertex cloud of the EVALUATED deformed
  body+outfit meshes (vertex groups thigh/pelvis/abdomen/chest/spine/hip,
  weight>0.4, armature-local z<1.30m so armpit/shoulder contact is not
  counted as penetration).
- Solver: if min clearance < 2mm, rotate upper arms outward about the
  armature forward axis in 0.03 rad steps (collision response only, no
  pose lift, no hand-target move), re-measure deformed mesh each step,
  cap 0.60 rad. Body-type fit on top of source clip where a wider body
  needs it (Kiriko +0.22 rad constant abduction fit over CMU mocap arms).
- Gate: SELFCOLL printed every frame with min clearance mm + push rad;
  assert min clearance >= -1mm (zero penetration) every frame;
  SELFCOLL-GATE summary per girl at end of render.
- Floor/hair gates unchanged: FLOORGATE sole vs drawn mesh top,
  HAIRGATE root offset error, both asserted every frame
  (HAIR_FLOOR_GATE_STANDARD.md). Facing==velocity, camera front
  hemisphere (WALK_FACING_CAMERA_STANDARD.md).

## Source walks (real, named)
- Adri: her shipped AdriWalk clip (Adri-served.glb, 1.333s cycle),
  applied exact on her own rig incl. root sway/bob.
- Kiriko ships no walk clip: CMU mocap subject 137 lady walk 137_04
  (held shelf, retargeted on Dani Genesis rig in xxxsl-walk-variety),
  world-space rotation-delta retargeted onto Kiriko DAZ bones, mocap
  travel heading stripped (measured hip delta yaw -156.7deg), arm
  global orientation matched, bend bones only (twist parallel-deform
  compounding removed; thigh twist kept, it carries leg rotation).
- Cadence from distance walked / per-girl cycle length (Kiriko 1.25m,
  Adri 1.45m): feet do not skate, gaits never in sync. GAITMEASURE
  prints per-model stride/step width/hip sway+bob/arm swing/shoulder
  yaw/head bob+lat measured from bone heads every render.
