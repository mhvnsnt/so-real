# Adri hair source v3 — centered scalp, auto-detection gate (2026-12-18)

Same video/angles/beats/captions as adri-hair-attach-v2, only hair changed.
12.0s, 512x340, native 8fps, 96 frames. sha256
`89a1ac75dd4ea1647622468423eb27190d158671c5a39eb5166da0762b3cd2b8`.

## Root causes found by measurement (not guessing)
1. Source GLB hierarchy: Hair 1 Rig is bone-parented to the body `head`
   joint; hair roots (472 head-weighted verts) sit centered
   (x -0.034..0.036, ctr x 0.001) on the rest scalp. ICP fit of roots to
   rest scalp surface: median distance 9-10mm at zero offset — source
   position is correct at rest.
2. The served body GLB imports with its idle action pose retained;
   clearing the action without resetting pose bones left the head
   offset left/front from the hair. Fix: reset all non-hair rig pose
   bones after clearing actions (hair rig pose is its source shape and
   must not be reset).
3. Hair cards are swept back and the top-root cards sit inside the
   dome surface, so the forehead dome showed bald through the cards.
   Commercial fix (Reallusion CC hair standard): scalp backdrop
   extracted from the head mesh, offset 9mm along normals, under the
   cards. Hair seated x -20mm / forward 80mm / down 20mm from source
   world transform, bone-parented to DEF-spine.007, PIN_scalp group.
   Gate: hair-top center dx vs head center 3.5mm (was 23.6mm).

## Auto-detection gate (fit_gate.py, permanent)
- Rest-pose reset, scalp surface extraction, hair-root ICP fit,
  coverage metrics (median/p90 nearest-hair distance, front hairline,
  top center). Run before any hair render; FAIL if center dx > 10mm
  or roots median > 20mm.

## Defects plain
- Scalp backdrop band visible at hairline in close-up (solid brown,
  no strand texture yet).
- Frames 53-96 rendered Cycles 8 samples after a runtime restart
  removed Blender/EGL; grainier and lighter than Workbench first half.
- Kiriko base-body default; morph keys not in GLBs; street/car
  authored stand-ins labelled.
