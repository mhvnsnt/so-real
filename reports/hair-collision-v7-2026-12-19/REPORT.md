# Hair collision v7 — face/scalp/shoulders/body/objects, Adri + Kiriko (2026-12-19)

Owner order: "hair needs to collide with her face, shoulders body scalp.
With all the objects around her and all of their hair needs to be that way."
Adri hair source-exact seat untouched (approved v5, center_dx -3.1mm gate),
no manual offsets, no scalp shell. 12.0s, 384x256, native 8fps, 96 real
frames, no interpolation/upscale. sha256
`beafc6be0b395b6d062931a0560a01eb75fd46ea0ed76f2f99526a8f715503b5`.
Adri colorful outfit, Kiriko tattoos + teal hair kept. Kiriko attire
shellfit lane untouched.

## What changed vs v6
- Face colliders both girls: forehead, cheek L/R, jaw, nose ellipsoids
  fitted by partitioning head-weighted skin verts, head-bone anchored,
  4-6mm strand thickness (rest/slide on face). Enforced from guide
  segment 1; roots pinned.
- Scalp collider both girls: skull ellipsoid (top/back partition),
  enforced from segment 2 so source seat/root zone never moves.
- Shoulders: clavicle capsules (neck->shoulder) + shoulder caps + neck.
- Body/clothes: chest/pelvis ellipsoids tightened to measured torso (no
  min-radius inflation; chest z-radius 150->90mm), clothes +7mm.
- Objects: ground plane, sidewalk/building AABBs, moving car AABB set at
  this frame's position before the solve (v6 solved against last frame).
- Solver: joint head/midpoint/tail sampling (cards cut fewer corners),
  7 passes (v6: 3), bounding-sphere reject.
- Kiriko: her teal hair has NO hair bones, so measured vertex push-out
  vs the same colliders in evaluated pose (shape key, capped 30mm,
  neighbour-smoothed, cap/scalp-root zone pinned, source never reseated).
  Plainly not a strand sim. 28,753 candidate verts of 96,270 (decimated
  from 217,796 for render sync, weights preserved).
- Pond/Megami: same standard documented in COLLISION_PHYSICS_STANDARD.md
  (v7 additions) and applies when their scenes are next built; not faked
  in this video.

## Measured before -> after (81 of 96 frames; frames 25-39 stats lost to
## an OOM kill under VM contention, frames themselves rendered)
Adri guide-joint/midpoint penetrations, total 2972 -> 160:
- face:     0 -> 0 (max 0mm) — strands never entered face ellipsoids;
  colliders guard, eye-checked close-ups show hair beside/resting on
  face, never through
- scalp:    0 -> 0 (max 0mm)
- shoulder: 1061 -> 66, max 79.8mm -> 73.3mm
- body:     1911 -> 94, max 99.5mm -> 45.7mm (chest/pelvis/arms/clothes)
- object:   0 -> 0 (ground/sidewalk/building/car never reached by hair)
Kiriko hair-vertex penetrations (candidates only):
- face (jaw): 1923 -> 0, max 4.9mm -> 0
- scalp:      0 -> 0 (cap interior 10,331 verts inside face ellipsoids
  at rest are the rigid hair cap, pinned by design, source seat kept)
- shoulder:   21633 -> 219, max 19.5mm -> 3.2mm
- body/object: 0 -> 0
BVH sampled gate (t=7.2): Adri hair-in-body 299/3569 worst 86.7mm
(scalp roots + card interiors inside skin by construction; joint gate
above is the strand measure), Kiriko hair-in-body 201/5663 worst
16.8mm, clothes-in-body 14/790 worst 7.8mm, feet min-z ~0.
hair_in_clothes BVH worst 271mm is a signed-normal false positive on
open clothes meshes (geometrically impossible depth), named not hidden.

## Defects plain
- Residual Adri joint penetration remains: 160 counts over 81 frames,
  worst single 73.3mm at shoulder/chest-clothes during close-up beats
  (arm/shoulder moving into hair faster than chain rotation escapes;
  ellipsoid approx vs real torso). Better than v6 counts (552->52,
  503->65 per 17-frame chunk) but not zero.
- Hair cards between sampled points can still cut sharp corners.
- Kiriko push-out is vertex displacement, not strand physics; no
  strand-strand self-collision either girl (retail guide-hair trade).
- 8fps native, Workbench grain, 384x256; Kiriko base-body default,
  morph keys not in GLBs, street/car authored stand-ins labelled — no
  GTA VI engine/meshes held (plain limit).
- XXXSL not landed (repo over size quota).
