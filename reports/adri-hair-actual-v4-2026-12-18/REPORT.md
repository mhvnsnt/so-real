# Adri hair actual v4 — shell removed, actual Hair 1 placed (2026-12-18)

Same video/angles/beats/captions as adri-hair-source-v3, only hair changed.
12.0s, 512x340, native 8fps, 96 frames. sha256
`ed01239c11fccea77976099d0c01055199c313047691a9aeca2de7a1e6e1e476`.

## Owner correction applied
- Scalp backdrop shell deleted entirely from scene.py (no AdriScalpBackdrop,
  no hair-coloured illusion layer). Only source Hair 1 mesh renders.
- Actual hair brought forward on its axis to the shell position and centred:
  forward 100mm, x +10mm (centre dx -11.5mm wide / -2.1mm close-up gate),
  pitch 0.45 rad about head pivot, scale 1.18 about head pivot so top cards
  sit outside the skull instead of inside it. Bone-parented DEF-spine.007,
  PIN_scalp group, source chain pose preserved (lag composed on top).
- Gate measured: front centre hair y -0.158 vs forehead -0.134 (t=1.5,
  hair in front of forehead line, was 83mm behind at v3 seat);
  eye-checked wide + close-up stills and contact sheet: hair on scalp,
  volume/parting like source picture, follows head turns, no bald dome,
  no floating behind, no shell band.

## Defects plain
- Hair volume slightly big (scale 1.18) and hairline a touch high on her
  left forehead in close-up; Workbench flat shading, 8fps aliasing.
- Kiriko base-body default, morph keys not in GLBs, street/car authored
  stand-ins labelled. XXXSL not landed (repo over size quota, prior verified).
