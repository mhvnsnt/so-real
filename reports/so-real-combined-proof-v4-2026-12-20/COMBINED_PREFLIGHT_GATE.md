# So Real combined preflight gate — ALL must pass before any proof is shown (2026-12-20)

Owner orders combined: Kiriko hands clipping hips (self-collision, zero
penetration every frame, collision only, no pose lift), walk facing ==
velocity, camera front hemisphere faces readable, Adri hair upgraded
correctly-placed gated version (never bald/floating), floor colliders /
foot IK ankles never phase floor, individual realistic walk styles/pace/
steps (not synchronized stiff robots). A proof that skips any gate below
is not shown as progress; defects are named with measured numbers.

## 1. Hair gate (Adri)
- [ ] Upgraded gated hair from so-real repo (Hair 1 source hierarchy
      untouched, no manual offset, no shell, decimate 0.30 hair-only).
- [ ] Hair follows head by exact matrix delta from rest; root offset
      error < 5mm asserted EVERY frame (HAIRGATE print).
- [ ] Bake/render keyframes hair rig object location+rotation (v2
      floating regression root cause).
- [ ] Eye-check: hair seated on scalp, no bald dome, no floating cards.

## 2. Floor gate
- [ ] Per frame, evaluated body+outfit lowest vertex vs real surface_z
      (ground grid + road graph) at her position (FLOORGATE print).
- [ ] Roots lifted by penetration only (foot-IK ground clamp); sole
      clearance >= -1mm asserted, target +4mm; ankles never below floor.
- [ ] Eye-check: feet planted on sidewalk/street surface, no phasing.

## 3. Facing + camera gate
- [ ] Facing == velocity direction, dot = 1.0 asserted (FACEGATE print);
      knees/feet/facing same direction, never walking backwards.
- [ ] GLB roots forced XYZ rotation mode (quaternion mode silently
      ignores euler yaw — measured root cause).
- [ ] Camera in front hemisphere every frame (cam_front_dot > 0
      asserted), faces readable.

## 4. Self-collision gate (Kiriko, whole topology)
- [ ] Solver runs IN SCENE every frame (whole_collision.py): test set =
      hand/finger/thumb/carpal + forearm verts both sides; collider =
      whole body topology (every skin poly except tested arm chain) +
      garment meshes with cloth clearance.
- [ ] Gate = re-evaluated mesh, full test set: pen_after = 0 verts and
      worst_after >= 0mm target EVERY frame/side (SELFGATE print +
      gate_log.json). Any residual is named: count, worst mm, dominant
      bone group, frame.
- [ ] Collision only: lift penalised, no pose lift/target change to
      clear contact; hands slide/push across hip/thigh surface.
- [ ] Eye-check contact sheet/frames: no hand burial in hip/thigh,
      fingers clear of garment.

## 5. Individual gait gate
- [ ] Per-girl phase (Kiriko 0, Adri 2.4 rad), stride/knee amplitude
      (0.26/0.30 sultry vs 0.35/0.40 bouncy), arm swing (0.09 vs 0.16),
      sway/bounce/talk/blink per girl — never synchronized.
- [ ] Cadence tied to distance walked (phase from walk_dist/stride),
      no foot skate.
- [ ] Eye-check: girls in different stride phase, arms swinging
      opposite legs, no stiff-robot sync.

## Honesty labels (every proof)
- Cars/buildings are authored stand-ins on real Leonida layout data.
  Held Save Garage has NO GTA VI meshes/textures/engine — never claim
  GTA VI assets.
- Render settings stated plainly (samples, fps, resolution, grain).
- Show proof even if defects remain, defects named with numbers.
