# Pond bikini fit fix — shell fit — 2026-12-16

Owner verdict on prior skimpy build: shape closer, fit wrong. Bottom too low
below pelvic floor/crotch leaving space; top sinking/pasty over nipples.

## Diagnosis — what was measured wrong
1. Landmark "crotch z=1.76" was thigh-top/inseam height, NOT pelvic floor.
   Her front profile: mons max protrusion z=2.30 (y=-0.351), curving under
   at z≈1.92 (y=-0.25), recessed by z=1.85. Panel bottom sat at z=1.756,
   hanging in the gap between thighs = the loose pouch/space owner saw.
2. NEAREST_SURFACEPOINT shrinkwrap destroys garment volume: cups collapsed
   to pasty discs on the breast, panel dragged to inner thighs.
3. Clearance metric measured distance to ANY body surface, so a panel
   hanging against thighs "passed" at 3.2mm while sitting 16 units too low.
   Clearance must be measured to the intended region + landmark heights.
4. Shell-copy trap found this round: Blender shape_key_add defaults new
   keys to value 1.0 — all 66 morphs on at once distorted the first shell
   build (fin/ring artifacts). Copy source key value/mute explicitly.

## Permanent fit method applied (clothing-fit law)
Garment = shell of her own morphed surface: body faces in the garment
region, offset along vertex normals (authored clearance 0.010u ≈ 3.9mm),
exact body vertex weights copied per-vertex, all 66 shape keys copied with
source values, same 224-bone rig, body-hide shell underneath (-0.004u),
boundary stair-step smoothed + reprojected flush. Straps = ribbons
following body surface (project + normal offset), weights from nearest
body vertex. No nearest-surface shrinkwrap, no uniform scale, no tubes.

- Cups: skimpy triangle shell over each breast mound, apex (±0.25,-0.639,2.90),
  seated on the breast, not pasty discs. Shoulder + underband straps flush.
- Front panel: narrow V panel over mons, bottom at pelvic floor z=1.907
  (was 1.756), diagonal top edge rising to hip V straps flush on hips/waist.
- Thong under strip flush under pelvic floor to back strip up the crack.
- Clearance: cups/panel/back median 3.7–3.9mm, straps 5.3–6.8mm median.
- Export preserve PASS: 16 meshes, 66 morphs, 6 images, 224 joints.
  GLB sha256 f8396fa3815e53b6bd81665767d5ebe701355e1f05fbe952c7dc2d866fe339cb

Pictures front/side/back eye-checked (Cycles, EGL unavailable for Workbench):
bottom up flush, no hanging space in side view, straps on skin, cups on
breasts. Defects plain: T-pose bind pose; shell edge slightly faceted in
closeup; anatomy bulge under panel is her basis anatomy (anatomy lane);
hair bow behind torso.
