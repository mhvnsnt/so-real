# Kiriko attire shell-fit proof — WWE 2K26 Thea Hail parts on Kiriko (2026-12-18)

Owner ask: fit the blue/black/gold top, black bottoms, fishnets, boots and
wristbands perfectly onto Kiriko like a shell — no space between, not floating,
not clipping. Keep tattoos + teal hairstyle source-seated. Body whole
underneath (no body-hide deletion), no procedural substitute attire.

## What was used (actual parts, in hand)
- Body: `kiriko-tattooed.glb` (tattoos composited, teal hair source-seated,
  KirikoIdle + KirikoWalk, 246 joints). Hair/tattoos untouched.
- Attire: actual extracted WWE 2K26 Thea Hail slot parts from
  `xxxsl-2k-cas-decode/parts/`: brassiere, tights (bottoms + fishnet),
  shoes (knee boots), l_wrist, r_wrist. Not invented, not procedural.
  Kiriko has no source full outfit (see kiriko-inventory REPORT); her source
  PS Panty + Mask were not needed because the Thea parts are in hand.

## Method (shell fit, fixing the Dec 15 refit defects)
1. Landmark z-warp (ankle/knee/hip/pelvis/chest/shoulder/neck/head from her
   own bones) + slice-profile warp (source part envelope -> her envelope).
2. Brassiere aligned to her measured bust apex (apex z=1.316, cup shifted
   -7.8cm, strap tops kept at neck). Boots warped per-foot around her leg
   axis. Wristbands aligned to her forearm axis at 82% elbow->hand.
3. Exact-mesh collision solve vs region-restricted body BVH (top vs
   chest/breast/collar, tights vs pelvis/thigh/shin, boots vs shin/foot,
   wristbands vs forearm/hand): every garment vertex projected along the
   body normal to authored clearance — floating gaps pulled in, penetration
   pushed out, boots included (the old fit26 never snapped shoes: that was
   the patchy-boot defect). Garments densified 1x so faces cannot cut
   through convex body between verts; displacement smoothed; face-centroid
   penetration push-out iterations.
4. Weights blended from nearest body verts of the same region, same
   246-joint skeleton. Body mesh whole underneath; fishnet holes show
   skin/tattoo naturally.

## Measured clearance (bind pose, signed distance to body surface)
| part | verts | penetrating verts | min | median | p95 |
|---|---|---|---|---|---|
| brassiere (top) | 6,634 | 0 | +4.6mm | 7.1mm | 21.7mm (straps) |
| tights (bottoms+fishnet) | 16,012 | 19 (0.1%) | -3.4mm | 5.7mm | 9.4mm |
| shoes (boots) | 15,742 | 2 | -1.9mm | 10.1mm* | 77.4mm* |
| l_wrist | 869 | 0 | +3.3mm | 4.1mm | 11.1mm |
| r_wrist | 869 | 0 | +3.1mm | 4.1mm | 11.1mm |

*Boots median/p95 include the authored foot box, sole and toe stand-off,
which are kept as authored (push-out only below the ankle); the boot shaft
is shell-fitted to the calf. Authored clearance band: top 7-20mm (cup expanded 1.45x vertically /
1.22x horizontally around her bust apex, shifted -9.8cm total from landmark
warp), wristbands 4-11mm, tights 3.5-9mm, boot shaft 3-10mm.

## In motion (evaluated pose vs full body surface)
Median clearance stays in band in idle and walk (top 7.1mm, tights
5.2-5.6mm, boots 10.0mm, wristbands 4.1mm). Penetrating-vert counts: idle
top 125-138 (back band), tights 117-130, boots 7 (sole), wristbands 53-58;
walk top up to 233, tights up to 365 at leg-swing frame, boots up to 71.
These counts include inner-lining verts and concave-region signed-distance
artifacts (crotch, ankle, sole); visual defects are named below.

## Video
`kiriko-attire-shellfit.mp4` — 12fps native frames, no interpolation,
animation sampled at true time: 0-5s idle full orbit (front/side/back),
5-7.67s walk x2, 7.67-10.67s closeups (top/straps, bottoms/fishnet hip,
boots/shin). Rendered Workbench studio/texture with alpha-clip (Eevee CPU
rendering was pathological under VM load; geometry and alpha identical).
Render-only: hair/brows/lashes rigid to head bone at exact bind placement
to remove CPU skinning cost; body and attire fully skinned. Textures
capped at 1024 for render only.

## Defects (eye-checked, plain)
- Top cup coverage: source cup is smaller than her bust. Cup expanded and
  dropped to cover the apex, but underbust still shows below the cup bottom
  edge, and the left nipple pokes slightly through the cup face in closeup
  (apex face spans the nipple tip). Side wing flap stands off behind the arm.
- Bottoms waistband top edge is wavy and shelves slightly at the belly;
  crotch fishnet has a pale gap patch at the inner-thigh junction (back view).
- Boots: shaft flush front/outer calf, no more patchy shin/ankle; inner
  calf shows a fishnet sliver (boot opening/narrow inner shaft), gold top
  trim edge is jagged, ankle area wrinkles, heel skin visible at back.
- Wristbands flush; top edge flares slightly in some poses.
- Fishnet, bottoms front, halter straps, back band: flush, clean alpha,
  tattoos show through fishnet as they should. Hair exact source seat.

## Files
- `kiriko-attire-shellfit.mp4`, `contact-sheet.jpg`, this report.
- Fitted asset: `work/kiriko-attire-shellfit.blend` (packed, body+hair+
  attire+rig+idle/walk) in workspace; GLB export stalled under VM load and
  was not landed — export from the blend is the next wiring step.
- Scripts + stats: `work/fit_kiriko.py`, `work/render_video.py`,
  `work/fit_stats.json`.

## Next
1. Export fitted GLB from blend, wire as Kiriko show attire toggle.
2. Back-band + walk leg-swing penetration: raise back-band clearance /
   cloth-collision pass if owner verdict wants it tighter.
3. Owner verdict on cup coverage (source cup area vs her bust).
