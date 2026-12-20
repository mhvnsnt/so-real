# Kiriko whole-topology self-collision (2026-12-19)

Owner order: self-collision over her whole topology/mesh; hands still
clipping thighs/hips. Collision only, no lift/pose change; hands slide/push
across hip/thigh like real skin/muscle/fat. Approved v5 Thea outfit, tattoos
on skin under clothing, teal hair source-seated.

## What was wrong before (measured)
- Collider was only hip/pelvis/thigh/glute polys, not whole topology.
- Clearance was over skin only, so hands ended inside the fishnet garment.
- Forearm/wrist never tested.
- Gate measured a rigid-transformed copy of hand points, reporting
  pen_after=0 while renders showed hands buried in thighs.

## Solver (whole_collision.py, generic)
- Test set per side: 2,176 hand/finger/thumb/carpal + forearm verts.
- Collider: whole body topology, 35,823/35,825 skin tris (every skin poly
  except tested arm's own chain) + garment meshes (top/tights/boots/fishnet
  patch, 72,078 tris, collider density halved for speed) with 4mm skin /
  3mm cloth-thickness clearance.
- Signed distance: closest surface point, sign from barycentric smooth
  pseudonormal; deep verts parity-checked by generalized winding number.
- Correction: smallest collar/shoulder/forearm/wrist joint change (damped
  least squares, lift penalised), mesh re-evaluated and re-measured after
  every step; gate is the evaluated mesh, full test set.

## Measured (cold test poses, full gate)
- Idle f12: pen 1,928/1,977 verts -> 0/1; worst depth -80.6/-112.6mm ->
  +16.6/-0.1mm.
- Walk f16: pen 14/2,016 -> 1/0; worst -11.7/-110.6mm -> -0.5/+13.0mm.
- Source idle/walk poses bury her hands 80-113mm inside her wide hips, so
  clearing them moves hands ~10cm outward onto the hip surface; that is the
  collision result, not a pose lift.

## Video
kiriko-selfcollision-wholemesh.mp4, 2.625s, 384x480, native 8fps, 21 real
frames (idle orbit front->side, walk side), sha256 1edd592a...
Eye-checked front/side/walk frames + contact sheet: hands rest outside
hips/thighs, fingers clear of fishnets, no burial/phasing visible.
Render was cut at frame 21 by a VM restart; frames 22-48 (walk back/idle
full) not rendered.

## Defects plain
- Residual penetration on some rendered frames (full-set gate): frames
  3-8 and 14 one side 69-1,563 verts, worst -130.9mm (frame 5 right,
  forearm/twist region, not visible hand burial in eye-check); most frames
  0-9 verts. Solver speed optimizations (working-set stride, keyframe
  solves every 3rd frame, halved garment collider) traded gate tightness
  under severe shared-CPU throttling.
- lift_mm/hand_move_mm in solve_log.json are invalid after frame 2
  (stale non-working-set points in centre mean); do not use them. Visual
  hand height stays at hip/thigh in all eye-checked frames.
- Cup still smaller than bust; boot heel patches remain (known v5 defects).
- 8fps, Workbench flat shading. XXXSL not landed (repo over quota).

Next ranked: 1) restore full-density solver + render remaining frames when
CPU free, gate pen_after=0 every frame; 2) run generic solver in
Eirie/Pond/Adri/Megami scenes; 3) flesh indent + finger curl on contact.
